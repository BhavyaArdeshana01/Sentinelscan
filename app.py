import json, os
from datetime import datetime, timezone
from io import BytesIO
from flask import Flask, flash, jsonify, redirect, render_template, request, send_file, url_for
from flask_login import LoginManager, current_user, login_required, login_user, logout_user
from flask_wtf.csrf import CSRFProtect
from werkzeug.security import check_password_hash, generate_password_hash
from database import db, User, Scan, Finding
from config import Config
from scanner.engine import scan_website
from scanner.scoring import summarize_findings
from scanner.reports import build_pdf_report

app = Flask(__name__)
app.config.from_object(Config)
db.init_app(app)
CSRFProtect(app)
login_manager = LoginManager(app)
login_manager.login_view = "login"
login_manager.login_message_category = "info"

@login_manager.user_loader
def load_user(user_id):
    return db.session.get(User, int(user_id))

@app.context_processor
def inject_globals():
    return {"year": datetime.now().year}

@app.route("/")
def index():
    return redirect(url_for("dashboard")) if current_user.is_authenticated else render_template("landing.html")

@app.route("/register", methods=["GET", "POST"])
def register():
    if current_user.is_authenticated:
        return redirect(url_for("dashboard"))
    if request.method == "POST":
        username = request.form.get("username", "").strip()
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")
        if not 3 <= len(username) <= 40:
            flash("Username must contain 3–40 characters.", "danger")
        elif "@" not in email or len(email) > 120:
            flash("Enter a valid email address.", "danger")
        elif len(password) < 10:
            flash("Password must contain at least 10 characters.", "danger")
        elif User.query.filter((User.username == username) | (User.email == email)).first():
            flash("Username or email is already registered.", "danger")
        else:
            user = User(username=username, email=email, password_hash=generate_password_hash(password))
            db.session.add(user)
            db.session.commit()
            login_user(user)
            return redirect(url_for("dashboard"))
    return render_template("register.html")

@app.route("/login", methods=["GET", "POST"])
def login():
    if current_user.is_authenticated:
        return redirect(url_for("dashboard"))
    if request.method == "POST":
        identity = request.form.get("identity", "").strip()
        user = User.query.filter((User.username == identity) | (User.email == identity.lower())).first()
        if user and check_password_hash(user.password_hash, request.form.get("password", "")):
            login_user(user)
            return redirect(url_for("dashboard"))
        flash("Invalid login details.", "danger")
    return render_template("login.html")

@app.post("/logout")
@login_required
def logout():
    logout_user()
    return redirect(url_for("index"))

@app.route("/dashboard")
@login_required
def dashboard():
    scans = Scan.query.filter_by(user_id=current_user.id).order_by(Scan.created_at.desc()).limit(8).all()
    all_scans = Scan.query.filter_by(user_id=current_user.id).all()
    totals = {
        "scans": len(all_scans),
        "findings": sum(len(s.findings) for s in all_scans),
        "critical": sum(f.severity == "Critical" for s in all_scans for f in s.findings),
        "high": sum(f.severity == "High" for s in all_scans for f in s.findings),
    }
    return render_template("dashboard.html", scans=scans, totals=totals)

@app.route("/scan", methods=["GET", "POST"])
@login_required
def scan():
    if request.method == "POST":
        target = request.form.get("url", "").strip()
        if request.form.get("authorized") != "yes":
            flash("Confirm that you own the website or have permission to assess it.", "warning")
            return redirect(url_for("scan"))
        try:
            result = scan_website(target)
        except ValueError as exc:
            flash(str(exc), "danger")
            return redirect(url_for("scan"))
        except Exception:
            app.logger.exception("Website scan failed")
            flash("The scan failed. Check the URL and network connection.", "danger")
            return redirect(url_for("scan"))
        summary = summarize_findings(result["findings"])
        record = Scan(
            user_id=current_user.id, target_url=result["url"], final_url=result["final_url"],
            status_code=result["status_code"], scanned_at=datetime.now(timezone.utc),
            score=summary["score"], grade=summary["grade"], summary_json=json.dumps(summary)
        )
        db.session.add(record)
        db.session.flush()
        for item in result["findings"]:
            db.session.add(Finding(scan_id=record.id, **item))
        db.session.commit()
        return redirect(url_for("scan_detail", scan_id=record.id))
    return render_template("scan.html")

@app.route("/history")
@login_required
def history():
    scans = Scan.query.filter_by(user_id=current_user.id).order_by(Scan.created_at.desc()).all()
    return render_template("history.html", scans=scans)

@app.route("/scan/<int:scan_id>")
@login_required
def scan_detail(scan_id):
    record = Scan.query.filter_by(id=scan_id, user_id=current_user.id).first_or_404()
    return render_template("result.html", scan=record, summary=json.loads(record.summary_json or "{}"))

@app.route("/scan/<int:scan_id>/json")
@login_required
def download_json(scan_id):
    record = Scan.query.filter_by(id=scan_id, user_id=current_user.id).first_or_404()
    data = {
        "scan": {"id": record.id, "url": record.target_url, "final_url": record.final_url,
                 "status_code": record.status_code, "scanned_at": record.scanned_at.isoformat(),
                 "score": record.score, "grade": record.grade},
        "findings": [{k: getattr(f, k) for k in (
            "title", "severity", "category", "description", "recommendation",
            "evidence", "cvss_style_score", "owasp")} for f in record.findings]
    }
    return jsonify(data)

@app.route("/scan/<int:scan_id>/pdf")
@login_required
def download_pdf(scan_id):
    record = Scan.query.filter_by(id=scan_id, user_id=current_user.id).first_or_404()
    return send_file(BytesIO(build_pdf_report(record)), mimetype="application/pdf",
                     as_attachment=True, download_name=f"security-report-{record.id}.pdf")

@app.errorhandler(413)
def too_large(_):
    flash("The submitted request was too large.", "danger")
    return redirect(url_for("dashboard"))

with app.app_context():
    db.create_all()

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=int(os.environ.get("PORT", 5000)), debug=False)
