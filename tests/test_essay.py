import pytest


@pytest.fixture
def post_data():
    return {
        "company_name": "테스트 기업",
        "position": "IT 인턴",
        "deadline": "2026-12-31",
        "status": "지원 예정",
        "url": None,
        "description": None
    }


@pytest.fixture
def post_id(client, post_data):
    response = client.post(
        "/posts", json=post_data
    )

    assert response.status_code == 201

    return response.json()["post_id"]


@pytest.fixture
def essay_data():
    return {
        "question": "지원 동기를 작성해 주세요.",
        "answer": "테스트 답변입니다.",
        "character_limit": 1000
    }


@pytest.fixture
def essay_id(client, post_id, essay_data):
    response = client.post(
        f"/posts/{post_id}/essays",
        json=essay_data
    )

    assert response.status_code == 201

    return response.json()["essay_id"]


def test_create_essay(client, post_id, essay_data):
    response = client.post(
        f"/posts/{post_id}/essays",
        json=essay_data
    )

    assert response.status_code == 201
    assert response.json()["post_id"] == post_id
    assert response.json()["question"] == essay_data["question"]
    assert "essay_id" in response.json()


def test_list_essays(client, post_id, essay_id):
    response = client.get(
        f"/posts/{post_id}/essays"
    )

    assert response.status_code == 200
    assert isinstance(response.json(), list)
    assert len(response.json()) == 1
    assert response.json()[0]["essay_id"] == essay_id


def test_get_essay(client, post_id, essay_id):
    response = client.get(
        f"/posts/{post_id}/essays/{essay_id}"
    )

    assert response.status_code == 200
    assert response.json()["essay_id"] == essay_id
    assert response.json()["post_id"] == post_id


def test_update_essay(
    client, post_id, essay_id, essay_data
):
    essay_data["answer"] = "수정된 답변입니다."

    response = client.put(
        f"/posts/{post_id}/essays/{essay_id}",
        json=essay_data
    )

    assert response.status_code == 200
    assert response.json()["answer"] == "수정된 답변입니다."

    saved = client.get(
        f"/posts/{post_id}/essays/{essay_id}"
    )

    assert saved.status_code == 200
    assert saved.json()["answer"] == "수정된 답변입니다."


def test_delete_essay(client, post_id, essay_id):
    response = client.delete(
        f"/posts/{post_id}/essays/{essay_id}"
    )

    assert response.status_code == 204

    response = client.get(
        f"/posts/{post_id}/essays/{essay_id}"
    )

    assert response.status_code == 404


@pytest.mark.parametrize(
    "method", ["GET", "PUT", "DELETE"]
)
def test_essay_not_found(
    client, post_id, essay_data, method
):
    url = f"/posts/{post_id}/essays/99999"

    if method == "PUT":
        response = client.put(
            url, json=essay_data
        )
    else:
        response = client.request(method, url)

    assert response.status_code == 404


@pytest.mark.parametrize(
    "method", ["GET", "POST"]
)
def test_parent_post_not_found(
    client, essay_data, method
):
    url = "/posts/99999/essays"

    if method == "POST":
        response = client.post(
            url, json=essay_data
        )
    else:
        response = client.get(url)

    assert response.status_code == 404


@pytest.mark.parametrize(
    "method", ["GET", "PUT", "DELETE"]
)
def test_wrong_post(
    client, post_id, essay_id,
    post_data, essay_data, method
):
    post_data["company_name"] = "다른 기업"

    response = client.post(
        "/posts", json=post_data
    )

    assert response.status_code == 201

    other_post_id = response.json()["post_id"]

    url = f"/posts/{other_post_id}/essays/{essay_id}"

    if method == "PUT":
        response = client.put(
            url, json=essay_data
        )
    else:
        response = client.request(method, url)

    assert response.status_code == 404

    original = client.get(
        f"/posts/{post_id}/essays/{essay_id}"
    )

    assert original.status_code == 200
    assert original.json()["answer"] == essay_data["answer"]


@pytest.mark.parametrize(
    "character_limit, expected",
    [
        (1000, 201),
        (1, 201),
        (0, 422),
        (-1, 422)
    ]
)
def test_character_limit_validation(
    client, post_id, essay_data,
    character_limit, expected
):
    essay_data["character_limit"] = character_limit

    response = client.post(
        f"/posts/{post_id}/essays",
        json=essay_data
    )

    assert response.status_code == expected


def test_empty_question(client, post_id, essay_data):
    essay_data["question"] = ""

    response = client.post(
        f"/posts/{post_id}/essays",
        json=essay_data
    )

    assert response.status_code == 422


def test_cascade_delete(client, post_id, essay_id):
    import asyncio

    from sqlalchemy import select
    from api.models import Essay
    from conftest import TestSessionLocal

    response = client.delete(f"/posts/{post_id}")

    assert response.status_code == 204

    response = client.get(
        f"/posts/{post_id}/essays/{essay_id}"
    )

    assert response.status_code == 404

    async def find_essay():
        async with TestSessionLocal() as db:
            result = await db.execute(
                select(Essay).where(
                    Essay.essay_id == essay_id
                )
            )

            return result.scalars().first()

    deleted_essay = asyncio.run(find_essay())

    assert deleted_essay is None