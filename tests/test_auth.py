"""Tests for registration, login, and access control."""

from app.models import User


def test_register_creates_user_and_hashes_password(client, app):
    resp = client.post(
        "/register",
        data={"username": "alice", "password": "wonderland", "confirm": "wonderland"},
        follow_redirects=True,
    )
    assert resp.status_code == 200
    with app.app_context():
        user = User.query.filter_by(username="alice").first()
        assert user is not None
        # Password must never be stored in plaintext.
        assert user.password_hash != "wonderland"
        assert user.check_password("wonderland")


def test_register_rejects_mismatched_passwords(client):
    resp = client.post(
        "/register",
        data={"username": "bob", "password": "aaaaaa", "confirm": "bbbbbb"},
    )
    assert b"Passwords must match" in resp.data


def test_login_with_valid_credentials(auth_client):
    resp = auth_client.get("/dashboard")
    assert resp.status_code == 200


def test_login_with_invalid_credentials(client, user):
    resp = client.post("/login", data={"username": "tester", "password": "wrong"})
    assert b"Invalid username or password" in resp.data


def test_protected_route_redirects_anonymous(client):
    resp = client.get("/dashboard")
    assert resp.status_code == 302
    assert "/login" in resp.headers["Location"]


def test_logout(auth_client):
    auth_client.post("/logout")
    resp = auth_client.get("/dashboard")
    assert resp.status_code == 302
