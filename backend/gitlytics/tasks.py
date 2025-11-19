from celery import Celery
from flask import Flask

from .config import Config
from . import db
from .models import User, Repository, CollaborationEvent
from .oauth import fetch_github_repos, fetch_repo_events

celery = Celery(__name__)

def init_celery(app: Flask):
    celery.conf.update(
        broker_url=app.config["CELERY_BROKER_URL"],
        result_backend=app.config["CELERY_RESULT_BACKEND"],
    )
    TaskBase = celery.Task

    class ContextTask(TaskBase):
        abstract = True
        def __call__(self, *args, **kwargs):
            with app.app_context():
                return TaskBase.__call__(self, *args, **kwargs)

    celery.Task = ContextTask

@celery.task
def sync_user_repos_and_collaboration(user_id: int):
    user = User.query.get(user_id)
    if not user:
        return

    repos_data = fetch_github_repos(user.access_token)
    for repo in repos_data:
        repo_obj = Repository.query.filter_by(
            github_repo_id=str(repo["id"]), user_id=user.id
        ).first()
        if not repo_obj:
            repo_obj = Repository(
                github_repo_id=str(repo["id"]),
                name=repo["name"],
                full_name=repo["full_name"],
                owner=repo["owner"]["login"],
                private=repo["private"],
                user=user,
            )
            db.session.add(repo_obj)

        events = fetch_repo_events(user.access_token, repo["full_name"])
        collab_counts = {}
        for ev in events:
            actor = ev.get("actor", {}).get("login")
            event_type = ev.get("type")
            if not actor or not event_type:
                continue
            key = (actor, event_type)
            collab_counts[key] = collab_counts.get(key, 0) + 1

        for (actor, event_type), count in collab_counts.items():
            ce = CollaborationEvent.query.filter_by(
                repo_id=repo_obj.id, actor=actor, event_type=event_type
            ).first()
            if not ce:
                ce = CollaborationEvent(
                    repo_id=repo_obj.id, actor=actor, event_type=event_type, count=count
                )
                db.session.add(ce)
            else:
                ce.count = count

    db.session.commit()
