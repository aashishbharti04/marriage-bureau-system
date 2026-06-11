"""Database models.

The original project stored two near-identical tables (``legends_details``
for grooms and ``girls_details`` for brides) plus a ``user_id`` table. Those
duplicated tables are unified here into a single :class:`Candidate` model with
a ``gender`` discriminator, eliminating the copy-pasted schema while keeping
"search grooms" / "search brides" working as simple filters.
"""

from __future__ import annotations

import enum
from datetime import datetime, timezone

from werkzeug.security import check_password_hash, generate_password_hash

from .extensions import db


def _utcnow() -> datetime:
    return datetime.now(timezone.utc)


class Gender(str, enum.Enum):
    """Candidate gender — drives the groom/bride distinction."""

    MALE = "male"
    FEMALE = "female"

    @property
    def label(self) -> str:
        return "Groom" if self is Gender.MALE else "Bride"


class User(db.Model):
    """An authenticated bureau operator."""

    __tablename__ = "users"

    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(64), unique=True, nullable=False, index=True)
    password_hash = db.Column(db.String(255), nullable=False)
    created_at = db.Column(db.DateTime, default=_utcnow, nullable=False)

    # ── Password handling (never store plaintext) ───────────────────────
    def set_password(self, password: str) -> None:
        self.password_hash = generate_password_hash(password)

    def check_password(self, password: str) -> bool:
        return check_password_hash(self.password_hash, password)

    def __repr__(self) -> str:  # pragma: no cover - debug helper
        return f"<User {self.username!r}>"


class Candidate(db.Model):
    """A matrimonial candidate (groom or bride)."""

    __tablename__ = "candidates"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(120), nullable=False, index=True)
    gender = db.Column(db.Enum(Gender), nullable=False, index=True)
    address = db.Column(db.String(255), nullable=False)
    caste = db.Column(db.String(100), nullable=False, index=True)
    appearance = db.Column(db.String(100), nullable=False, index=True)
    age = db.Column(db.Integer, nullable=False)
    profession = db.Column(db.String(120), nullable=False, index=True)
    phone = db.Column(db.String(20), nullable=False)
    created_at = db.Column(db.DateTime, default=_utcnow, nullable=False)

    def to_dict(self) -> dict:
        """Serialise for the JSON API."""
        return {
            "id": self.id,
            "name": self.name,
            "gender": self.gender.value,
            "role": self.gender.label,
            "address": self.address,
            "caste": self.caste,
            "appearance": self.appearance,
            "age": self.age,
            "profession": self.profession,
            "phone": self.phone,
            "created_at": self.created_at.isoformat(),
        }

    def __repr__(self) -> str:  # pragma: no cover - debug helper
        return f"<Candidate {self.name!r} ({self.gender.value})>"
