from flask import Flask
from config import Config
from app.extensions import db
from app.routes.main_routes import main_bp
from app.routes.user_routes import user_bp
from app.routes.user_infos_routes import user_infos_bp
from app.routes.application_routes import application_bp

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    db.init_app(app)

    app.register_blueprint(main_bp)
    app.register_blueprint(user_bp)
    app.register_blueprint(user_infos_bp)
    app.register_blueprint(application_bp)

    with app.app_context():
        db.create_all()

    return app
