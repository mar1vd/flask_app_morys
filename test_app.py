import pytest
from app import create_app
from extensions import db
from models import User


@pytest.fixture
def app():
    app = create_app()
    app.config["TESTING"] = True
    app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///:memory:"
    app.config["WTF_CSRF_ENABLED"] = False

    with app.app_context():
        db.create_all()
        yield app
        db.session.remove()
        db.drop_all()


@pytest.fixture
def client(app):
    return app.test_client()

def test_register_page_loads(client):
    resp = client.get("/register")
    assert resp.status_code == 200
    assert "Реєстрація".encode() in resp.data

def test_login_page_loads(client):
    resp = client.get("/login")
    assert resp.status_code == 200
    assert "Вхід".encode() in resp.data

def test_user_registration_saves_to_db(app, client):
    resp = client.post(
        "/register",
        data={
            "username": "testuser",
            "email": "test@example.com",
            "password": "password123",
            "confirm_password": "password123"
        },
        follow_redirects=True
    )
    assert resp.status_code == 200

    with app.app_context():
        user = User.query.filter_by(email="test@example.com").first()
        assert user is not None
        assert user.check_password("password123")

def test_login_and_logout(app, client):
    with app.app_context():
        u = User(username="testuser", email="test@example.com")
        u.set_password("password123")
        db.session.add(u)
        db.session.commit()

    resp = client.post(
        "/login",
        data={"email": "test@example.com", "password": "password123"},
        follow_redirects=True
    )

    assert resp.status_code == 200
    assert "Вхід виконано!".encode() in resp.data

    resp = client.get("/logout", follow_redirects=True)

    assert resp.status_code == 200
    assert "Ви вийшли з акаунту.".encode() in resp.data

