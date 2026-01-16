import pytest
from django.urls import reverse

from chats.models import Chat, Message


@pytest.mark.django_db
def test_get_chat_with_messages(api_client, chat, messages):
    url = reverse("chat-detail", kwargs={"pk": chat.id})

    response = api_client.get(url)

    assert response.status_code == 200
    assert response.data["title"] == chat.title.strip()
    assert len(response.data["messages"]) == len(messages)


@pytest.mark.django_db
def test_get_chat_with_limit(api_client, chat, messages):
    url = reverse("chat-detail", kwargs={"pk": chat.id})
    limit = 2
    response = api_client.get(url, {"limit": limit})

    assert response.status_code == 200
    assert len(response.data["messages"]) == limit


@pytest.mark.django_db
def test_delete_chat_cascade(api_client, chat, messages):
    url = reverse("chat-detail", kwargs={"pk": chat.id})

    response = api_client.delete(url)

    assert response.status_code == 204
    assert Chat.objects.count() == 0
    assert Message.objects.count() == 0
