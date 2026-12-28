import pytest
from app import app


@pytest.fixture
def client():
    app.config["TESTING"] = True
    with app.test_client() as client:
        yield client


def test_register_login_logout(client):
    # Test registration
    res = client.post("/register", data={
        "name": "Test User",
        "email": "test@example.com",
        "password": "password"
    }, follow_redirects=True)
    assert res.status_code == 200

    # Test login
    res = client.post("/login", data={
        "email": "test@example.com",
        "password": "password"
    }, follow_redirects=True)
    assert res.status_code == 200
    assert b"Profile page" in res.data

    # Test logout
    res = client.get("/logout", follow_redirects=True)
    assert res.status_code == 200
    assert b"Spendly" in res.data
