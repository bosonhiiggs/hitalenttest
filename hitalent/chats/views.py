from django.shortcuts import get_object_or_404
from drf_spectacular.utils import extend_schema, OpenApiResponse, OpenApiParameter
from rest_framework import generics, status
from rest_framework.response import Response

from chats.models import Chat, Message
from chats.serializers import ChatSerializer, MessageSerializer, ChatDetailSerializer


@extend_schema(
    summary="Создать чат",
    description="Создаёт новый чат с указанным названием.",
    request=ChatSerializer,
    responses={
        201: ChatSerializer,
        400: OpenApiResponse(description="Ошибка валидации"),
    },
)
class ChatCreateView(generics.CreateAPIView):
    """
    View создания объекта чата.
    """

    queryset = Chat.objects.all()
    serializer_class = ChatSerializer


@extend_schema(
    summary="Создать сообщение в чате",
    description="Создаёт сообщение в указанном чате.",
    request=MessageSerializer,
    responses={
        201: MessageSerializer,
        400: OpenApiResponse(description="Ошибка валидации"),
        404: OpenApiResponse(description="Чат не найден"),
    },
)
class MessageCreateView(generics.CreateAPIView):
    """
    View создания объекта сообщений чата
    """

    queryset = Message.objects.all()
    serializer_class = MessageSerializer

    def create(self, request, *args, **kwargs):
        """
        Метод создания сообщений.
        """

        chat = get_object_or_404(Chat, pk=kwargs['pk'])

        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save(chat=chat)

        return Response(serializer.data, status=status.HTTP_201_CREATED)


@extend_schema(
    methods=["GET"],
    summary="Получить чат с сообщениями",
    description="Возвращает чат и последние сообщения, ограниченные параметром limit.",
    parameters=[
        OpenApiParameter(
            name="limit",
            type=int,
            description="Количество последних сообщений (по умолчанию 20, максимум 100)",
            required=False,
        ),
    ],
    responses={
        200: ChatDetailSerializer,
        404: OpenApiResponse(description="Чат не найден"),
    },
)
class ChatDetailView(generics.RetrieveDestroyAPIView):
    """
    View получения чата с сообщениями; каскадного удаления чата с сообщениями.
    """

    queryset = Chat.objects.prefetch_related('messages')
    serializer_class = ChatDetailSerializer

    @extend_schema(
        methods=["DELETE"],
        summary="Удалить чат",
        description="Удаляет чат и все связанные с ним сообщения.",
        responses={
            204: OpenApiResponse(description="Чат удалён"),
            404: OpenApiResponse(description="Чат не найден"),
        },
    )
    def delete(self, request, *args, **kwargs):
        return super().delete(request, *args, **kwargs)