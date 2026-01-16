from django.urls import path
from .views import (
    ChatCreateView,
    ChatDetailView,
    MessageCreateView,
)


urlpatterns = [
    path("chats/", ChatCreateView.as_view(), name="chat-create"),
    path("chats/<int:pk>/", ChatDetailView.as_view(), name="chat-detail"),
    path("chats/<int:pk>/messages/", MessageCreateView.as_view(), name="message-create"),
]