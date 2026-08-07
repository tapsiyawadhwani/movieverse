from uuid import uuid4

from tests.conftest import client


def create_user_and_get_headers():
    username = f"user_{uuid4().hex[:8]}"
    email = f"{uuid4().hex[:8]}@example.com"
    password = "Password123"

    client.post(
        "/api/v1/auth/register",
        json={
            "username": username,
            "email": email,
            "password": password,
        },
    )

    response = client.post(
        "/api/v1/auth/login",
        json={
            "email": email,
            "password": password,
        },
    )

    token = response.json()["access_token"]

    return {
        "Authorization": f"Bearer {token}",
    }


def test_add_to_watchlist():
    headers = create_user_and_get_headers()

    response = client.post(
        "/api/v1/watchlist",
        json={
            "movie_id": str(uuid4()),
        },
        headers=headers,
    )

    assert response.status_code == 201


def test_get_watchlist():
    headers = create_user_and_get_headers()

    movie_id = str(uuid4())

    client.post(
        "/api/v1/watchlist",
        json={
            "movie_id": movie_id,
        },
        headers=headers,
    )

    response = client.get(
        "/api/v1/watchlist",
        headers=headers,
    )

    assert response.status_code == 200
    assert isinstance(response.json(), list)


def test_add_duplicate_movie_to_watchlist():
    headers = create_user_and_get_headers()

    movie_id = str(uuid4())

    client.post(
        "/api/v1/watchlist",
        json={
            "movie_id": movie_id,
        },
        headers=headers,
    )

    response = client.post(
        "/api/v1/watchlist",
        json={
            "movie_id": movie_id,
        },
        headers=headers,
    )

    assert response.status_code == 400


def test_remove_movie_from_watchlist():
    headers = create_user_and_get_headers()

    movie_id = str(uuid4())

    client.post(
        "/api/v1/watchlist",
        json={
            "movie_id": movie_id,
        },
        headers=headers,
    )

    response = client.delete(
        f"/api/v1/watchlist/{movie_id}",
        headers=headers,
    )

    assert response.status_code == 204


def test_remove_movie_not_in_watchlist():
    headers = create_user_and_get_headers()

    response = client.delete(
        f"/api/v1/watchlist/{uuid4()}",
        headers=headers,
    )

    assert response.status_code == 404