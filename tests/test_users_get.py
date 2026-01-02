import pytest


@pytest.mark.users
def test_get_all_users(users_client):
    resp = users_client.get_all()

    assert resp.status_code == 200
    body = resp.json()

    assert isinstance(body, list)
    assert len(body) > 0

@pytest.mark.users
def test_get_user_by_id(users_client):
    resp = users_client.get_by_id(1)
    assert resp.status_code == 200
    assert resp.json().get("id") == 1

