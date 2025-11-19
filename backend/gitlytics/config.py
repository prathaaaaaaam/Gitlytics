import os

class Config:
    SECRET_KEY = os.getenv("SECRET_KEY", "dev-secret-key-change-me")
    SQLALCHEMY_DATABASE_URI = os.getenv(
        "DATABASE_URL",
        "postgresql+psycopg2://gitlytics:gitlytics@db:5432/gitlytics"
    )
    SQLALCHEMY_TRACK_MODIFICATIONS = False

    # GitHub OAuth placeholders
    GITHUB_CLIENT_ID = os.getenv("GITHUB_CLIENT_ID", "YOUR_GITHUB_CLIENT_ID")
    GITHUB_CLIENT_SECRET = os.getenv("GITHUB_CLIENT_SECRET", "YOUR_GITHUB_CLIENT_SECRET")
    GITHUB_OAUTH_CALLBACK_URL = os.getenv(
        "GITHUB_OAUTH_CALLBACK_URL",
        "http://localhost:5000/api/auth/github/callback"
    )

    # Celery / Redis
    CELERY_BROKER_URL = os.getenv("CELERY_BROKER_URL", "redis://redis:6379/0")
    CELERY_RESULT_BACKEND = os.getenv("CELERY_RESULT_BACKEND", "redis://redis:6379/0")
