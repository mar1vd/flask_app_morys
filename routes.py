from flask import render_template, redirect, url_for, flash, request, session, Blueprint
from flask_login import (
    login_user, logout_user, current_user, login_required
)
from extensions import db
from models import User
from forms import RegistrationForm, LoginForm

routes = Blueprint("routes", __name__)


@routes.route("/")
def home():
    return render_template("home.html")

@routes.route("/register", methods=["GET", "POST"])
def register():
    if current_user.is_authenticated:
        return redirect(url_for("routes.account"))

    form = RegistrationForm()

    if form.validate_on_submit():
        user = User(
            username=form.username.data,
            email=form.email.data
        )
        user.set_password(form.password.data)
        db.session.add(user)
        db.session.commit()

        flash("Акаунт створено! Тепер увійдіть.", "success")
        return redirect(url_for("routes.login"))

    return render_template("register.html", form=form)

@routes.route("/login", methods=["GET", "POST"])
def login():
    if current_user.is_authenticated:
        return redirect(url_for("routes.account"))

    form = LoginForm()

    if form.validate_on_submit():
        user = User.query.filter_by(email=form.email.data).first()

        if user and user.check_password(form.password.data):
            login_user(user, remember=form.remember.data)

            session["username"] = user.username

            flash("Вхід виконано!", "success")

            next_page = request.args.get("next")
            return redirect(next_page) if next_page else redirect(url_for("routes.account"))
        else:
            flash("Невірний email або пароль.", "danger")

    return render_template("login.html", form=form)


@routes.route("/account")
@login_required
def account():
    return render_template("account.html")


@routes.route("/users")
@login_required
def users_list():
    users = User.query.all()
    return render_template("users.html", users=users, count=len(users))


@routes.route("/logout")
@login_required
def logout():
    logout_user()
    session.clear()
    flash("Ви вийшли з акаунту.", "info")
    return redirect(url_for("routes.login"))
