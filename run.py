"""Developer entry point.

Run the dashboard locally::

    python run.py

Optionally seed demo data first::

    python run.py --seed
"""

from __future__ import annotations

import argparse
import os

from app import create_app
from app.seed import seed_demo_data


def main() -> None:
    parser = argparse.ArgumentParser(description="Marriage Bureau System")
    parser.add_argument("--seed", action="store_true", help="Insert demo data and exit")
    parser.add_argument("--host", default=os.environ.get("HOST", "127.0.0.1"))
    parser.add_argument("--port", type=int, default=int(os.environ.get("PORT", 5000)))
    args = parser.parse_args()

    app = create_app()

    if args.seed:
        with app.app_context():
            created = seed_demo_data()
        print(f"Seeded demo data ({created} candidates, login: demo / demo123).")
        return

    app.run(host=args.host, port=args.port, debug=app.config.get("DEBUG", False))


if __name__ == "__main__":
    main()
