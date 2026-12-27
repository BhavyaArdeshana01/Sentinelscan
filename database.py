from flask_login import UserMixin
from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

class User(UserMixin, db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(40), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(255), nullable=False)
    created_at = db.Column(db.DateTime(timezone=True), server_default=db.func.now())
    scans = db.relationship("Scan", backref="owner", cascade="all, delete-orphan", lazy=True)

class Scan(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("user.id"), nullable=False)
    target_url = db.Column(db.String(2048), nullable=False)
    final_url = db.Column(db.String(2048), nullable=False)
    status_code = db.Column(db.Integer)
    scanned_at = db.Column(db.DateTime(timezone=True), nullable=False)
    score = db.Column(db.Float, nullable=False, default=0)
    grade = db.Column(db.String(2), nullable=False, default="A")
    summary_json = db.Column(db.Text, nullable=False, default="{}")
    created_at = db.Column(db.DateTime(timezone=True), server_default=db.func.now())
    findings = db.relationship("Finding", backref="scan", cascade="all, delete-orphan", lazy=True)

class Finding(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    scan_id = db.Column(db.Integer, db.ForeignKey("scan.id"), nullable=False)
    title = db.Column(db.String(200), nullable=False)
    severity = db.Column(db.String(20), nullable=False)
    category = db.Column(db.String(80), nullable=False)
    description = db.Column(db.Text, nullable=False)
    recommendation = db.Column(db.Text, nullable=False)
    evidence = db.Column(db.String(500), default="")
    cvss_style_score = db.Column(db.Float, nullable=False, default=0)
    owasp = db.Column(db.String(120), nullable=False)
