from tests.conftest import client


def get_admin_token():
    client.post(
        "/api/v1/auth/register",
        json={
            "username": "people_admin",
            "email": "people_admin@example.com",
            "password": "Password123",
        },
    )

    from tests.database import TestingSessionLocal
    from app.models.user import User, UserRole

    db = TestingSessionLocal()

    user = (
        db.query(User)
        .filter(User.email == "people_admin@example.com")
        .first()
    )

    user.role = UserRole.ADMIN
    db.commit()
    db.close()

    response = client.post(
        "/api/v1/auth/login",
        json={
            "email": "people_admin@example.com",
            "password": "Password123",
        },
    )

    return response.json()["access_token"]


def get_user_token():
    client.post(
        "/api/v1/auth/register",
        json={
            "username": "normal_person_user",
            "email": "normal_person@example.com",
            "password": "Password123",
        },
    )

    response = client.post(
        "/api/v1/auth/login",
        json={
            "email": "normal_person@example.com",
            "password": "Password123",
        },
    )

    return response.json()["access_token"]


def test_create_person_admin():
    token = get_admin_token()

    response = client.post(
        "/api/v1/people",
        headers={
            "Authorization": f"Bearer {token}",
        },
        json={
            "full_name": "Robert Downey Jr.",
            "biography": "Actor",
            "birth_date": "1965-04-04",
            "profile_image": "https://example.com/rdj.jpg",
        },
    )

    assert response.status_code == 201


def test_create_person_duplicate_name():
    token = get_admin_token()

    client.post(
        "/api/v1/people",
        headers={
            "Authorization": f"Bearer {token}",
        },
        json={
            "full_name": "Chris Evans",
            "biography": "Actor",
        },
    )

    response = client.post(
        "/api/v1/people",
        headers={
            "Authorization": f"Bearer {token}",
        },
        json={
            "full_name": "Chris Evans",
            "biography": "Another",
        },
    )

    assert response.status_code == 400


def test_get_all_people():
    response = client.get("/api/v1/people")

    assert response.status_code == 200
    assert isinstance(response.json(), list)


def test_get_person_by_id():
    token = get_admin_token()

    create = client.post(
        "/api/v1/people",
        headers={
            "Authorization": f"Bearer {token}",
        },
        json={
            "full_name": "Scarlett Johansson",
        },
    )

    person_id = create.json()["id"]

    response = client.get(
        f"/api/v1/people/{person_id}"
    )

    assert response.status_code == 200


def test_update_person():
    token = get_admin_token()

    create = client.post(
        "/api/v1/people",
        headers={
            "Authorization": f"Bearer {token}",
        },
        json={
            "full_name": "Tom Holland",
        },
    )

    person_id = create.json()["id"]

    response = client.put(
        f"/api/v1/people/{person_id}",
        headers={
            "Authorization": f"Bearer {token}",
        },
        json={
            "biography": "Spider-Man actor",
        },
    )

    assert response.status_code == 200
    assert response.json()["biography"] == "Spider-Man actor"


def test_delete_person():
    token = get_admin_token()

    create = client.post(
        "/api/v1/people",
        headers={
            "Authorization": f"Bearer {token}",
        },
        json={
            "full_name": "Delete Person",
        },
    )

    person_id = create.json()["id"]

    response = client.delete(
        f"/api/v1/people/{person_id}",
        headers={
            "Authorization": f"Bearer {token}",
        },
    )

    assert response.status_code == 204


def test_create_person_without_token():
    response = client.post(
        "/api/v1/people",
        json={
            "full_name": "Unauthorized",
        },
    )

    assert response.status_code == 401


def test_create_person_as_normal_user():
    token = get_user_token()

    response = client.post(
        "/api/v1/people",
        headers={
            "Authorization": f"Bearer {token}",
        },
        json={
            "full_name": "Forbidden User",
        },
    )

    assert response.status_code == 403