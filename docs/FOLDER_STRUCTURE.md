# Folder Structure

```
marriage-bureau-system/
│
├── app/                          # Application package
│   ├── __init__.py               # Application factory (create_app), extension init,
│   │                             #   error handlers, security headers, context globals
│   ├── config.py                 # Environment-based config (dev / testing / production)
│   ├── extensions.py             # Extension singletons: db, csrf, limiter, compress
│   ├── models.py                 # SQLAlchemy models: User, Candidate, Gender enum
│   ├── forms.py                  # WTForms: RegisterForm, LoginForm, CandidateForm
│   ├── seed.py                   # Demo-data seeding (demo user + sample candidates)
│   │
│   ├── auth/                     # Authentication blueprint
│   │   ├── routes.py             #   register / login / logout
│   │   └── utils.py              #   login_required, current_user, login/logout helpers
│   │
│   ├── candidates/               # Candidate feature blueprint
│   │   ├── routes.py             #   list / add / detail / delete (web)
│   │   └── service.py            #   business logic + queries (used by web AND api)
│   │
│   ├── api/                      # JSON REST blueprint
│   │   └── routes.py             #   /api/v1/* endpoints
│   │
│   ├── main/                     # Landing + dashboard blueprint
│   │   └── routes.py             #   /, /dashboard, /healthz
│   │
│   ├── templates/                # Jinja2 templates
│   │   ├── base.html             #   Root layout (SEO meta, theme bootstrap)
│   │   ├── home.html             #   Marketing landing page
│   │   ├── dashboard.html        #   Authenticated dashboard
│   │   ├── auth/                 #   login.html, register.html
│   │   ├── candidates/           #   index.html, add.html, detail.html
│   │   ├── errors/               #   403, 404, 429, 500 pages
│   │   └── partials/             #   navbar, footer, flashes, field macro, cards, states
│   │
│   └── static/                   # Static assets (no build step required)
│       ├── css/styles.css        #   Design system: tokens, light/dark, responsive
│       ├── js/main.js            #   Theme, nav, reveal, counters, skeletons, flashes
│       └── img/favicon.svg
│
├── tests/                        # pytest suite
│   ├── conftest.py               #   Fixtures: app, client, user, auth_client
│   ├── test_auth.py
│   ├── test_candidates.py
│   └── test_api.py
│
├── docs/                         # Documentation
│   ├── ARCHITECTURE.md
│   ├── FOLDER_STRUCTURE.md       #   (this file)
│   ├── API.md
│   ├── DEPLOYMENT.md
│   ├── DEVELOPMENT.md
│   └── assets/                   #   README screenshots
│
├── legacy/                       # Original CLI program (preserved, unmaintained)
│   ├── main1.py · py.py · tables.py
│   └── README.md
│
├── scripts/
│   └── capture_screenshots.py    # Playwright screenshot generator
│
├── .github/
│   ├── ISSUE_TEMPLATE/           # bug_report.yml, feature_request.yml, config.yml
│   ├── PULL_REQUEST_TEMPLATE.md
│   └── workflows/ci.yml          # Lint, test (matrix), build, docker
│
├── instance/                     # (git-ignored) runtime data — SQLite DB lives here
│
├── run.py                        # Dev entry point (python run.py [--seed])
├── wsgi.py                       # Production WSGI entry point (gunicorn/waitress)
├── Dockerfile · .dockerignore · Procfile
├── requirements.txt · requirements-dev.txt
├── pyproject.toml                # ruff / black / pytest / coverage config
├── .env.example · .gitignore
├── README.md · LICENSE · CHANGELOG.md
├── CONTRIBUTING.md · CODE_OF_CONDUCT.md · SECURITY.md
```

## Where things live (quick reference)

| I want to… | Edit |
|------------|------|
| Add/modify a page | `app/<blueprint>/routes.py` + `app/templates/...` |
| Change business logic or a query | `app/candidates/service.py` |
| Change validation rules | `app/forms.py` |
| Change the data model | `app/models.py` |
| Restyle the UI | `app/static/css/styles.css` |
| Add client interactivity | `app/static/js/main.js` |
| Change configuration | `app/config.py` + `.env` |
| Add an API endpoint | `app/api/routes.py` |
| Add a test | `tests/` |
