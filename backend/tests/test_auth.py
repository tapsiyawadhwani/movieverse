from tests.conftest import client


def test_register():
    response = client.post(
        "/api/v1/auth/register",
        json={
            "username": "pytest_user_1",
            "email": "pytest1@example.com",
            "password": "Password123",
        },
    )

    assert response.status_code == 201


def test_duplicate_email():
    client.post(
        "/api/v1/auth/register",
        json={
            "username": "duplicate_email_user",
            "email": "duplicate@example.com",
            "password": "Password123",
        },
    )

    response = client.post(
        "/api/v1/auth/register",
        json={
            "username": "another_user",
            "email": "duplicate@example.com",
            "password": "Password123",
        },
    )

    assert response.status_code == 400


def test_duplicate_username():
    client.post(
        "/api/v1/auth/register",
        json={
            "username": "duplicate_username",
            "email": "user1@example.com",
            "password": "Password123",
        },
    )

    response = client.post(
        "/api/v1/auth/register",
        json={
            "username": "duplicate_username",
            "email": "user2@example.com",
            "password": "Password123",
        },
    )

    assert response.status_code == 400


def test_login_success():
    client.post(
        "/api/v1/auth/register",
        json={
            "username": "login_user",
            "email": "login@example.com",
            "password": "Password123",
        },
    )

    response = client.post(
        "/api/v1/auth/login",
        json={
            "email": "login@example.com",
            "password": "Password123",
        },
    )

    assert response.status_code == 200
    assert "access_token" in response.json()


def test_login_invalid_password():
    response = client.post(
        "/api/v1/auth/login",
        json={
            "email": "login@example.com",
            "password": "WrongPassword",
        },
    )

    assert response.status_code == 401


def test_login_invalid_email():
    response = client.post(
        "/api/v1/auth/login",
        json={
            "email": "doesnotexist@example.com",
            "password": "Password123",
        },
    )

    assert response.status_code == 401