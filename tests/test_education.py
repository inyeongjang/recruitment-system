import pytest


@pytest.fixture
def education_data():
    return {
        "school_name": "테스트대학교",
        "major": "컴퓨터공학과",
        "admission_date": "2023-03-01",
        "graduation_date": None,
        "gpa": 4.43,
        "status": "재학"
    }


def test_create_education(client, education_data):
    response = client.post(
        "/educations",
        json=education_data
    )

    assert response.status_code == 201
    assert response.json()["school_name"] == "테스트대학교"
    assert response.json()["gpa"] == 4.43
    assert "education_id" in response.json()


def test_list_educations(client, education_data):
    client.post("/educations", json=education_data)

    response = client.get("/educations")

    assert response.status_code == 200
    assert isinstance(response.json(), list)
    assert len(response.json()) == 1


def test_get_education(client, education_data):
    created = client.post(
        "/educations",
        json=education_data
    )

    education_id = created.json()["education_id"]

    response = client.get(
        f"/educations/{education_id}"
    )

    assert response.status_code == 200
    assert response.json()["education_id"] == education_id
    assert response.json()["major"] == "컴퓨터공학과"


def test_update_education(client, education_data):
    created = client.post(
        "/educations",
        json=education_data
    )

    education_id = created.json()["education_id"]

    education_data["gpa"] = 4.5

    response = client.put(
        f"/educations/{education_id}",
        json=education_data
    )

    assert response.status_code == 200
    assert response.json()["gpa"] == 4.5

    saved = client.get(f"/educations/{education_id}")
    assert saved.json()["gpa"] == 4.5


def test_delete_education(client, education_data):
    created = client.post(
        "/educations",
        json=education_data
    )

    education_id = created.json()["education_id"]

    response = client.delete(
        f"/educations/{education_id}"
    )

    assert response.status_code == 204

    response = client.get(
        f"/educations/{education_id}"
    )

    assert response.status_code == 404


@pytest.mark.parametrize(
    "method",
    ["GET", "PUT", "DELETE"]
)
def test_education_not_found(
    client, education_data, method
):
    url = "/educations/99999"

    if method == "PUT":
        response = client.put(url, json=education_data)
    else:
        response = client.request(method, url)

    assert response.status_code == 404


@pytest.mark.parametrize(
    "gpa, expected",
    [
        (0.0, 201),
        (4.5, 201),
        (-0.1, 422),
        (4.6, 422)
    ]
)
def test_education_gpa_validation(
    client, education_data, gpa, expected
):
    education_data["gpa"] = gpa

    response = client.post(
        "/educations",
        json=education_data
    )

    assert response.status_code == expected