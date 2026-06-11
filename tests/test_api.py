"""Tests for the JSON API."""

SAMPLE = {
    "name": "API Candidate",
    "gender": "female",
    "address": "Apitown",
    "caste": "ApiCaste",
    "appearance": "Graceful",
    "age": 27,
    "profession": "Designer",
    "phone": "+91 91111 11111",
}


def test_health_is_public(client):
    resp = client.get("/api/v1/health")
    assert resp.status_code == 200
    assert resp.get_json()["status"] == "ok"


def test_api_requires_auth(client):
    resp = client.get("/api/v1/candidates")
    assert resp.status_code == 302  # redirected to login


def test_create_and_list_via_api(auth_client):
    created = auth_client.post("/api/v1/candidates", json=SAMPLE)
    assert created.status_code == 201
    body = created.get_json()
    assert body["name"] == "API Candidate"
    assert body["role"] == "Bride"

    listing = auth_client.get("/api/v1/candidates")
    assert listing.status_code == 200
    assert listing.get_json()["count"] == 1


def test_api_validation_error(auth_client):
    resp = auth_client.post("/api/v1/candidates", json={**SAMPLE, "phone": "abc"})
    assert resp.status_code == 422
    assert "phone" in resp.get_json()["errors"]


def test_api_delete(auth_client):
    created = auth_client.post("/api/v1/candidates", json=SAMPLE).get_json()
    resp = auth_client.delete(f"/api/v1/candidates/{created['id']}")
    assert resp.status_code == 200
    assert auth_client.get(f"/api/v1/candidates/{created['id']}").status_code == 404
