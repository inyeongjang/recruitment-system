import pytest


@pytest.fixture
def award_data():
    return {'name': '우수 논문상',
 'organization': '테스트 학회',
 'award_date': '2026-02-05',
 'description': '연구 성과'}


def test_create_award(client, award_data):
    response = client.post(
        "/awards", json=award_data
    )

    assert response.status_code == 201
    assert "award_id" in response.json()
    assert response.json()["name"] == '우수 논문상'


def test_list_awards(client, award_data):
    created = client.post(
        "/awards", json=award_data
    )
    assert created.status_code == 201

    response = client.get("/awards")

    assert response.status_code == 200
    assert isinstance(response.json(), list)
    assert len(response.json()) == 1


def test_get_award(client, award_data):
    created = client.post(
        "/awards", json=award_data
    )
    assert created.status_code == 201

    resource_id = created.json()["award_id"]

    response = client.get(
        f"/awards/{resource_id}"
    )

    assert response.status_code == 200
    assert response.json()["award_id"] == resource_id
    assert response.json()["name"] == '우수 논문상'


def test_update_award(client, award_data):
    created = client.post(
        "/awards", json=award_data
    )
    assert created.status_code == 201

    resource_id = created.json()["award_id"]
    award_data["name"] = '최우수 논문상'

    response = client.put(
        f"/awards/{resource_id}",
        json=award_data
    )

    assert response.status_code == 200
    assert response.json()["name"] == '최우수 논문상'

    saved = client.get(
        f"/awards/{resource_id}"
    )
    assert saved.status_code == 200
    assert saved.json()["name"] == '최우수 논문상'


def test_delete_award(client, award_data):
    created = client.post(
        "/awards", json=award_data
    )
    assert created.status_code == 201

    resource_id = created.json()["award_id"]

    response = client.delete(
        f"/awards/{resource_id}"
    )

    assert response.status_code == 204

    response = client.get(
        f"/awards/{resource_id}"
    )

    assert response.status_code == 404


@pytest.mark.parametrize(
    "method", ["GET", "PUT", "DELETE"]
)
def test_award_not_found(
    client, award_data, method
):
    url = "/awards/99999"

    if method == "PUT":
        response = client.put(
            url, json=award_data
        )
    else:
        response = client.request(method, url)

    assert response.status_code == 404


def test_award_validation(client, award_data):
    award_data["name"] = ''

    response = client.post(
        "/awards", json=award_data
    )

    assert response.status_code == 422
