<div align="center">

<img src="docs/assets/landing.png" alt="Marriage Bureau System" width="100%" />

# 💍 Marriage Bureau System

### A modern, secure, open-source matrimonial management dashboard

Register grooms and brides, search by profession, caste or appearance, and run your entire
bureau from one beautiful, responsive dashboard — with dark mode, a JSON API, and a hardened
Flask backend.

[![CI](https://github.com/aashishbharti04/marriage-bureau-system/actions/workflows/ci.yml/badge.svg)](https://github.com/aashishbharti04/marriage-bureau-system/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-e11d48.svg)](LICENSE)
[![Python](https://img.shields.io/badge/python-3.10%2B-blue.svg)](https://www.python.org/)
[![Flask](https://img.shields.io/badge/Flask-3.x-000000.svg)](https://flask.palletsprojects.com/)
[![Code style: black](https://img.shields.io/badge/code%20style-black-000000.svg)](https://github.com/psf/black)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](CONTRIBUTING.md)

</div>

---

## 📖 Table of Contents

- [Overview](#-overview)
- [Features](#-features)
- [Screenshots](#-screenshots)
- [Tech Stack](#-tech-stack)
- [Installation](#-installation)
- [Usage](#-usage)
- [Configuration](#-configuration)
- [API](#-api)
- [Deployment](#-deployment)
- [Project Structure](#-project-structure)
- [Testing](#-testing)
- [Contributing](#-contributing)
- [FAQ](#-faq)
- [Roadmap](#-roadmap)
- [License](#-license)
- [Contact](#-contact)

---

## 🌟 Overview

**Marriage Bureau System** began life as a small Class-XII command-line project in Python +
MySQL. This repository is its **production-grade evolution**: the same matrimonial workflow —
operator login, registering grooms/brides, and searching candidates — re-engineered into a
secure, tested, beautifully designed web application, while every original feature is preserved.

The legacy CLI scripts are kept verbatim under [`legacy/`](legacy/) for reference and backward
compatibility.

> **Why a rewrite?** The original code had SQL injection in every query, plaintext passwords,
> hardcoded credentials, and duplicated logic. This version fixes all of that with an ORM,
> hashed passwords, environment-based secrets, CSRF protection, and a clean, layered architecture.

---

## ✨ Features

| | Feature | Description |
|---|---------|-------------|
| 🔐 | **Secure authentication** | Register & sign in with hashed passwords, session hardening, rate limiting and CSRF protection. |
| 👰 | **Candidate registry** | Add grooms and brides with full profiles — name, caste, profession, appearance, age and contact. |
| 🔎 | **Smart search & filters** | Free-text search plus filter by role, profession or appearance (the original use cases, supercharged). |
| 📊 | **Live dashboard** | Animated stat cards for total candidates, grooms and brides at a glance. |
| 🌗 | **Dark & light mode** | A premium UI that follows your system preference and remembers your choice. |
| 📱 | **Fully responsive** | Mobile, tablet and desktop layouts with an accessible, keyboard-friendly interface. |
| 🧩 | **JSON REST API** | Every candidate feature is also available programmatically — see [API docs](docs/API.md). |
| ⚡ | **Polished UX** | Skeleton loaders, empty states, error pages, smooth animations and toast-style flash messages. |
| 🛡️ | **Hardened by default** | Parameterised queries, security headers (CSP, X-Frame-Options…), and 12-factor config. |
| 🧪 | **Tested & linted** | A pytest suite and ruff/black config, wired into GitHub Actions CI. |

---

## 📸 Screenshots

<div align="center">

### Landing page
<img src="docs/assets/landing.png" alt="Landing page" width="85%" />

### Dashboard — light & dark
<img src="docs/assets/dashboard.png" alt="Dashboard (light)" width="49%" />
<img src="docs/assets/dashboard-dark.png" alt="Dashboard (dark)" width="49%" />

### Candidate registry & search
<img src="docs/assets/candidates.png" alt="Candidates" width="85%" />

### Add candidate &nbsp;·&nbsp; Mobile dashboard
<img src="docs/assets/add-candidate.png" alt="Add candidate" width="55%" />
<img src="docs/assets/mobile-dashboard.png" alt="Mobile dashboard" width="28%" />

</div>

---

## 🛠 Tech Stack

- **Backend:** Python 3.10+, [Flask 3](https://flask.palletsprojects.com/) (app-factory pattern, blueprints)
- **ORM / DB:** [SQLAlchemy 2](https://www.sqlalchemy.org/) — SQLite by default, MySQL/PostgreSQL via `DATABASE_URL`
- **Security:** Flask-WTF (CSRF), Werkzeug password hashing, Flask-Limiter, hardened HTTP headers
- **Frontend:** Server-rendered Jinja2 + a dependency-free design system (CSS custom properties, vanilla JS)
- **Tooling:** pytest, ruff, black, Playwright (screenshots), GitHub Actions

---

## 🚀 Installation

### Prerequisites
- Python **3.10+**
- `pip` and (recommended) `venv`

### Quick start

```bash
# 1. Clone
git clone https://github.com/aashishbharti04/marriage-bureau-system.git
cd marriage-bureau-system

# 2. Create & activate a virtual environment
python -m venv .venv
# Windows
.venv\Scripts\activate
# macOS / Linux
source .venv/bin/activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Configure environment
cp .env.example .env          # then edit SECRET_KEY (Windows: copy .env.example .env)

# 5. (Optional) seed demo data — creates login demo / demo123 + sample candidates
python run.py --seed

# 6. Run
python run.py
```

Open <http://127.0.0.1:5000> 🎉

---

## 📚 Usage

1. **Create an account** from the landing page (or use the seeded `demo` / `demo123`).
2. **Add candidates** via **Add candidate** — choose *Groom* or *Bride* and fill the profile.
3. **Search & filter** on the **Candidates** page by name, profession, caste, appearance or role.
4. **View a profile** to see full details, call the candidate, or remove them.
5. **Toggle the theme** with the ☀️/🌙 button in the navbar — your choice is remembered.

> The original CLI program lives in [`legacy/`](legacy/). It still documents the source workflow,
> though the web app supersedes it. See [legacy/README.md](legacy/README.md).

---

## ⚙️ Configuration

All configuration is read from environment variables (see [`.env.example`](.env.example)):

| Variable | Default | Description |
|----------|---------|-------------|
| `FLASK_ENV` | `development` | `development` \| `testing` \| `production` |
| `SECRET_KEY` | _(dev placeholder)_ | Signs sessions & CSRF tokens — **required in production** |
| `DATABASE_URL` | bundled SQLite | SQLAlchemy URL; set to MySQL/Postgres for other backends |
| `HOST` / `PORT` | `127.0.0.1` / `5000` | Dev server bind address |
| `SESSION_COOKIE_SECURE` | `false` | Set `true` behind HTTPS in production |
| `RATELIMIT_STORAGE_URI` | `memory://` | Use `redis://…` for shared limits in production |
| `APP_NAME` | `Marriage Bureau System` | Branding shown across the UI |

To use the **original MySQL stack**:

```bash
DATABASE_URL=mysql+pymysql://root:yourpassword@localhost:3306/marriage_bureau
```

---

## 🔌 API

A documented JSON API mirrors the dashboard. Full reference: [`docs/API.md`](docs/API.md).

```bash
# After signing in (session cookie), e.g.:
GET    /api/v1/stats
GET    /api/v1/candidates?gender=female&profession=Teacher
POST   /api/v1/candidates        # JSON body
GET    /api/v1/candidates/<id>
DELETE /api/v1/candidates/<id>
GET    /api/v1/health            # public liveness probe
```

---

## ☁️ Deployment

The app ships with a WSGI entry point ([`wsgi.py`](wsgi.py)) and a `Dockerfile`. See the full
guide in [`docs/DEPLOYMENT.md`](docs/DEPLOYMENT.md). In short:

```bash
# Production server (Linux)
gunicorn "wsgi:app" --bind 0.0.0.0:8000

# Production server (Windows)
waitress-serve --port=8000 wsgi:app

# Docker
docker build -t marriage-bureau-system .
docker run -p 8000:8000 --env-file .env marriage-bureau-system
```

A `/healthz` endpoint is provided for load-balancer / platform health checks.

---

## 🗂 Project Structure

A condensed view (full breakdown in [`docs/FOLDER_STRUCTURE.md`](docs/FOLDER_STRUCTURE.md)):

```
marriage-bureau-system/
├── app/                  # Application package (factory pattern)
│   ├── __init__.py       # create_app(), extensions, error handlers, security headers
│   ├── config.py         # Environment-based configuration
│   ├── extensions.py     # db, csrf, limiter, compress singletons
│   ├── models.py         # User & Candidate (SQLAlchemy)
│   ├── forms.py          # WTForms validation
│   ├── auth/             # Register / login / logout blueprint
│   ├── candidates/       # Candidate routes + service layer
│   ├── api/              # JSON REST blueprint
│   ├── main/             # Landing + dashboard
│   ├── templates/        # Jinja2 templates & partials
│   └── static/           # CSS design system, JS, images
├── tests/                # pytest suite
├── docs/                 # Architecture, API, deployment, dev guides + screenshots
├── legacy/               # Original CLI scripts (preserved)
├── scripts/              # Tooling (screenshot capture)
├── .github/              # Issue/PR templates + CI workflows
├── run.py / wsgi.py      # Dev / production entry points
└── requirements*.txt
```

---

## 🧪 Testing

```bash
pip install -r requirements-dev.txt
pytest                    # run the suite
pytest --cov=app          # with coverage
ruff check .              # lint
black --check .           # formatting
```

---

## 🤝 Contributing

Contributions are warmly welcome! Please read [`CONTRIBUTING.md`](CONTRIBUTING.md) and our
[`CODE_OF_CONDUCT.md`](CODE_OF_CONDUCT.md). Good first issues are labelled
[`good first issue`](https://github.com/aashishbharti04/marriage-bureau-system/labels/good%20first%20issue).

1. Fork the repo & create a branch (`git checkout -b feat/amazing-thing`)
2. Make your changes with tests
3. Run `pytest` + `ruff check .`
4. Open a Pull Request using the template

---

## ❓ FAQ

<details>
<summary><b>Do I need MySQL to run this?</b></summary>

No. The app uses a zero-config SQLite database out of the box. Point `DATABASE_URL` at MySQL
or PostgreSQL only if you want to.
</details>

<details>
<summary><b>What happened to the original CLI program?</b></summary>

It's preserved unchanged in [`legacy/`](legacy/). The web app re-implements every feature it had
(login, add groom/bride, search by profession/appearance) more securely.
</details>

<details>
<summary><b>How do I reset the database?</b></summary>

Delete the SQLite file in `instance/` and restart, then optionally `python run.py --seed`.
</details>

<details>
<summary><b>Is it production-ready?</b></summary>

Yes — set a strong `SECRET_KEY`, `FLASK_ENV=production`, `SESSION_COOKIE_SECURE=true`, use a
real database and run it behind gunicorn/waitress + a reverse proxy. See
[`docs/DEPLOYMENT.md`](docs/DEPLOYMENT.md).
</details>

<details>
<summary><b>How were the screenshots generated?</b></summary>

With Playwright via [`scripts/capture_screenshots.py`](scripts/capture_screenshots.py) against
the seeded demo data.
</details>

---

## 🗺 Roadmap

See [`CHANGELOG.md`](CHANGELOG.md) for released changes. Planned ideas:

- [ ] Match suggestions between grooms & brides
- [ ] Profile photo uploads
- [ ] CSV import/export
- [ ] Pagination & saved searches
- [ ] Email notifications

---

## 📄 License

Distributed under the **MIT License**. See [`LICENSE`](LICENSE) for details.

> This project is open source and available for **educational, learning, and community
> contributions**.

---

## 📬 Contact

**Aashish Bharti**

- 📧 Email: [aashish@marketdoctorsonline.com](mailto:aashish@marketdoctorsonline.com)
- 💼 LinkedIn: [aashana1012](https://in.linkedin.com/in/aashana1012)
- 🐙 GitHub: [@aashishbharti04](https://github.com/aashishbharti04)
- ▶️ YouTube: [@CodeWithAsur](https://www.youtube.com/@CodeWithAsur)
- 📸 Instagram: [@asurwave1012](https://www.instagram.com/asurwave1012?igsh=ZDBlY2NtczJ5cmMw)

<div align="center">

---

Built with ❤️ by [Aashish Bharti](https://github.com/aashishbharti04) · © 2026 Marriage Bureau System · All rights reserved.

⭐ If this project helped you, consider giving it a star!

</div>
