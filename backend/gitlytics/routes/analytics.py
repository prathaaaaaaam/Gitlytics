from flask import Blueprint, jsonify, request

from ..models import User, CollaborationEvent, Repository

analytics_bp = Blueprint("analytics", __name__)

def get_user_from_header():
    user_id = request.headers.get("X-User-Id")
    if not user_id:
        return None
    from ..models import User
    return User.query.get(int(user_id))

@analytics_bp.get("/collaboration-summary")
def collaboration_summary():
    user = get_user_from_header()
    if not user:
        return jsonify({"error": "Missing X-User-Id"}), 401

    data = []
    for repo in user.repositories:
        for ev in repo.collaboration_events:
            data.append({
                "repo": repo.name,
                "actor": ev.actor,
                "eventType": ev.event_type,
                "count": ev.count,
            })
    return jsonify(data)
