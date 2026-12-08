import pytest


@pytest.fixture
def language_data():
    return {'test_name': 'TOEIC',
 'score': 880,
 'grade': None,
 'test_date': '2026-10-01',
 'expiration_date': None}


def test_create_language(client, language_data):
    response = client.post(
        "/languages", json=language_data
    )

    assert response.status_code == 201
    assert "language_id" in response.json()
    assert response.json()["score"] == 880


def test_list_languages(client, language_data):
    created = client.post(
        "/languages", json=language_data
    )
    assert created.status_code == 201

    response = client.get("/languages")

    assert response.status_code == 200
    assert isinstance(response.json(), list)
    assert len(response.json()) == 1


def test_get_language(client, language_data):
    created = client.post(
        "/languages", json=language_data
    )
    assert created.status_code == 201

    resource_id = created.json()["language_id"]

    response = client.get(
        f"/languages/{resource_id}"
    )

    assert response.status_code == 200
    assert response.json()["language_id"] == resource_id
    assert response.json()["score"] == 880


def test_update_language(client, language_data):
    created = client.post(
        "/languages", json=language_data
    )
    assert created.status_code == 201

    resource_id = created.json()["language_id"]
    language_data["score"] = 950

    response = client.put(
        f"/languages/{resource_id}",
        json=language_data
    )

    assert response.status_code == 200
    assert response.json()["score"] == 950

    saved = client.get(
        f"/languages/{resource_id}"
    )
    assert saved.status_code == 200
    assert saved.json()["score"] == 950


def test_delete_language(client, language_data):
    created = client.post(
        "/languages", json=language_data
    )
    assert created.status_code == 201

    resource_id = created.json()["language_id"]

    response = client.delete(
        f"/languages/{resource_id}"
    )

    assert response.status_code == 204

    response = client.get(
        f"/languages/{resource_id}"
    )

    assert response.status_code == 404


@pytest.mark.parametrize(
    "method", ["GET", "PUT", "DELETE"]
)
def test_language_not_found(
    client, language_data, method
):
    url = "/languages/99999"

    if method == "PUT":
        response = client.put(
            url, json=language_data
        )
    else:
        response = client.request(method, url)

    assert response.status_code == 404


def test_language_validation(client, language_data):
    language_data["score"] = -1

    response = client.post(
        "/languages", json=language_data
    )

    assert response.status_code == 422
