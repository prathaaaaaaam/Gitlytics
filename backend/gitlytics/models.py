from datetime import datetime

from . import db

class User(db.Model):
    __tablename__ = "users"

    id = db.Column(db.Integer, primary_key=True)
    github_id = db.Column(db.String(64), unique=True, nullable=False)
    username = db.Column(db.String(100), nullable=False)
    access_token = db.Column(db.String(255), nullable=False)
    avatar_url = db.Column(db.String(255))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

class Repository(db.Model):
    __tablename__ = "repositories"

    id = db.Column(db.Integer, primary_key=True)
    github_repo_id = db.Column(db.String(64), nullable=False)
    name = db.Column(db.String(200), nullable=False)
    full_name = db.Column(db.String(255), nullable=False)
    owner = db.Column(db.String(100), nullable=False)
    private = db.Column(db.Boolean, default=False)

    user_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False)
    user = db.relationship("User", backref=db.backref("repositories", lazy=True))

class CollaborationEvent(db.Model):
    __tablename__ = "collaboration_events"

    id = db.Column(db.Integer, primary_key=True)
    repo_id = db.Column(db.Integer, db.ForeignKey("repositories.id"), nullable=False)
    actor = db.Column(db.String(100), nullable=False)
    event_type = db.Column(db.String(50), nullable=False)  # commit, pr, issue, review
    count = db.Column(db.Integer, default=0)
    last_updated = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    repository = db.relationship("Repository", backref=db.backref("collaboration_events", lazy=True))
