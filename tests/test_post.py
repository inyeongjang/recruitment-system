import pytest


@pytest.fixture
def post_data():
    return {'company_name': '테스트 기업',
 'position': 'IT 인턴',
 'deadline': '2026-12-31',
 'status': '지원 예정',
 'url': None,
 'description': '체험형 인턴'}


def test_create_post(client, post_data):
    response = client.post(
        "/posts", json=post_data
    )

    assert response.status_code == 201
    assert "post_id" in response.json()
    assert response.json()["position"] == 'IT 인턴'


def test_list_posts(client, post_data):
    created = client.post(
        "/posts", json=post_data
    )
    assert created.status_code == 201

    response = client.get("/posts")

    assert response.status_code == 200
    assert isinstance(response.json(), list)
    assert len(response.json()) == 1


def test_get_post(client, post_data):
    created = client.post(
        "/posts", json=post_data
    )
    assert created.status_code == 201

    resource_id = created.json()["post_id"]

    response = client.get(
        f"/posts/{resource_id}"
    )

    assert response.status_code == 200
    assert response.json()["post_id"] == resource_id
    assert response.json()["position"] == 'IT 인턴'


def test_update_post(client, post_data):
    created = client.post(
        "/posts", json=post_data
    )
    assert created.status_code == 201

    resource_id = created.json()["post_id"]
    post_data["position"] = '보안 인턴'

    response = client.put(
        f"/posts/{resource_id}",
        json=post_data
    )

    assert response.status_code == 200
    assert response.json()["position"] == '보안 인턴'

    saved = client.get(
        f"/posts/{resource_id}"
    )
    assert saved.status_code == 200
    assert saved.json()["position"] == '보안 인턴'


def test_delete_post(client, post_data):
    created = client.post(
        "/posts", json=post_data
    )
    assert created.status_code == 201

    resource_id = created.json()["post_id"]

    response = client.delete(
        f"/posts/{resource_id}"
    )

    assert response.status_code == 204

    response = client.get(
        f"/posts/{resource_id}"
    )

    assert response.status_code == 404


@pytest.mark.parametrize(
    "method", ["GET", "PUT", "DELETE"]
)
def test_post_not_found(
    client, post_data, method
):
    url = "/posts/99999"

    if method == "PUT":
        response = client.put(
            url, json=post_data
        )
    else:
        response = client.request(method, url)

    assert response.status_code == 404


def test_post_validation(client, post_data):
    post_data["position"] = ''

    response = client.post(
        "/posts", json=post_data
    )

    assert response.status_code == 422
