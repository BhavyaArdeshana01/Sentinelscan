<div align="center">

# SentinelScan
### Mini Web Vulnerability Scanner

**A lightweight Flask-based tool for learning passive web security assessment.**

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-3.x-000000?logo=flask&logoColor=white)
![Database](https://img.shields.io/badge/Database-SQLite-003B57?logo=sqlite&logoColor=white)
![Tests](https://img.shields.io/badge/Tests-pytest-0A9EDC?logo=pytest&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-green.svg)

[Features](#-features) · [Screenshots](#-screenshots) · [Quick start](#-quick-start) · [Architecture](#-how-it-works) · [Security](#-security--responsible-use)

</div>

---

## Overview

SentinelScan is an educational web application that performs **small, passive checks** against a website and presents the observations in a dashboard. It checks response headers, cookie attributes, and a few basic HTML/configuration signals. Results are saved in a local SQLite database and can be exported as PDF or JSON reports.

The project is intended for cybersecurity learning, classroom demonstrations, and assessing websites you own or are explicitly authorized to test. It is not an exploit framework or a replacement for a professional security assessment.

## ✨ Features

| Feature | What it does |
|---|---|
| User accounts | Registration, login, password hashing, and CSRF protection |
| Passive URL checks | Makes a limited number of ordinary HTTP GET requests |
| Security-header review | Checks for common browser security headers |
| Cookie review | Observes Secure, HttpOnly, and SameSite attributes |
| Basic page checks | Reports a missing HTML title and selected information-disclosure signals |
| Risk summary | Provides a simple prioritization score and A–F heuristic grade |
| OWASP references | Adds educational OWASP Top 10 (2021) category mappings |
| Scan history | Stores each user's scans and findings in SQLite |
| Exportable reports | Downloads individual scan results as PDF or JSON |
| Responsive dashboard | Bootstrap-based interface for desktop and mobile screens |
| Automated tests | pytest tests for scoring, validation, and database behavior |

## 🖥️ Screenshots

Screenshots are intentionally kept separate from the application source. Run the app locally and capture your own real application screens before publishing. Save PNG files in `screenshots/` using these suggested names:

| Suggested file | Screen to capture |
|---|---|
| `01-landing.png` | SentinelScan landing page |
| `02-dashboard.png` | Dashboard after signing in |
| `03-new-scan.png` | New scan form |
| `04-scan-results.png` | Results page showing findings and severity |
| `05-scan-history.png` | Saved scan history |
| `06-report-preview.png` | Opened PDF report |

See [`docs/SCREENSHOTS.md`](docs/SCREENSHOTS.md) for capture guidance. Once added, display them here with Markdown image links, for example: `![Dashboard](screenshots/02-dashboard.png)`.

## 🧰 Tech stack

- **Backend:** Python, Flask
- **Authentication:** Flask-Login, Werkzeug password hashing, Flask-WTF CSRF protection
- **Database:** SQLite with Flask-SQLAlchemy
- **HTTP and parsing:** Requests, Beautiful Soup
- **PDF generation:** ReportLab
- **Frontend:** HTML, Bootstrap 5, CSS, JavaScript
- **Testing:** pytest

## 🚀 Quick start

### Requirements

- Python 3.10 or newer
- pip
- Internet access for installing Python packages and reaching public websites

### 1. Clone the repository

```bash
git clone https://github.com/<YOUR-USERNAME>/sentinelscan.git
cd sentinelscan
```

### 2. Create and activate a virtual environment

**Windows PowerShell**

```powershell
py -3 -m venv .venv
.venv\Scripts\Activate.ps1
```

If PowerShell blocks activation, use `.venv\Scripts\python.exe` for the commands below, or allow activation for the current terminal session only:

```powershell
Set-ExecutionPolicy -Scope Process Bypass
.venv\Scripts\Activate.ps1
```

**Kali Linux / macOS / Linux**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### 4. Set a secret key

**Windows PowerShell**

```powershell
$env:SECRET_KEY = (python -c "import secrets; print(secrets.token_hex(32))")
```

**Kali Linux / macOS / Linux**

```bash
export SECRET_KEY="$(python -c 'import secrets; print(secrets.token_hex(32))')"
```

For repeatable local sessions, keep your own secret in your shell environment. Never commit real secrets or a `.env` file.

### 5. Start SentinelScan

```bash
python app.py
```

Open **http://127.0.0.1:5000** in your browser, create an account, sign in, and submit a website you are authorized to assess.

The app binds to `127.0.0.1` by default so it is available only from your local machine.

## 🧪 Run tests

```bash
pytest -q
```

## 🧭 How it works

1. A signed-in user submits a website URL and confirms they have permission to assess it.
2. SentinelScan validates the URL and applies destination/port restrictions.
3. The scanner makes a bounded sequence of ordinary GET requests and checks response metadata and a limited amount of HTML.
4. Findings are assigned educational severity labels and summarized into a heuristic score/grade.
5. The scan and its findings are stored in SQLite under the current user's account.
6. The user can revisit the result and download PDF or JSON output.

```mermaid
flowchart TD
    A[User signs in] --> B[Submit authorized URL]
    B --> C[URL validation and destination checks]
    C --> D[Passive HTTP and HTML checks]
    D --> E[Findings and heuristic score]
    E --> F[(SQLite database)]
    F --> G[Dashboard and scan history]
    F --> H[PDF / JSON export]
```

## 📁 Project structure

```text
sentinelscan/
├── app.py                  # Flask routes and application setup
├── config.py               # Configuration defaults
├── database.py             # User, Scan, and Finding models
├── requirements.txt        # Python dependencies
├── .env.example            # Safe environment-variable template
├── scanner/
│   ├── engine.py           # URL validation and passive checks
│   ├── owasp.py            # Educational OWASP mappings
│   ├── reports.py          # PDF report generation
│   └── scoring.py          # Heuristic risk summary
├── templates/              # Jinja2 HTML templates
├── static/                 # CSS and JavaScript
├── tests/                  # pytest tests
├── screenshots/            # Project screenshots (add your captures)
├── docs/                   # Project and screenshot documentation
├── reports/                # Generated reports (not committed)
└── README.md
```

## 🗃️ Database

SentinelScan uses SQLite. On first launch, Flask-SQLAlchemy creates the database under Flask's instance directory (normally `instance/scanner.db`). The database contains:

- `user` — account name, email, and password hash (never the plain-text password)
- `scan` — target URL, final URL, HTTP status, timestamp, score, and grade
- `finding` — finding title, severity, category, explanation, recommendation, evidence, and OWASP mapping

The `instance/` directory and database files are excluded from Git by `.gitignore`. Each signed-in user's scan history is filtered by account ownership.

## ⚠️ Security & responsible use

- Only scan websites you own or have explicit permission to assess.
- This tool performs passive checks only. It does not exploit findings, brute-force accounts, submit forms, crawl a site, or attempt authentication bypasses.
- Public targets are restricted to standard HTTP/HTTPS ports. Non-public IP destinations are rejected, redirects are revalidated, and request time/body size are bounded. These controls reduce risk but are **not a guarantee against every network-layer or DNS-rebinding scenario**.
- Localhost is allowed for local development.
- The score is **CVSS-inspired, not an official CVSS score**. OWASP labels are approximate educational mappings.
- A missing header does not automatically mean a site is vulnerable. Interpret results in context.
- Do not expose the Flask development server to the public internet. A production deployment needs a production WSGI server, HTTPS, a strong persistent secret, rate limiting, monitoring, and network egress controls.

For reporting a security concern, see [`SECURITY.md`](SECURITY.md).

## 🛣️ Roadmap

- [ ] Add real application screenshots to `screenshots/`
- [ ] Add scan filtering and pagination
- [ ] Add configurable scan profiles and export branding
- [ ] Add deployment configuration for a production WSGI server
- [ ] Expand automated tests for route authorization and report downloads

## 🤝 Contributing

Issues and pull requests are welcome. Please read [`CONTRIBUTING.md`](CONTRIBUTING.md) before making changes.

## 📄 License

This project is licensed under the MIT License. See [`LICENSE`](LICENSE).

---

<div align="center">

**SentinelScan — learn, inspect, and improve web security responsibly.**

</div>
