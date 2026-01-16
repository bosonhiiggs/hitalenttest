from django.db import models


class Chat(models.Model):
    """
    Модель чата. У чата может быть несколько сообщений
    """

    title = models.CharField(max_length=200, verbose_name="Название чата")
    created_at = models.DateTimeField("Время создания чата", auto_now_add=True)

    def save(self, *args, **kwargs):
        """
        Очистка пробелов в начале и конце названия при сохранении объекта.
        """

        self.title = self.title.strip()
        super(Chat, self).save(*args, **kwargs)

    def __str__(self):
        return self.title


class Message(models.Model):
    """
    Модель сообщения.
    """

    chat = models.ForeignKey(Chat, related_name='messages', on_delete=models.CASCADE,)
    text = models.TextField(max_length=5000, verbose_name="Текст сообщения", null=False, blank=False)
    created_at = models.DateTimeField(auto_now_add=True)

    def save(self, *args, **kwargs):
        self.text = self.text.strip()
        super(Message, self).save(*args, **kwargs)

    class Meta:
        ordering = ['created_at']
