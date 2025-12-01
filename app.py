from flask import Flask
from flask_migrate import Migrate
from extensions import db, bcrypt, login_manager
from routes import routes


def create_app():
    app = Flask(__name__)
    app.config["SECRET_KEY"] = "SECRET"
    app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///lab9.db"

    # Ініціалізація розширень
    db.init_app(app)
    bcrypt.init_app(app)

    login_manager.init_app(app)
    login_manager.login_view = "routes.login"
    login_manager.login_message_category = "info"

    migrate = Migrate(app, db)

    from models import User

    @app.route("/")
    def index():
        from flask_login import current_user
        from flask import redirect, url_for

        if current_user.is_authenticated:
            return redirect(url_for("routes.account"))

        return redirect(url_for("routes.register"))

    app.register_blueprint(routes)

    return app


app = create_app()

if __name__ == "__main__":
    app.run(debug=True)
