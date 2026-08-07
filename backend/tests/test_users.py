from uuid import uuid4

from tests.conftest import client


def create_user_and_login():
    email = f"{uuid4()}@example.com"
    username = f"user_{uuid4().hex[:8]}"

    client.post(
        "/api/v1/auth/register",
        json={
            "username": username,
            "email": email,
            "password": "Password123",
        },
    )

    response = client.post(
        "/api/v1/auth/login",
        json={
            "email": email,
            "password": "Password123",
        },
    )

    token = response.json()["access_token"]

    return token, username, email


def test_get_current_user():
    token, username, email = create_user_and_login()

    response = client.get(
        "/api/v1/users/me",
        headers={
            "Authorization": f"Bearer {token}",
        },
    )

    assert response.status_code == 200

    data = response.json()

    assert data["username"] == username
    assert data["email"] == email


def test_get_current_user_without_token():
    response = client.get("/api/v1/users/me")

    assert response.status_code == 401


def test_get_current_user_invalid_token():
    response = client.get(
        "/api/v1/users/me",
        headers={
            "Authorization": "Bearer invalid_token",
        },
    )

    assert response.status_code == 401