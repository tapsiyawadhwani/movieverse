from tests.conftest import client


def register_user():
    client.post(
        "/api/v1/auth/register",
        json={
            "username": "refresh_user",
            "email": "refresh@example.com",
            "password": "Password123",
        },
    )


def login():
    response = client.post(
        "/api/v1/auth/login",
        json={
            "email": "refresh@example.com",
            "password": "Password123",
        },
    )

    return response.json()


def test_refresh_token():
    register_user()

    tokens = login()

    response = client.post(
        "/api/v1/auth/refresh",
        json={
            "refresh_token": tokens["refresh_token"],
        },
    )

    assert response.status_code == 200

    body = response.json()

    assert "access_token" in body
    assert "refresh_token" in body
    assert body["token_type"] == "bearer"


def test_refresh_token_rotation():
    register_user()

    tokens = login()

    old_refresh = tokens["refresh_token"]

    response = client.post(
        "/api/v1/auth/refresh",
        json={
            "refresh_token": old_refresh,
        },
    )

    assert response.status_code == 200

    response = client.post(
        "/api/v1/auth/refresh",
        json={
            "refresh_token": old_refresh,
        },
    )

    assert response.status_code == 401


def test_logout():
    register_user()

    tokens = login()

    response = client.post(
        "/api/v1/auth/logout",
        json={
            "refresh_token": tokens["refresh_token"],
        },
    )

    assert response.status_code == 204

    response = client.post(
        "/api/v1/auth/refresh",
        json={
            "refresh_token": tokens["refresh_token"],
        },
    )

    assert response.status_code == 401


def test_invalid_refresh_token():
    response = client.post(
        "/api/v1/auth/refresh",
        json={
            "refresh_token": "invalid_token",
        },
    )

    assert response.status_code == 401