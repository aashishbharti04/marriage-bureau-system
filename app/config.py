"""Application configuration.

Settings are read from environment variables (12-factor style) so that no
secret ever lives in source control. See ``.env.example`` for the full list.
"""

from __future__ import annotations

import os
from datetime import timedelta
from pathlib import Path

# Project root: <repo>/app/config.py -> <repo>
BASE_DIR = Path(__file__).resolve().parent.parent


def _bool(value: str | None, default: bool = False) -> bool:
    """Parse a truthy environment string into a bool."""
    if value is None:
        return default
    return value.strip().lower() in {"1", "true", "yes", "on"}


class Config:
    """Base configuration shared by every environment."""

    # ── Security ────────────────────────────────────────────────────────
    SECRET_KEY = os.environ.get("SECRET_KEY", "dev-only-change-me")
    WTF_CSRF_ENABLED = True
    WTF_CSRF_TIME_LIMIT = None  # token valid for the whole session

    # Session cookie hardening
    SESSION_COOKIE_HTTPONLY = True
    SESSION_COOKIE_SAMESITE = "Lax"
    SESSION_COOKIE_SECURE = _bool(os.environ.get("SESSION_COOKIE_SECURE"), False)
    PERMANENT_SESSION_LIFETIME = timedelta(days=7)

    # ── Database ────────────────────────────────────────────────────────
    # Defaults to a zero-config SQLite file so the app runs out of the box.
    # Point DATABASE_URL at MySQL to honour the original stack, e.g.:
    #   mysql+pymysql://root:password@localhost/marriage_bureau
    SQLALCHEMY_DATABASE_URI = os.environ.get(
        "DATABASE_URL", f"sqlite:///{BASE_DIR / 'instance' / 'marriage_bureau.db'}"
    )
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    SQLALCHEMY_ENGINE_OPTIONS = {"pool_pre_ping": True}

    # ── Rate limiting ───────────────────────────────────────────────────
    RATELIMIT_STORAGE_URI = os.environ.get("RATELIMIT_STORAGE_URI", "memory://")
    RATELIMIT_DEFAULT = os.environ.get("RATELIMIT_DEFAULT", "200 per hour")

    # ── App metadata (surfaced in templates / SEO) ──────────────────────
    APP_NAME = os.environ.get("APP_NAME", "Marriage Bureau System")
    APP_DESCRIPTION = (
        "A modern, secure matrimonial management dashboard for registering "
        "candidates and finding matches."
    )


class DevelopmentConfig(Config):
    DEBUG = True


class TestingConfig(Config):
    TESTING = True
    WTF_CSRF_ENABLED = False
    SQLALCHEMY_DATABASE_URI = "sqlite:///:memory:"
    RATELIMIT_ENABLED = False


class ProductionConfig(Config):
    DEBUG = False
    SESSION_COOKIE_SECURE = _bool(os.environ.get("SESSION_COOKIE_SECURE"), True)

    def __init__(self) -> None:
        if self.SECRET_KEY == "dev-only-change-me":
            raise RuntimeError("SECRET_KEY must be set to a strong random value in production.")


config_by_name: dict[str, type[Config]] = {
    "development": DevelopmentConfig,
    "testing": TestingConfig,
    "production": ProductionConfig,
}


def get_config(name: str | None = None) -> type[Config]:
    """Resolve a config class from a name or the FLASK_ENV env var."""
    env = name or os.environ.get("FLASK_ENV", "development")
    return config_by_name.get(env, DevelopmentConfig)
