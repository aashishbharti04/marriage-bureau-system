# Changelog

All notable changes to this project are documented here.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [2.0.0] — 2026-06-11

The complete transformation from a command-line script into a production-ready web application.

### Added
- **Flask web application** using the app-factory pattern with blueprints
  (`auth`, `candidates`, `api`, `main`).
- **Modern responsive dashboard** with light/dark mode, skeleton loaders, empty/error states,
  smooth animations and accessible markup.
- **Secure authentication** — registration & login with hashed passwords, session hardening,
  CSRF protection and rate limiting.
- **Candidate registry** unifying the old `legends_details` (grooms) and `girls_details`
  (brides) tables into a single `Candidate` model with a `gender` discriminator.
- **Search & filtering** by free text, role, profession and appearance.
- **JSON REST API** (`/api/v1/...`) mirroring every candidate feature, documented in `docs/API.md`.
- **Security headers** (CSP, X-Frame-Options, X-Content-Type-Options, Referrer-Policy).
- **Test suite** (pytest) covering auth, candidates and the API.
- **Tooling & CI** — ruff, black, GitHub Actions (build, lint, test).
- **Documentation** — architecture, folder structure, API, deployment and development guides.
- **Open-source scaffolding** — README with screenshots, MIT license, contributing guide,
  code of conduct, security policy, issue/PR templates, `.env.example`.
- **Docker** support and a `/healthz` liveness endpoint.
- Demo-data seeding (`python run.py --seed`).

### Changed
- Replaced raw string-concatenated SQL with the SQLAlchemy ORM (parameterised queries).
- Replaced hardcoded MySQL credentials with environment-based configuration.
- Default database is now zero-config SQLite (MySQL still supported via `DATABASE_URL`).

### Fixed
- **SQL injection** present in every original query.
- **Plaintext password storage** — passwords are now hashed.
- Broken login query (stray whitespace) that prevented valid logins.
- Search loops that only ever displayed the first matching row.
- Invalid `CREATE TABLE` statements (unbalanced parentheses, missing `TABLE` keyword).
- Inconsistent column naming (`appreance`/`appearence`/`appearance`).

### Security
- Input validation on all forms and API endpoints.
- Hardened, signed session cookies; CSRF tokens on all state-changing requests.
- Secrets moved out of source control.

### Preserved
- Original CLI scripts retained verbatim under `legacy/` for reference and backward compatibility.

## [1.0.0] — Legacy (pre-2026)

- Original Class-XII command-line Marriage Bureau Management program
  (`legacy/main1.py`, `legacy/py.py`, `legacy/tables.py`) using Python + MySQL.
