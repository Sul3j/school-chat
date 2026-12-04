from django.contrib import admin

from .models import Message, Room

@admin.register(Room)
class RoomAdmin(admin.ModelAdmin):
    list_display = ("name", "slug", "created_at")
    prepopulated_fields = {"slug": ("name",)}
    search_fields = ("name", "description")

@admin.register(Message)
class MessageAdmin(admin.ModelAdmin):
    list_display = ("text", "author", "room", "created_at")
    list_filter = ("room", "created_at")
    search_fields = ("text", "author__username")