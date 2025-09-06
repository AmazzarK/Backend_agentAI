from flask import Flask
from .extensions import db, ma, jwt
from .routes import register_blueprints
from flask_migrate import Migrate


def create_app():
    app = Flask(__name__)
    migrate = Migrate(app, db)
    app.config.from_object('app.config.Config')
    db.init_app(app)
    ma.init_app(app)
    jwt.init_app(app)
    register_blueprints(app)
    return app
