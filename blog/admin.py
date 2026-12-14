from django.contrib import admin
from .models import Post


@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ('title', 'user', 'created_at', 'is_active', 'is_deleted')
    list_filter = ('is_active', 'is_deleted', 'created_at')
    search_fields = ('title', 'summary', 'textbody')