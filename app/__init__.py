from flask import Flask
from .config import Config
from .extensions import cors
from .routes.auth_routes import auth_bp
from .routes.user_routes import user_bp

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    # Initialize extensions
    cors.init_app(app)

    # Register blueprints (modular routes)
    app.register_blueprint(auth_bp, url_prefix="/api/auth")
    app.register_blueprint(user_bp, url_prefix="/api/users")

    return app
