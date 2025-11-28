from flask import Flask
from flask_migrate import Migrate
from .extensions import db

def create_app():
    app = Flask(__name__)
    app.config.from_object("config.Config")

    db.init_app(app)

    from .products.models import Product, Category

    Migrate(app, db)

    from .products import products_bp
    app.register_blueprint(products_bp)

    return app
