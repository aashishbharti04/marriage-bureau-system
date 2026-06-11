"""WTForms definitions — server-side validation + CSRF protection.

All user input flows through these forms, so validation lives in exactly one
place and the templates stay free of ad-hoc checks.
"""

from __future__ import annotations

from flask_wtf import FlaskForm
from wtforms import IntegerField, PasswordField, SelectField, StringField
from wtforms.validators import (
    DataRequired,
    EqualTo,
    Length,
    NumberRange,
    Regexp,
)

PHONE_RE = r"^\+?[0-9\s\-]{7,20}$"


class RegisterForm(FlaskForm):
    username = StringField(
        "Username",
        validators=[DataRequired(), Length(min=3, max=64)],
    )
    password = PasswordField(
        "Password",
        validators=[DataRequired(), Length(min=6, max=128)],
    )
    confirm = PasswordField(
        "Confirm password",
        validators=[DataRequired(), EqualTo("password", message="Passwords must match.")],
    )


class LoginForm(FlaskForm):
    username = StringField("Username", validators=[DataRequired(), Length(max=64)])
    password = PasswordField("Password", validators=[DataRequired()])


class CandidateForm(FlaskForm):
    name = StringField("Full name", validators=[DataRequired(), Length(max=120)])
    gender = SelectField(
        "Looking for",
        choices=[("male", "Groom (Male)"), ("female", "Bride (Female)")],
        validators=[DataRequired()],
    )
    address = StringField("Address", validators=[DataRequired(), Length(max=255)])
    caste = StringField("Caste", validators=[DataRequired(), Length(max=100)])
    appearance = StringField("Appearance", validators=[DataRequired(), Length(max=100)])
    age = IntegerField("Age", validators=[DataRequired(), NumberRange(min=18, max=120)])
    profession = StringField("Profession", validators=[DataRequired(), Length(max=120)])
    phone = StringField(
        "Phone number",
        validators=[
            DataRequired(),
            Regexp(PHONE_RE, message="Enter a valid phone number."),
        ],
    )
