"""Tests for the candidate service and web routes."""

from app.candidates import service
from app.models import Gender

SAMPLE = {
    "name": "Test Candidate",
    "gender": "male",
    "address": "Testville",
    "caste": "TestCaste",
    "appearance": "Tall",
    "age": 30,
    "profession": "Engineer",
    "phone": "+91 90000 00000",
}


def test_create_candidate(app):
    with app.app_context():
        c = service.create_candidate(SAMPLE)
        assert c.id is not None
        assert c.gender is Gender.MALE


def test_search_by_profession(app):
    with app.app_context():
        service.create_candidate(SAMPLE)
        service.create_candidate({**SAMPLE, "name": "Doc", "profession": "Doctor"})
        results = service.search_candidates(profession="Engineer")
        assert len(results) == 1
        assert results[0].profession == "Engineer"


def test_search_by_appearance_and_gender(app):
    with app.app_context():
        service.create_candidate({**SAMPLE, "gender": "female", "appearance": "Fair"})
        service.create_candidate({**SAMPLE, "gender": "male", "appearance": "Tall"})
        results = service.search_candidates(gender="female", appearance="Fair")
        assert len(results) == 1
        assert results[0].gender is Gender.FEMALE


def test_free_text_search(app):
    with app.app_context():
        service.create_candidate({**SAMPLE, "name": "Unique Name"})
        assert len(service.search_candidates(query="Unique")) == 1
        assert len(service.search_candidates(query="nomatch")) == 0


def test_stats(app):
    with app.app_context():
        service.create_candidate({**SAMPLE, "gender": "male"})
        service.create_candidate({**SAMPLE, "gender": "female"})
        assert service.get_stats() == {"total": 2, "grooms": 1, "brides": 1}


def test_add_candidate_route(auth_client):
    resp = auth_client.post("/candidates/add", data=SAMPLE, follow_redirects=True)
    assert resp.status_code == 200
    assert b"added successfully" in resp.data


def test_add_candidate_validation(auth_client):
    bad = {**SAMPLE, "age": 5}  # below minimum
    resp = auth_client.post("/candidates/add", data=bad)
    assert resp.status_code == 200
    assert b"candidates" in resp.data.lower()
