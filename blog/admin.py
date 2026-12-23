from django.contrib import admin
from django_summernote.admin import SummernoteModelAdmin

from .models import Comment, Post


@admin.register(Post)
class PostAdmin(SummernoteModelAdmin):
    """Admin page for posts, with search, filters and a rich text editor."""

    list_display = ("title", "slug", "status", "created_on")
    search_fields = ["title", "content"]
    list_filter = ("status", "created_on")
    prepopulated_fields = {"slug": ("title",)}
    summernote_fields = ("content",)


admin.site.register(Comment)
