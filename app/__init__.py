"""Application factory.

Usage::

    from app import create_app
    app = create_app()

The factory pattern keeps the app configurable (dev / test / prod) and free of
import-time side effects, which makes testing and deployment straightforward.
"""

from __future__ import annotations

from pathlib import Path

from dotenv import load_dotenv
from flask import Flask, render_template

from .config import Config, get_config
from .extensions import compress, csrf, db, limiter

load_dotenv()  # read .env if present (no-op in production where env is set)


def create_app(config: type[Config] | None = None) -> Flask:
    app = Flask(__name__, instance_relative_config=True)
    app.config.from_object(config or get_config())

    # Ensure the instance folder (SQLite lives here) exists.
    Path(app.instance_path).mkdir(parents=True, exist_ok=True)

    _init_extensions(app)
    _register_blueprints(app)
    _register_error_handlers(app)
    _register_security_headers(app)
    _register_context(app)

    with app.app_context():
        db.create_all()

    return app


def _init_extensions(app: Flask) -> None:
    db.init_app(app)
    csrf.init_app(app)
    compress.init_app(app)
    limiter.init_app(app)


def _register_blueprints(app: Flask) -> None:
    from .api.routes import api_bp
    from .auth.routes import auth_bp
    from .candidates.routes import candidates_bp
    from .main.routes import main_bp

    app.register_blueprint(main_bp)
    app.register_blueprint(auth_bp)
    app.register_blueprint(candidates_bp)
    app.register_blueprint(api_bp)
    csrf.exempt(api_bp)  # API uses its own auth; CSRF applies to browser forms


def _register_error_handlers(app: Flask) -> None:
    @app.errorhandler(404)
    def not_found(_e):
        return render_template("errors/404.html"), 404

    @app.errorhandler(403)
    def forbidden(_e):
        return render_template("errors/403.html"), 403

    @app.errorhandler(429)
    def too_many(_e):
        return render_template("errors/429.html"), 429

    @app.errorhandler(500)
    def server_error(_e):  # pragma: no cover - hard to trigger in tests
        db.session.rollback()
        return render_template("errors/500.html"), 500


def _register_security_headers(app: Flask) -> None:
    @app.after_request
    def set_secure_headers(response):
        response.headers.setdefault("X-Content-Type-Options", "nosniff")
        response.headers.setdefault("X-Frame-Options", "DENY")
        response.headers.setdefault("Referrer-Policy", "strict-origin-when-cross-origin")
        response.headers.setdefault(
            "Content-Security-Policy",
            "default-src 'self'; img-src 'self' data:; "
            "style-src 'self' 'unsafe-inline'; script-src 'self'; "
            "font-src 'self'; base-uri 'self'; frame-ancestors 'none'",
        )
        return response


def _register_context(app: Flask) -> None:
    @app.context_processor
    def inject_globals():
        return {
            "APP_NAME": app.config["APP_NAME"],
            "APP_DESCRIPTION": app.config["APP_DESCRIPTION"],
        }
