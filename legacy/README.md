# Legacy CLI (preserved)

This folder contains the **original** Class-XII Marriage Bureau Management program, kept
**unchanged** for reference and historical/backward-compatibility purposes.

| File | Purpose |
|------|---------|
| `tables.py` | Creates the MySQL database and the `legends_details`, `girls_details`, `user_id` tables. |
| `main1.py` | Console register / login. |
| `py.py` | Console menu: add male/female customers and search by profession/appearance. |

> ⚠️ **These scripts are not maintained and contain known issues** (SQL injection, plaintext
> passwords, hardcoded credentials). They are retained only to document the original workflow.
> **Use the web application in the repository root instead** — it re-implements every feature
> here, securely.

## Running the legacy program (optional)

Requires a local MySQL server and `mysql-connector-python`:

```bash
pip install mysql-connector-python
python legacy/tables.py    # one-time schema setup (edit credentials first)
python legacy/main1.py     # register / login
```

The credentials and database name are hardcoded inside the files — edit them to match your
MySQL setup before running.
