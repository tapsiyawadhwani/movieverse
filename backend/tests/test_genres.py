from tests.conftest import client
from tests.database import TestingSessionLocal

from app.models.user import User
from app.core.security import hash_password
from app.models.user import UserRole


def create_admin():
    db = TestingSessionLocal()

    admin = User(
        username="admin_test",
        email="admin@test.com",
        hashed_password=hash_password("Password123"),
        role=UserRole.ADMIN,
    )

    db.add(admin)
    db.commit()
    db.close()


def get_admin_token():
    response = client.post(
        "/api/v1/auth/login",
        json={
            "email": "admin@test.com",
            "password": "Password123",
        },
    )

    return response.json()["access_token"]


def test_create_genre():
    create_admin()
    token = get_admin_token()

    response = client.post(
        "/api/v1/genres",
        headers={
            "Authorization": f"Bearer {token}",
        },
        json={
            "name": "Action",
            "description": "Action movies",
        },
    )

    assert response.status_code == 201
    assert response.json()["name"] == "Action"


def test_get_all_genres():
    response = client.get("/api/v1/genres")

    assert response.status_code == 200
    assert isinstance(response.json(), list)


def test_get_genre_by_id():
    genres = client.get("/api/v1/genres").json()

    genre_id = genres[0]["id"]

    response = client.get(
        f"/api/v1/genres/{genre_id}"
    )

    assert response.status_code == 200


def test_duplicate_genre():
    token = get_admin_token()

    response = client.post(
        "/api/v1/genres",
        headers={
            "Authorization": f"Bearer {token}",
        },
        json={
            "name": "Action",
            "description": "Duplicate",
        },
    )

    assert response.status_code == 400


def test_update_genre():
    token = get_admin_token()

    genres = client.get("/api/v1/genres").json()

    genre_id = genres[0]["id"]

    response = client.put(
        f"/api/v1/genres/{genre_id}",
        headers={
            "Authorization": f"Bearer {token}",
        },
        json={
            "name": "Adventure",
            "description": "Updated",
        },
    )

    assert response.status_code == 200
    assert response.json()["name"] == "Adventure"


def test_delete_genre():
    token = get_admin_token()

    response = client.post(
        "/api/v1/genres",
        headers={
            "Authorization": f"Bearer {token}",
        },
        json={
            "name": "Comedy",
            "description": "Comedy movies",
        },
    )

    genre_id = response.json()["id"]

    response = client.delete(
        f"/api/v1/genres/{genre_id}",
        headers={
            "Authorization": f"Bearer {token}",
        },
    )

    assert response.status_code == 204


def test_create_genre_without_token():
    response = client.post(
        "/api/v1/genres",
        json={
            "name": "Drama",
            "description": "Drama movies",
        },
    )

    assert response.status_code == 401