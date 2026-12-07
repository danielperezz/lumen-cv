from typing import Any

import pytest
from fastapi.testclient import TestClient

SAVED_PROFILE = {
    "name": "Ada Lovelace",
    "skills": [{"name": "Go", "level": 3}, {"name": "SQL", "level": 2}],
    "contact": {"email": None, "links": ["https://example.com"]},
    "zebra": 1,
    "alpha": True,
}


def test_get_profile_before_any_save_returns_empty_object(client: TestClient) -> None:
    response = client.get("/profile")

    assert response.status_code == 200
    assert response.json() == {}


@pytest.mark.parametrize("profile", [SAVED_PROFILE, {}])
def test_put_profile_round_trips_object(client: TestClient, profile: dict[str, Any]) -> None:
    response = client.put("/profile", json=profile)

    assert response.status_code == 200
    assert response.json() == profile
    assert client.get("/profile").json() == profile


def test_put_profile_replaces_previous_document(client: TestClient) -> None:
    client.put("/profile", json=SAVED_PROFILE)

    client.put("/profile", json={"name": "Grace Hopper"})

    assert client.get("/profile").json() == {"name": "Grace Hopper"}


def test_put_profile_preserves_key_order(client: TestClient) -> None:
    client.put("/profile", json=SAVED_PROFILE)

    assert list(client.get("/profile").json()) == list(SAVED_PROFILE)


@pytest.mark.parametrize(
    "body",
    [
        pytest.param('["a", "b"]', id="array"),
        pytest.param('"a string"', id="string"),
        pytest.param("42", id="number"),
        pytest.param("true", id="boolean"),
        pytest.param("null", id="null"),
    ],
)
def test_put_profile_rejects_non_object_json(client: TestClient, body: str) -> None:
    client.put("/profile", json=SAVED_PROFILE)

    response = client.put("/profile", content=body, headers={"Content-Type": "application/json"})

    assert response.status_code == 422
    assert client.get("/profile").json() == SAVED_PROFILE


def test_put_profile_rejects_malformed_json(client: TestClient) -> None:
    client.put("/profile", json=SAVED_PROFILE)

    response = client.put("/profile", content='{"name": ', headers={"Content-Type": "application/json"})

    assert response.status_code == 422
    assert client.get("/profile").json() == SAVED_PROFILE
