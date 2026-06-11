"""Candidate web routes: list, add, search, view, delete."""

from __future__ import annotations

from flask import (
    Blueprint,
    abort,
    flash,
    redirect,
    render_template,
    request,
    url_for,
)

from ..auth.utils import login_required
from ..forms import CandidateForm
from ..models import Gender
from . import service

candidates_bp = Blueprint("candidates", __name__, url_prefix="/candidates")


@candidates_bp.route("/")
@login_required
def index():
    """List + search candidates (preserves 'search grooms/brides')."""
    results = service.search_candidates(
        query=request.args.get("q") or None,
        gender=request.args.get("gender") or None,
        profession=request.args.get("profession") or None,
        appearance=request.args.get("appearance") or None,
    )
    return render_template(
        "candidates/index.html",
        candidates=results,
        genders=list(Gender),
        filters=request.args,
    )


@candidates_bp.route("/add", methods=["GET", "POST"])
@login_required
def add():
    """Register a new groom or bride (replaces choices 5 & 6 of py.py)."""
    form = CandidateForm()
    if form.validate_on_submit():
        candidate = service.create_candidate(form.data)
        flash(f"{candidate.gender.label} '{candidate.name}' added successfully.", "success")
        return redirect(url_for("candidates.index"))
    return render_template("candidates/add.html", form=form)


@candidates_bp.route("/<int:candidate_id>")
@login_required
def detail(candidate_id: int):
    candidate = service.get_candidate(candidate_id)
    if candidate is None:
        abort(404)
    return render_template("candidates/detail.html", candidate=candidate)


@candidates_bp.route("/<int:candidate_id>/delete", methods=["POST"])
@login_required
def delete(candidate_id: int):
    if service.delete_candidate(candidate_id):
        flash("Candidate removed.", "success")
    else:
        flash("Candidate not found.", "error")
    return redirect(url_for("candidates.index"))
