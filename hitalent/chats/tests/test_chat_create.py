import pytest
from django.urls import reverse


@pytest.mark.django_db
def test_create_chat_success(api_client):
    url = reverse("chat-create")

    response = api_client.post(
        url,
        data={"title": "  My chat  "},
        format="json",
    )

    assert response.status_code == 201
    assert response.data["title"] == "My chat"


@pytest.mark.django_db
def test_create_chat_empty_title(api_client):
    url = reverse("chat-create")

    response = api_client.post(
        url,
        data={"title": ""},
        format="json",
    )

    assert response.status_code == 400


@pytest.mark.django_db
def test_create_chat_too_long(api_client):
    url = reverse("chat-create")

    long_title = "a" * 201
    response = api_client.post(url, data={"title": long_title}, format="json")

    assert response.status_code == 400