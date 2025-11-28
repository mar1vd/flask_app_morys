from flask import Flask
from flask_migrate import Migrate
from .extensions import db


def create_app():
    app = Flask(__name__)
    app.config.from_object("config.Config")


    db.init_app(app)
    Migrate(app, db)

    from .routes.posts import posts_bp
    app.register_blueprint(posts_bp)

    from . import models

    return app
