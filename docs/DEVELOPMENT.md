# Development Setup Guide

Everything you need to start hacking on Marriage Bureau System.

## Prerequisites

- Python **3.10+**
- `git`
- (Optional) MySQL/PostgreSQL if you don't want to use the bundled SQLite

## Setup

```bash
git clone https://github.com/aashishbharti04/marriage-bureau-system.git
cd marriage-bureau-system

python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate

pip install -r requirements-dev.txt # includes test + lint tooling
cp .env.example .env                 # Windows: copy .env.example .env
```

Edit `.env` and set a `SECRET_KEY` (any value is fine for dev).

## Running

```bash
python run.py --seed     # one-time: creates demo user + sample data
python run.py            # start the dev server with auto-reload
```

- App: <http://127.0.0.1:5000>
- Demo login: **demo / demo123**

Custom host/port:
```bash
python run.py --host 0.0.0.0 --port 8080
```

## Project layout

See [`FOLDER_STRUCTURE.md`](FOLDER_STRUCTURE.md) and [`ARCHITECTURE.md`](ARCHITECTURE.md).

The golden rule: **routes are thin, services hold logic, forms hold validation.**

## Testing

```bash
pytest                       # run all tests
pytest -v                    # verbose
pytest tests/test_api.py     # a single file
pytest -k "search"           # tests matching an expression
pytest --cov=app --cov-report=term-missing   # coverage
```

Tests use an in-memory SQLite database (`TestingConfig`) and never touch your dev data.

## Linting & formatting

```bash
ruff check .                 # lint
ruff check . --fix           # auto-fix
black .                      # format
black --check .              # verify formatting (what CI runs)
```

Config lives in `pyproject.toml` (line length 100; `legacy/` is excluded).

## Common tasks

### Reset the database
```bash
rm instance/marriage_bureau.db      # Windows: del instance\marriage_bureau.db
python run.py --seed
```

### Use MySQL instead of SQLite
```bash
# in .env
DATABASE_URL=mysql+pymysql://root:password@localhost:3306/marriage_bureau
```
Create the database first (`CREATE DATABASE marriage_bureau;`); tables are created on boot.

### Regenerate screenshots
```bash
python run.py --seed
python run.py &                      # run the server
python scripts/capture_screenshots.py
```

## Adding a feature (worked example)

To add a "notes" field to candidates:

1. **Model** — add `notes = db.Column(db.Text)` in `app/models.py` and to `to_dict()`.
2. **Form** — add a `notes` field in `app/forms.py`.
3. **Service** — include `notes` in `create_candidate()`.
4. **Template** — render the field in `templates/candidates/add.html` and `detail.html`.
5. **Test** — extend `tests/test_candidates.py`.
6. Run `pytest` and `ruff check .`.

## Git workflow

```bash
git checkout -b feat/candidate-notes
# …make changes…
pytest && ruff check .
git commit -m "feat: add notes field to candidates"
git push -u origin feat/candidate-notes
```

Open a PR using the template. See [`CONTRIBUTING.md`](../CONTRIBUTING.md).

## Troubleshooting

| Symptom | Fix |
|---------|-----|
| `RuntimeError: SECRET_KEY must be set` | You're in `production` env without a real key — set `FLASK_ENV=development` or a `SECRET_KEY`. |
| Styling looks unstyled | Hard-refresh (Ctrl/Cmd+Shift+R) to bust the CSS cache. |
| `OperationalError: no such table` | Delete `instance/*.db` and restart, or run `--seed`. |
| Port already in use | `python run.py --port 5001`. |
