from flask import Blueprint, jsonify, redirect, request
from sqlalchemy.exc import SQLAlchemyError

from .. import db
from ..models import User
from ..oauth import get_github_oauth_url, exchange_code_for_token, fetch_github_user
from ..tasks import sync_user_repos_and_collaboration

auth_bp = Blueprint("auth", __name__)

@auth_bp.get("/github/login")
def github_login():
    return jsonify({"authUrl": get_github_oauth_url()})

@auth_bp.get("/github/callback")
def github_callback():
    code = request.args.get("code")
    if not code:
        return jsonify({"error": "Missing code"}), 400

    try:
        access_token = exchange_code_for_token(code)
        gh_user = fetch_github_user(access_token)
    except Exception as ex:
        return jsonify({"error": str(ex)}), 400

    github_id = str(gh_user["id"])
    user = User.query.filter_by(github_id=github_id).first()
    if not user:
        user = User(
            github_id=github_id,
            username=gh_user["login"],
            access_token=access_token,
            avatar_url=gh_user.get("avatar_url"),
        )
        db.session.add(user)
    else:
        user.access_token = access_token
    try:
        db.session.commit()
    except SQLAlchemyError:
        db.session.rollback()
        return jsonify({"error": "DB error"}), 500

    # trigger async sync
    sync_user_repos_and_collaboration.delay(user.id)

    # For simplicity, return JSON with user id and username.
    # In production, you might issue your own JWT or session.
    return jsonify({
        "userId": user.id,
        "username": user.username,
        "avatarUrl": user.avatar_url
    })
