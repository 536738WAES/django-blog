from django.contrib import admin
from django_summernote.admin import SummernoteModelAdmin

from .models import About, CollaborateRequest


@admin.register(About)
class AboutAdmin(SummernoteModelAdmin):
    """Admin page for the About text, with a rich text editor."""

    summernote_fields = ("content",)


@admin.register(CollaborateRequest)
class CollaborateRequestAdmin(admin.ModelAdmin):
    """Admin page for collaboration requests, filtered by read or unread."""

    list_display = ("name", "email", "message", "read")
    list_filter = ("read",)
