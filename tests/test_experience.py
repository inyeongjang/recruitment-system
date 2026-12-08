import pytest


@pytest.fixture
def experience_data():
    return {'type': '프로젝트',
 'title': 'FastAPI 프로젝트',
 'organization': '대학교',
 'start_date': '2026-11-27',
 'end_date': None,
 'role': '개발',
 'description': 'REST API 구현',
 'achievement': 'CRUD 구현'}


def test_create_experience(client, experience_data):
    response = client.post(
        "/experiences", json=experience_data
    )

    assert response.status_code == 201
    assert "experience_id" in response.json()
    assert response.json()["title"] == 'FastAPI 프로젝트'


def test_list_experiences(client, experience_data):
    created = client.post(
        "/experiences", json=experience_data
    )
    assert created.status_code == 201

    response = client.get("/experiences")

    assert response.status_code == 200
    assert isinstance(response.json(), list)
    assert len(response.json()) == 1


def test_get_experience(client, experience_data):
    created = client.post(
        "/experiences", json=experience_data
    )
    assert created.status_code == 201

    resource_id = created.json()["experience_id"]

    response = client.get(
        f"/experiences/{resource_id}"
    )

    assert response.status_code == 200
    assert response.json()["experience_id"] == resource_id
    assert response.json()["title"] == 'FastAPI 프로젝트'


def test_update_experience(client, experience_data):
    created = client.post(
        "/experiences", json=experience_data
    )
    assert created.status_code == 201

    resource_id = created.json()["experience_id"]
    experience_data["title"] = 'FastAPI 웹 서비스'

    response = client.put(
        f"/experiences/{resource_id}",
        json=experience_data
    )

    assert response.status_code == 200
    assert response.json()["title"] == 'FastAPI 웹 서비스'

    saved = client.get(
        f"/experiences/{resource_id}"
    )
    assert saved.status_code == 200
    assert saved.json()["title"] == 'FastAPI 웹 서비스'


def test_delete_experience(client, experience_data):
    created = client.post(
        "/experiences", json=experience_data
    )
    assert created.status_code == 201

    resource_id = created.json()["experience_id"]

    response = client.delete(
        f"/experiences/{resource_id}"
    )

    assert response.status_code == 204

    response = client.get(
        f"/experiences/{resource_id}"
    )

    assert response.status_code == 404


@pytest.mark.parametrize(
    "method", ["GET", "PUT", "DELETE"]
)
def test_experience_not_found(
    client, experience_data, method
):
    url = "/experiences/99999"

    if method == "PUT":
        response = client.put(
            url, json=experience_data
        )
    else:
        response = client.request(method, url)

    assert response.status_code == 404


def test_experience_validation(client, experience_data):
    experience_data["title"] = ''

    response = client.post(
        "/experiences", json=experience_data
    )

    assert response.status_code == 422
