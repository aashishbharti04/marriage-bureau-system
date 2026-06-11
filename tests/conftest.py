"""Shared pytest fixtures."""

from __future__ import annotations

import pytest

from app import create_app
from app.config import TestingConfig
from app.extensions import db as _db
from app.models import User


@pytest.fixture()
def app():
    application = create_app(TestingConfig)
    with application.app_context():
        _db.create_all()
        yield application
        _db.session.remove()
        _db.drop_all()


@pytest.fixture()
def client(app):
    return app.test_client()


@pytest.fixture()
def user(app):
    u = User(username="tester")
    u.set_password("secret123")
    _db.session.add(u)
    _db.session.commit()
    return u


@pytest.fixture()
def auth_client(client, user):
    """A test client with an authenticated session."""
    client.post("/login", data={"username": "tester", "password": "secret123"})
    return client
