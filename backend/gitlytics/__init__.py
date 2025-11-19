from flask import Flask
from flask_cors import CORS
from flask_sqlalchemy import SQLAlchemy

from .config import Config

db = SQLAlchemy()

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)
    CORS(app, origins="*")

    db.init_app(app)

    from .models import User, Repository, CollaborationEvent  # noqa: F401

    from .routes.auth import auth_bp
    from .routes.repos import repos_bp
    from .routes.analytics import analytics_bp

    app.register_blueprint(auth_bp, url_prefix="/api/auth")
    app.register_blueprint(repos_bp, url_prefix="/api/repos")
    app.register_blueprint(analytics_bp, url_prefix="/api/analytics")

    return app
