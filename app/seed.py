"""Demo data seeding for local development and screenshots."""

from __future__ import annotations

from .extensions import db
from .models import Candidate, Gender, User

_DEMO_CANDIDATES = [
    (
        "Arjun Mehta",
        Gender.MALE,
        "Pune, Maharashtra",
        "Maratha",
        "Tall, Fair",
        29,
        "Software Engineer",
        "+91 98200 11223",
    ),
    (
        "Rohan Verma",
        Gender.MALE,
        "Jaipur, Rajasthan",
        "Brahmin",
        "Athletic",
        31,
        "Doctor",
        "+91 99100 44556",
    ),
    (
        "Karan Singh",
        Gender.MALE,
        "Chandigarh",
        "Jat",
        "Tall, Wheatish",
        28,
        "Architect",
        "+91 98765 77889",
    ),
    (
        "Aditya Rao",
        Gender.MALE,
        "Bengaluru, Karnataka",
        "Reddy",
        "Slim",
        33,
        "Entrepreneur",
        "+91 90080 33445",
    ),
    (
        "Priya Nair",
        Gender.FEMALE,
        "Kochi, Kerala",
        "Nair",
        "Fair, Slim",
        26,
        "Teacher",
        "+91 94470 22113",
    ),
    (
        "Sneha Kulkarni",
        Gender.FEMALE,
        "Mumbai, Maharashtra",
        "Deshastha",
        "Tall, Fair",
        27,
        "Chartered Accountant",
        "+91 98330 66778",
    ),
    (
        "Ananya Gupta",
        Gender.FEMALE,
        "Lucknow, Uttar Pradesh",
        "Agarwal",
        "Beautiful",
        25,
        "Designer",
        "+91 97180 99001",
    ),
    (
        "Meera Iyer",
        Gender.FEMALE,
        "Chennai, Tamil Nadu",
        "Iyer",
        "Graceful",
        28,
        "Software Engineer",
        "+91 90030 55667",
    ),
]


def seed_demo_data() -> int:
    """Create a demo user and sample candidates if the DB is empty."""
    if not User.query.filter_by(username="demo").first():
        demo = User(username="demo")
        demo.set_password("demo123")
        db.session.add(demo)

    created = 0
    if Candidate.query.count() == 0:
        for name, gender, address, caste, appearance, age, profession, phone in _DEMO_CANDIDATES:
            db.session.add(
                Candidate(
                    name=name,
                    gender=gender,
                    address=address,
                    caste=caste,
                    appearance=appearance,
                    age=age,
                    profession=profession,
                    phone=phone,
                )
            )
            created += 1

    db.session.commit()
    return created
