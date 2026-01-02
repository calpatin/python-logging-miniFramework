import pytest


@pytest.mark.users
def test_create_user(users_client):
    """
    JSONPlaceholder ACCEPTA POST /users si raspunde cu 201 Created.
    Verificam raspunsul.
    """
    new_user = {
        "name": "Catalin Test",
        "username": "catalintest",
        "email": "catalin@example.com",
    }

    resp = users_client.create_user(new_user)

    # JSONPlaceholder raspunde 201 la POST /users
    assert resp.status_code == 201

    body = resp.json()
    assert body["name"] == new_user["name"]
    assert body["username"] == new_user["username"]
    assert body["email"] == new_user["email"]
