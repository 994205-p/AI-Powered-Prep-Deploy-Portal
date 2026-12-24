from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager
from config import Config

db = SQLAlchemy()
login_manager = LoginManager()
login_manager.login_view = "auth.login"

def create_app(config_class=Config):
    app = Flask(__name__)
    app.config.from_object(config_class)

    db.init_app(app)
    login_manager.init_app(app)

    # Register Blueprints
    from app.auth.routes import auth_bp
    from app.admin.routes import admin_bp
    from app.associate.routes import associate_bp
    from app.learning.routes import learning_bp
    from app.interview.routes import interview_bp

    app.register_blueprint(auth_bp, url_prefix="/auth")
    app.register_blueprint(admin_bp, url_prefix="/admin")
    app.register_blueprint(associate_bp, url_prefix="/associate")
    app.register_blueprint(learning_bp, url_prefix="/learning")
    app.register_blueprint(interview_bp, url_prefix="/interview")

    with app.app_context():
        from app import models  # Ensure models are loaded
        db.create_all()

    return app
