from django.shortcuts import get_object_or_404
from rest_framework import serializers

from chats.models import Chat, Message
from chats.services import ChatService


class ChatSerializer(serializers.ModelSerializer):
    """
    Сериализатор обработки объекта Чат. Непльзя изменить: время создания.
    """

    class Meta:
        model = Chat
        fields = (
            "id",
            "title",
            "created_at",
        )
        read_only_fields = ("id", "created_at")

    def validate(self, data):
        """
        Проверка на наличие пустого названия
        """

        title = data.get('title')
        if not title:
            raise serializers.ValidationError("Title is required")
        return data


class MessageSerializer(serializers.ModelSerializer):
    """
    Сериализатор объекта сообщения чата. Нельзя изменить: чат, время создания.
    """

    class Meta:
        model = Message
        fields = (
            "id",
            "chat",
            "text",
            "created_at",
        )
        read_only_fields = ("id", "chat", "created_at")

    def validate(self, data):
        """
        Название не может быть пустым.
        """

        text = data.get('text')
        if not text:
            raise serializers.ValidationError("Text is required")
        return data


class ChatDetailSerializer(serializers.Serializer):
    """
    Сериализатор для получения объекта чата с сообщениями. Нельзя изменить: название чата, время создания, сообщения.
    """

    title = serializers.CharField(read_only=True)
    created_at = serializers.DateTimeField(read_only=True)
    messages = serializers.SerializerMethodField()

    def get_messages(self, obj):
        """
        Метод получения списка прикрепленных сообщений длинной limit (Query-параметры).
        """
        request = self.context.get("request")
        limit = int(request.query_params.get("limit", 20))

        chat_service = ChatService()
        message_qs = chat_service.get_last_messages(chat=obj, limit=limit)
        message = MessageSerializer(message_qs, many=True).data
        return message
