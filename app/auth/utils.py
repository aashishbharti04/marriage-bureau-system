"""Auth helpers: the ``login_required`` decorator and current-user lookup.

A lightweight session-based scheme is used (no third-party auth dependency)
to keep the project approachable, while still hashing passwords and guarding
routes properly.
"""

from __future__ import annotations

from collections.abc import Callable
from functools import wraps

from flask import flash, redirect, session, url_for

from ..extensions import db
from ..models import User


def current_user() -> User | None:
    """Return the logged-in :class:`User`, or ``None``."""
    user_id = session.get("user_id")
    if user_id is None:
        return None
    return db.session.get(User, user_id)


def login_user(user: User) -> None:
    session.clear()
    session["user_id"] = user.id
    session.permanent = True


def logout_user() -> None:
    session.clear()


def login_required(view: Callable) -> Callable:
    """Redirect anonymous users to the login page."""

    @wraps(view)
    def wrapped(*args, **kwargs):
        if current_user() is None:
            flash("Please sign in to continue.", "warning")
            return redirect(url_for("auth.login"))
        return view(*args, **kwargs)

    return wrapped
