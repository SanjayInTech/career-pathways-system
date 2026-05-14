from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager
import os

db = SQLAlchemy()
login_manager = LoginManager()

def create_app():
    app = Flask(__name__)
    app.config['SECRET_KEY'] = 'high_security_key_pathways_99'
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///career_pathways.db'
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

    db.init_app(app)
    login_manager.init_app(app)
    login_manager.login_view = 'gate.entry' # Renamed auth.login

    from routes.gate import gate as gate_blueprint
    app.register_blueprint(gate_blueprint)

    from routes.manager import manager as manager_blueprint
    app.register_blueprint(manager_blueprint)

    from routes.partner import partner as partner_blueprint
    app.register_blueprint(partner_blueprint)

    from routes.user_profile import user_profile as user_profile_blueprint
    app.register_blueprint(user_profile_blueprint)

    return app
