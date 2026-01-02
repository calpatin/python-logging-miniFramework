import pytest


@pytest.mark.posts
def test_get_all_posts(posts_client):
    resp = posts_client.get_all()

    assert resp.status_code == 200
    body = resp.json()

    assert isinstance(body, list)
    # Verificam ca exista macar un post
    assert len(body) > 0
