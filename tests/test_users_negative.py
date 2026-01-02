import pytest


@pytest.mark.users
def test_get_invalid_user(users_client):
    """
    JSONPlaceholder poate intoarce:
      - 404 Not Found
      - sau 200 + {} (lista goala)
    """
    resp = users_client.get_by_id(99999)

    assert resp.status_code in (404, 200)

    if resp.status_code == 200:
        assert resp.json() == {} or resp.json().get("id") is None
