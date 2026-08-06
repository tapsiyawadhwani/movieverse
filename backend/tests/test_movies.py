from uuid import uuid4

from tests.conftest import client
from tests.database import TestingSessionLocal

from app.core.security import hash_password
from app.models.user import User
from app.models.user import UserRole


def create_admin():
    db = TestingSessionLocal()

    admin = User(
        username=f"movie_admin_{uuid4().hex[:8]}",
        email=f"movie_admin_{uuid4().hex[:8]}@test.com",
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


def create_movie(token: str):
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


def test_create_movie():
    email = create_admin()
    token = get_admin_token(email)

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

    assert response.status_code == 201


def test_get_movies():
    email = create_admin()
    token = get_admin_token(email)

    create_movie(token)

    response = client.get(
        "/api/v1/movies",
        headers={
            "Authorization": f"Bearer {token}",
        },
    )

    assert response.status_code == 200
    assert isinstance(response.json(), list)


def test_get_movie():
    email = create_admin()
    token = get_admin_token(email)

    movie = create_movie(token)

    response = client.get(
        f"/api/v1/movies/{movie['id']}",
        headers={
            "Authorization": f"Bearer {token}",
        },
    )

    assert response.status_code == 200


def test_update_movie():
    email = create_admin()
    token = get_admin_token(email)

    movie = create_movie(token)

    response = client.put(
        f"/api/v1/movies/{movie['id']}",
        headers={
            "Authorization": f"Bearer {token}",
        },
        json={
            "title": "Updated Movie",
        },
    )

    assert response.status_code == 200
    assert response.json()["title"] == "Updated Movie"


def test_delete_movie():
    email = create_admin()
    token = get_admin_token(email)

    movie = create_movie(token)

    response = client.delete(
        f"/api/v1/movies/{movie['id']}",
        headers={
            "Authorization": f"Bearer {token}",
        },
    )

    assert response.status_code == 204


def test_get_movie_not_found():
    email = create_admin()
    token = get_admin_token(email)

    response = client.get(
        "/api/v1/movies/11111111-1111-1111-1111-111111111111",
        headers={
            "Authorization": f"Bearer {token}",
        },
    )

    assert response.status_code == 404


def test_create_movie_without_token():
    response = client.post(
        "/api/v1/movies",
        json={
            "title": "Movie",
            "description": "Description",
            "release_date": "2024-01-01",
            "duration": 120,
            "language": "English",
            "country": "USA",
            "genre_ids": [],
            "person_ids": [],
        },
    )

    assert response.status_code == 401

def test_search_movies():
    email = create_admin()
    token = get_admin_token(email)

    create_movie(token)

    response = client.get(
        "/api/v1/movies?search=Inter",
        headers={
            "Authorization": f"Bearer {token}",
        },
    )

    assert response.status_code == 200
    assert len(response.json()) >= 1


def test_filter_by_language():
    email = create_admin()
    token = get_admin_token(email)

    create_movie(token)

    response = client.get(
        "/api/v1/movies?language=English",
        headers={
            "Authorization": f"Bearer {token}",
        },
    )

    assert response.status_code == 200
    assert len(response.json()) >= 1


def test_filter_by_country():
    email = create_admin()
    token = get_admin_token(email)

    create_movie(token)

    response = client.get(
        "/api/v1/movies?country=USA",
        headers={
            "Authorization": f"Bearer {token}",
        },
    )

    assert response.status_code == 200
    assert len(response.json()) >= 1


def test_filter_featured():
    email = create_admin()
    token = get_admin_token(email)

    response = client.post(
        "/api/v1/movies",
        headers={
            "Authorization": f"Bearer {token}",
        },
        json={
            "title": "Featured Movie",
            "description": "Featured",
            "release_date": "2024-01-01",
            "duration": 120,
            "language": "English",
            "country": "USA",
            "poster_url": None,
            "trailer_url": None,
            "is_featured": True,
            "genre_ids": [],
            "person_ids": [],
        },
    )

    assert response.status_code == 201

    response = client.get(
        "/api/v1/movies?featured=true",
        headers={
            "Authorization": f"Bearer {token}",
        },
    )

    assert response.status_code == 200
    assert any(movie["is_featured"] for movie in response.json())


def test_pagination():
    email = create_admin()
    token = get_admin_token(email)

    create_movie(token)

    response = client.get(
        "/api/v1/movies?page=1&size=1",
        headers={
            "Authorization": f"Bearer {token}",
        },
    )

    assert response.status_code == 200
    assert len(response.json()) <= 1


def test_sort_by_release_date():
    email = create_admin()
    token = get_admin_token(email)

    create_movie(token)

    response = client.get(
        "/api/v1/movies?sort=release_date",
        headers={
            "Authorization": f"Bearer {token}",
        },
    )

    assert response.status_code == 200