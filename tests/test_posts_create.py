import pytest


@pytest.mark.post
def test_create_post(posts_client, payloads):
    resp = posts_client.create(payloads["new_post"])
    assert resp.status_code == 201
    body = resp.json()
    assert body["title"] == payloads["new_post"]["title"]
