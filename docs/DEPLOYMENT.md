# Deployment Guide

This guide covers running Marriage Bureau System in production.

## Production checklist

Before going live:

- [ ] `FLASK_ENV=production`
- [ ] Strong `SECRET_KEY` — `python -c "import secrets; print(secrets.token_hex(32))"`
- [ ] `SESSION_COOKIE_SECURE=true` (you are serving over **HTTPS**)
- [ ] A real database via `DATABASE_URL` (MySQL/PostgreSQL), not the bundled SQLite
- [ ] `RATELIMIT_STORAGE_URI=redis://…` for shared, persistent rate limits
- [ ] Run behind a production WSGI server (gunicorn/waitress) and a reverse proxy (nginx/Caddy)
- [ ] Database backups configured

> The app refuses to boot in `production` if `SECRET_KEY` is left at the dev default.

## Option 1 — WSGI server (bare metal / VM)

**Linux (gunicorn):**
```bash
pip install -r requirements.txt
export FLASK_ENV=production
export SECRET_KEY="$(python -c 'import secrets;print(secrets.token_hex(32))')"
export DATABASE_URL="mysql+pymysql://user:pass@db-host:3306/marriage_bureau"
gunicorn wsgi:app --bind 0.0.0.0:8000 --workers 3 --access-logfile -
```

**Windows (waitress):**
```powershell
pip install -r requirements.txt
$env:FLASK_ENV = "production"
$env:SECRET_KEY = "your-strong-secret"
waitress-serve --port=8000 wsgi:app
```

### Reverse proxy (nginx example)

```nginx
server {
    listen 80;
    server_name your-domain.com;

    location / {
        proxy_pass http://127.0.0.1:8000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }
}
```

## Option 2 — Docker

```bash
docker build -t marriage-bureau-system .
docker run -d -p 8000:8000 --env-file .env --name mbs marriage-bureau-system
```

The image runs gunicorn as a non-root user and includes a `HEALTHCHECK` hitting `/healthz`.

### docker-compose (app + MySQL)

```yaml
services:
  web:
    build: .
    ports: ["8000:8000"]
    env_file: .env
    environment:
      DATABASE_URL: mysql+pymysql://mbs:mbs@db:3306/marriage_bureau
    depends_on: [db]
  db:
    image: mysql:8
    environment:
      MYSQL_DATABASE: marriage_bureau
      MYSQL_USER: mbs
      MYSQL_PASSWORD: mbs
      MYSQL_ROOT_PASSWORD: root
    volumes: ["mysql-data:/var/lib/mysql"]
volumes:
  mysql-data:
```

## Option 3 — PaaS (Render / Railway / Heroku-style)

A `Procfile` is included:

```
web: gunicorn wsgi:app --bind 0.0.0.0:$PORT --workers 3
```

Set the environment variables (`SECRET_KEY`, `DATABASE_URL`, `FLASK_ENV=production`,
`SESSION_COOKIE_SECURE=true`) in your platform's dashboard. Point the health check at `/healthz`.

## Database setup

The app calls `db.create_all()` on startup, creating tables automatically. For controlled
schema migrations in larger deployments, consider adding Flask-Migrate (Alembic).

## Health checks

`GET /healthz` returns `{"status": "ok"}` with HTTP 200 — use it for load balancer and
platform liveness/readiness probes.

## Logs & monitoring

- gunicorn `--access-logfile -` / `--error-logfile -` stream to stdout/stderr.
- In Docker/PaaS these are captured automatically.
- Consider wiring an error tracker (e.g. Sentry) by initialising it in `create_app`.
