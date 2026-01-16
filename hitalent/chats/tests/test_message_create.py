import pytest
from django.urls import reverse


@pytest.mark.django_db
def test_create_message_success(api_client, chat):
    url = reverse("message-create", kwargs={"pk": chat.id})

    response = api_client.post(
        url,
        data={"text": " Hello world "},
        format="json",
    )

    assert response.status_code == 201
    assert response.data["text"] == "Hello world"


@pytest.mark.django_db
def test_create_message_chat_not_found(api_client, chat):
    url = reverse("message-create", kwargs={"pk": chat.id + 1})

    response = api_client.post(
        url,
        data={"text": "Hello"},
        format="json",
    )

    assert response.status_code == 404


@pytest.mark.django_db
def test_create_message_too_long(api_client, chat):
    url = reverse("message-create", kwargs={"pk": chat.id})
    long_text = "x" * 5001
    response = api_client.post(url, data={"text": long_text}, format="json")
    assert response.status_code == 400
