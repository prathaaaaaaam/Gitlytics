from flask import Blueprint, jsonify, request

from ..models import User, Repository
from ..tasks import sync_user_repos_and_collaboration

repos_bp = Blueprint("repos", __name__)

def get_user_from_header():
    user_id = request.headers.get("X-User-Id")
    if not user_id:
        return None
    return User.query.get(int(user_id))

@repos_bp.get("/")
def list_repos():
    user = get_user_from_header()
    if not user:
        return jsonify({"error": "Missing X-User-Id"}), 401
    repos = Repository.query.filter_by(user_id=user.id).all()
    return jsonify([
        {
            "id": r.id,
            "name": r.name,
            "fullName": r.full_name,
            "owner": r.owner,
            "private": r.private,
        }
        for r in repos
    ])

@repos_bp.post("/sync")
def trigger_sync():
    user = get_user_from_header()
    if not user:
        return jsonify({"error": "Missing X-User-Id"}), 401
    sync_user_repos_and_collaboration.delay(user.id)
    return jsonify({"status": "scheduled"})
