from django.db import models
from django.utils.text import slugify
from django.conf import settings

def make_slug(name: str) -> str:
    return slugify(name.replace("ł", "l").replace("Ł", "L"))

class Room(models.Model):
    name = models.CharField("nazwa", max_length=50, unique=True)
    slug = models.SlugField("adres", max_length=60, unique=True)
    description = models.CharField("opis", max_length=200, blank=True)
    created_at = models.DateTimeField("utworzono", auto_now_add=True)

    class Meta:
        ordering: ["name"]
        verbose_name = "pokój"
        verbose_name_plural = "pokoje"

    def __str__(self):
        return self.name

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = make_slug(self.name)
        super().save(*args, **kwargs)

class Message(models.Model):
    room = models.ForeignKey(Room, on_delete=models.CASCADE, related_name="messages", verbose_name="pokój")
    author = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="messages", verbose_name="autor")
    text = models.TextField("treść", max_length=1000)
    created_at = models.DateTimeField("wysłano", auto_now_add=True, db_index=True)

    class Meta:
        ordering = ["created_at"]
        verbose_name = "wiadomość"
        verbose_name_plural = "wiadomości"

    def __str__(self):
        return f"{self.author}: {self.text[:40]}"