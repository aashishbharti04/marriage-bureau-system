"""Minimal JSON API mirroring the candidate features.

Documented in ``docs/API.md``. Requires an authenticated session (the same
login the dashboard uses). Returns structured JSON for programmatic access.
"""

from __future__ import annotations

from flask import Blueprint, jsonify, request

from ..auth.utils import login_required
from ..candidates import service
from ..forms import CandidateForm

api_bp = Blueprint("api", __name__, url_prefix="/api/v1")


@api_bp.route("/health")
def health():
    return jsonify(status="ok")


@api_bp.route("/stats")
@login_required
def stats():
    return jsonify(service.get_stats())


@api_bp.route("/candidates", methods=["GET"])
@login_required
def list_candidates():
    results = service.search_candidates(
        query=request.args.get("q") or None,
        gender=request.args.get("gender") or None,
        profession=request.args.get("profession") or None,
        appearance=request.args.get("appearance") or None,
    )
    return jsonify(
        count=len(results),
        candidates=[c.to_dict() for c in results],
    )


@api_bp.route("/candidates", methods=["POST"])
@login_required
def create_candidate():
    payload = request.get_json(silent=True) or {}
    # Reuse the same validation rules as the web form.
    form = CandidateForm(data=payload, meta={"csrf": False})
    if not form.validate():
        return jsonify(errors=form.errors), 422
    candidate = service.create_candidate(form.data)
    return jsonify(candidate.to_dict()), 201


@api_bp.route("/candidates/<int:candidate_id>", methods=["GET"])
@login_required
def get_candidate(candidate_id: int):
    candidate = service.get_candidate(candidate_id)
    if candidate is None:
        return jsonify(error="Candidate not found"), 404
    return jsonify(candidate.to_dict())


@api_bp.route("/candidates/<int:candidate_id>", methods=["DELETE"])
@login_required
def delete_candidate(candidate_id: int):
    if service.delete_candidate(candidate_id):
        return jsonify(deleted=candidate_id)
    return jsonify(error="Candidate not found"), 404
