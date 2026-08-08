from tests.conftest import client


def register_and_login():
    username = "review_user"
    email = "review@example.com"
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


def test_create_review():
    headers = register_and_login()

    response = client.post(
        "/api/v1/reviews",
        headers=headers,
        json={
            "movie_id": "11111111-1111-1111-1111-111111111111",
            "rating": 5,
            "comment": "Amazing movie!",
        },
    )

    assert response.status_code == 201


def test_duplicate_review():
    headers = register_and_login()

    client.post(
        "/api/v1/reviews",
        headers=headers,
        json={
            "movie_id": "22222222-2222-2222-2222-222222222222",
            "rating": 5,
            "comment": "Great",
        },
    )

    response = client.post(
        "/api/v1/reviews",
        headers=headers,
        json={
            "movie_id": "22222222-2222-2222-2222-222222222222",
            "rating": 4,
            "comment": "Updated",
        },
    )

    assert response.status_code == 400


def test_get_movie_reviews():
    response = client.get(
        "/api/v1/reviews/movie/11111111-1111-1111-1111-111111111111"
    )

    assert response.status_code == 200


def test_review_not_found():
    response = client.get(
        "/api/v1/reviews/33333333-3333-3333-3333-333333333333"
    )

    assert response.status_code == 404