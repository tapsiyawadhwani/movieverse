from uuid import uuid4

from tests.conftest import client
from tests.database import TestingSessionLocal

from app.core.security import hash_password
from app.models.user import User, UserRole


def create_admin():
    db = TestingSessionLocal()

    admin = User(
        username=f"admin_{uuid4().hex[:8]}",
        email=f"admin_{uuid4().hex[:8]}@test.com",
        hashed_password=hash_password("Password123"),
        role=UserRole.ADMIN,
    )

    db.add(admin)
    db.commit()

    email = admin.email

    db.close()

    return email


def get_admin_token(email: str):
    response = client.post(
        "/api/v1/auth/login",
        json={
            "email": email,
            "password": "Password123",
        },
    )

    return response.json()["access_token"]


def create_user():
    db = TestingSessionLocal()

    user = User(
        username=f"user_{uuid4().hex[:8]}",
        email=f"user_{uuid4().hex[:8]}@test.com",
        hashed_password=hash_password("Password123"),
        role=UserRole.USER,
    )

    db.add(user)
    db.commit()

    email = user.email

    db.close()

    return email


def get_user_token(email: str):
    response = client.post(
        "/api/v1/auth/login",
        json={
            "email": email,
            "password": "Password123",
        },
    )

    return response.json()["access_token"]


def create_movie():
    admin_email = create_admin()
    token = get_admin_token(admin_email)

    response = client.post(
        "/api/v1/movies",
        headers={
            "Authorization": f"Bearer {token}",
        },
        json={
            "title": "Interstellar",
            "description": "Space movie",
            "release_date": "2014-11-07",
            "duration": 169,
            "language": "English",
            "country": "USA",
            "poster_url": None,
            "trailer_url": None,
            "is_featured": False,
            "genre_ids": [],
            "person_ids": [],
        },
    )

    return response.json()


def test_create_review():
    user_email = create_user()
    token = get_user_token(user_email)

    movie = create_movie()

    response = client.post(
        "/api/v1/reviews",
        headers={
            "Authorization": f"Bearer {token}",
        },
        json={
            "movie_id": movie["id"],
            "rating": 5,
            "comment": "Amazing movie",
        },
    )

    assert response.status_code == 201
    assert response.json()["rating"] == 5


def test_get_review():
    user_email = create_user()
    token = get_user_token(user_email)

    movie = create_movie()

    review = client.post(
        "/api/v1/reviews",
        headers={
            "Authorization": f"Bearer {token}",
        },
        json={
            "movie_id": movie["id"],
            "rating": 4,
            "comment": "Great",
        },
    ).json()

    response = client.get(
        f"/api/v1/reviews/{review['id']}",
    )

    assert response.status_code == 200


def test_get_movie_reviews():
    user_email = create_user()
    token = get_user_token(user_email)

    movie = create_movie()

    client.post(
        "/api/v1/reviews",
        headers={
            "Authorization": f"Bearer {token}",
        },
        json={
            "movie_id": movie["id"],
            "rating": 5,
            "comment": "Excellent",
        },
    )

    response = client.get(
        f"/api/v1/reviews/movie/{movie['id']}",
    )

    assert response.status_code == 200
    assert isinstance(response.json(), list)


def test_update_review():
    user_email = create_user()
    token = get_user_token(user_email)

    movie = create_movie()

    review = client.post(
        "/api/v1/reviews",
        headers={
            "Authorization": f"Bearer {token}",
        },
        json={
            "movie_id": movie["id"],
            "rating": 3,
            "comment": "Good",
        },
    ).json()

    response = client.put(
        f"/api/v1/reviews/{review['id']}",
        headers={
            "Authorization": f"Bearer {token}",
        },
        json={
            "rating": 5,
        },
    )

    assert response.status_code == 200
    assert response.json()["rating"] == 5


def test_delete_review():
    user_email = create_user()
    token = get_user_token(user_email)

    movie = create_movie()

    review = client.post(
        "/api/v1/reviews",
        headers={
            "Authorization": f"Bearer {token}",
        },
        json={
            "movie_id": movie["id"],
            "rating": 4,
            "comment": "Good",
        },
    ).json()

    response = client.delete(
        f"/api/v1/reviews/{review['id']}",
        headers={
            "Authorization": f"Bearer {token}",
        },
    )

    assert response.status_code == 204


def test_duplicate_review():
    user_email = create_user()
    token = get_user_token(user_email)

    movie = create_movie()

    payload = {
        "movie_id": movie["id"],
        "rating": 5,
        "comment": "Amazing",
    }

    client.post(
        "/api/v1/reviews",
        headers={
            "Authorization": f"Bearer {token}",
        },
        json=payload,
    )

    response = client.post(
        "/api/v1/reviews",
        headers={
            "Authorization": f"Bearer {token}",
        },
        json=payload,
    )

    assert response.status_code == 400


def test_create_review_without_token():
    movie = create_movie()

    response = client.post(
        "/api/v1/reviews",
        json={
            "movie_id": movie["id"],
            "rating": 5,
            "comment": "Amazing",
        },
    )

    assert response.status_code == 401