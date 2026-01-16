from typing import List

from chats.models import Chat, Message


class ChatService:
    """
    Сервис для объекта чата
    """

    @staticmethod
    def get_last_messages(chat: Chat, limit: int) -> List[Message]:
        """
        Сбор списка сообщений чата.
        :param chat: Объект чата.
        :param limit: Количество подгружаемых сообщений.
        :return: Список сообщений (по-умолчанию 20).
        """
        limit = min(limit, 100)
        messages_qs = chat.messages.order_by("-created_at")[:limit]
        return list(reversed(messages_qs))