# HitalentTest

Тестовое задание: API чатов и сообщений.

## Модели
Модель Чата:

```angular2html
Chat
- id: int
- title: str
- created_at: datetime
```

Модель Сообщений:

```angular2html
Message
- id: int
- chat_id: FK(Chat)
- text: str
- created_at: datetime
```

## Методы

1. `POST /api/chats/` Создать чат

    *Body:*
    ```
    {
        title: "Example title"
    }
    ```   
   *Response:* созданный чат с названием
    
2. `POST /api/chats/{id}/messages/` Отправить сообщение в чат
    *Body:*
    ```
   {
        text: "Example message text"
   }
   ```
   *Response:* Созданное сообщение
3. `GET /api/chats/{id}/?limit=10` Получить чат  и последние N сообщений

    *Query:* `?limit=10`
4. `DELETE /api/chats/{id}` Удалить чат каскадно с сообщениями

## Стэк

1. Framework: Django
2. Database: PostgreSQL
3. Docker, docker-compose, pytest

## Запуск

### Клонирование репозитория
```bash
  git clone https://github.com/bosonhiiggs/hitalenttest
```

### Запуск контейнера
```bash
  docker compose up --build
```

### Доступ к API
http://localhost:8000

## Запуск тестов

```bash
  docker-compose run --rm tests
```

