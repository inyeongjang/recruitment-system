import pytest


@pytest.fixture
def certification_data():
    return {'name': 'ADsP',
 'issuer': '한국데이터산업진흥원',
 'acquired_date': '2026-11-20',
 'expiration_date': None,
 'certificate_number': None}


def test_create_certification(client, certification_data):
    response = client.post(
        "/certifications", json=certification_data
    )

    assert response.status_code == 201
    assert "certification_id" in response.json()
    assert response.json()["name"] == 'ADsP'


def test_list_certifications(client, certification_data):
    created = client.post(
        "/certifications", json=certification_data
    )
    assert created.status_code == 201

    response = client.get("/certifications")

    assert response.status_code == 200
    assert isinstance(response.json(), list)
    assert len(response.json()) == 1


def test_get_certification(client, certification_data):
    created = client.post(
        "/certifications", json=certification_data
    )
    assert created.status_code == 201

    resource_id = created.json()["certification_id"]

    response = client.get(
        f"/certifications/{resource_id}"
    )

    assert response.status_code == 200
    assert response.json()["certification_id"] == resource_id
    assert response.json()["name"] == 'ADsP'


def test_update_certification(client, certification_data):
    created = client.post(
        "/certifications", json=certification_data
    )
    assert created.status_code == 201

    resource_id = created.json()["certification_id"]
    certification_data["name"] = 'SQLD'

    response = client.put(
        f"/certifications/{resource_id}",
        json=certification_data
    )

    assert response.status_code == 200
    assert response.json()["name"] == 'SQLD'

    saved = client.get(
        f"/certifications/{resource_id}"
    )
    assert saved.status_code == 200
    assert saved.json()["name"] == 'SQLD'


def test_delete_certification(client, certification_data):
    created = client.post(
        "/certifications", json=certification_data
    )
    assert created.status_code == 201

    resource_id = created.json()["certification_id"]

    response = client.delete(
        f"/certifications/{resource_id}"
    )

    assert response.status_code == 204

    response = client.get(
        f"/certifications/{resource_id}"
    )

    assert response.status_code == 404


@pytest.mark.parametrize(
    "method", ["GET", "PUT", "DELETE"]
)
def test_certification_not_found(
    client, certification_data, method
):
    url = "/certifications/99999"

    if method == "PUT":
        response = client.put(
            url, json=certification_data
        )
    else:
        response = client.request(method, url)

    assert response.status_code == 404


def test_certification_validation(client, certification_data):
    certification_data["name"] = ''

    response = client.post(
        "/certifications", json=certification_data
    )

    assert response.status_code == 422
