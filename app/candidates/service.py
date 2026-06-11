"""Candidate business logic, kept separate from HTTP concerns.

Centralising queries here removes the duplicated insert/search blocks from the
original ``py.py`` and gives both the web routes and the JSON API a single,
tested code path. Every query is parameterised by SQLAlchemy — no SQL injection.
"""

from __future__ import annotations

from sqlalchemy import or_

from ..extensions import db
from ..models import Candidate, Gender


def create_candidate(data: dict) -> Candidate:
    """Persist a new candidate from validated form/JSON data."""
    candidate = Candidate(
        name=data["name"].strip(),
        gender=Gender(data["gender"]),
        address=data["address"].strip(),
        caste=data["caste"].strip(),
        appearance=data["appearance"].strip(),
        age=int(data["age"]),
        profession=data["profession"].strip(),
        phone=str(data["phone"]).strip(),
    )
    db.session.add(candidate)
    db.session.commit()
    return candidate


def search_candidates(
    *,
    query: str | None = None,
    gender: str | None = None,
    profession: str | None = None,
    appearance: str | None = None,
) -> list[Candidate]:
    """Flexible search covering the original two use cases and more.

    The legacy app searched grooms by profession and brides by appearance;
    both are expressible here, plus a free-text ``query`` across key fields.
    """
    stmt = Candidate.query

    if gender in {g.value for g in Gender}:
        stmt = stmt.filter(Candidate.gender == Gender(gender))
    if profession:
        stmt = stmt.filter(Candidate.profession.ilike(f"%{profession}%"))
    if appearance:
        stmt = stmt.filter(Candidate.appearance.ilike(f"%{appearance}%"))
    if query:
        like = f"%{query}%"
        stmt = stmt.filter(
            or_(
                Candidate.name.ilike(like),
                Candidate.profession.ilike(like),
                Candidate.caste.ilike(like),
                Candidate.appearance.ilike(like),
                Candidate.address.ilike(like),
            )
        )

    return stmt.order_by(Candidate.created_at.desc()).all()


def get_stats() -> dict[str, int]:
    """Dashboard summary counters."""
    total = Candidate.query.count()
    grooms = Candidate.query.filter_by(gender=Gender.MALE).count()
    brides = Candidate.query.filter_by(gender=Gender.FEMALE).count()
    return {"total": total, "grooms": grooms, "brides": brides}


def get_candidate(candidate_id: int) -> Candidate | None:
    return db.session.get(Candidate, candidate_id)


def delete_candidate(candidate_id: int) -> bool:
    candidate = db.session.get(Candidate, candidate_id)
    if candidate is None:
        return False
    db.session.delete(candidate)
    db.session.commit()
    return True
