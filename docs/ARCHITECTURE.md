# Architecture

This document describes how Marriage Bureau System is put together and the reasoning behind the
key decisions.

## High-level overview

```
                       ┌─────────────────────────────────────────────┐
   Browser  ───────▶   │                Flask application              │
   (HTML/JS)           │                                              │
                       │  ┌────────────┐   ┌─────────────────────┐    │
   HTTP / JSON         │  │ Blueprints │──▶│   Service layer      │    │
   ───────────────▶    │  │ auth       │   │ candidates/service   │    │
                       │  │ candidates │   │ (business logic)     │    │
                       │  │ api        │   └──────────┬──────────┘    │
                       │  │ main       │              │               │
                       │  └─────┬──────┘              ▼               │
                       │        │            ┌────────────────┐       │
                       │   Jinja2 templates  │  SQLAlchemy ORM │       │
                       │   + static assets   │   (models.py)   │       │
                       │        │            └───────┬────────┘       │
                       └────────┼────────────────────┼───────────────┘
                                ▼                     ▼
                          Rendered HTML       SQLite / MySQL / Postgres
```

## Design principles

1. **Application factory** (`create_app`) — no import-time side effects, easy to test and to run
   under different configs (development / testing / production).
2. **Blueprints** split the app by concern: `auth`, `candidates`, `api`, `main`.
3. **Layered separation**:
   - `routes.py` — HTTP concerns only (parse request, call service, render/redirect).
   - `service.py` — business logic and database queries (reusable by web *and* API).
   - `forms.py` — validation rules in one place (shared by web forms and the API).
   - `models.py` — the data model.
4. **Security by default** — see below.
5. **Progressive enhancement** — the UI works without JavaScript; JS adds theme switching,
   reveal animations, counters and skeleton swaps.

## Data model

The original project had two near-identical tables, `legends_details` (grooms) and
`girls_details` (brides). These are unified into a single **`Candidate`** model with a
`gender` enum discriminator. This:

- removes the duplicated schema and the copy-pasted insert/search code,
- keeps the "search grooms" / "search brides" features as simple filters,
- makes cross-cutting features (stats, global search) trivial.

```
User                         Candidate
────                         ─────────
id            PK             id            PK
username      unique         name          indexed
password_hash                gender        enum(male, female), indexed
created_at                   address
                             caste         indexed
                             appearance    indexed
                             age
                             profession    indexed
                             phone
                             created_at
```

## Request lifecycle (example: add a candidate)

1. `GET /candidates/add` → `candidates.routes.add` renders `candidates/add.html` with a
   `CandidateForm`.
2. User submits → `POST /candidates/add`.
3. Flask-WTF validates the CSRF token; `CandidateForm.validate_on_submit()` validates input.
4. On success, `service.create_candidate()` inserts via the ORM and commits.
5. A flash message is set and the user is redirected to the registry (`PRG` pattern).

## Security architecture

| Concern | Mitigation |
|---------|-----------|
| SQL injection | SQLAlchemy ORM — all queries parameterised |
| Password storage | Werkzeug `generate_password_hash` / `check_password_hash` |
| CSRF | Flask-WTF tokens on every state-changing form |
| Session security | Signed, `HttpOnly`, `SameSite=Lax` cookies; `Secure` in prod |
| Brute force | Flask-Limiter on `/login` and `/register` |
| Clickjacking / MIME sniffing | `X-Frame-Options`, `X-Content-Type-Options` headers |
| XSS | Jinja2 auto-escaping + a Content-Security-Policy header |
| Secrets | Loaded from environment (`.env`), never committed |

## Configuration & environments

`app/config.py` defines `Development`, `Testing`, and `Production` configs selected via
`FLASK_ENV`. Production refuses to start with the default dev `SECRET_KEY`. See
[CONFIGURATION in the README](../README.md#-configuration).

## Extensibility

- **New entity?** Add a model, a service module, a blueprint, and templates — mirror the
  `candidates` package.
- **New database?** Set `DATABASE_URL`; SQLAlchemy handles the dialect.
- **Background jobs / email?** Wire a new extension in `extensions.py` and initialise it in
  `create_app`.
