"""Landing page, dashboard, and health check."""

from __future__ import annotations

from flask import Blueprint, redirect, render_template, url_for

from ..auth.utils import current_user, login_required
from ..candidates import service

main_bp = Blueprint("main", __name__)


@main_bp.route("/")
def home():
    if current_user():
        return redirect(url_for("main.dashboard"))
    return render_template("home.html")


@main_bp.route("/dashboard")
@login_required
def dashboard():
    stats = service.get_stats()
    recent = service.search_candidates()[:6]
    return render_template("dashboard.html", stats=stats, recent=recent, user=current_user())


@main_bp.route("/healthz")
def healthz():
    """Lightweight liveness probe for deployment platforms."""
    return {"status": "ok"}, 200
