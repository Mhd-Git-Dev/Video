from django.contrib import admin
from .models import Video, VideoHistory


@admin.register(Video)
class VideoAdmin(admin.ModelAdmin):
    list_display = ['title', 'user', 'created_at']
    list_filter = ['created_at', 'user']
    search_fields = ['title', 'description']


@admin.register(VideoHistory)
class VideoHistoryAdmin(admin.ModelAdmin):
    list_display = ['user', 'video', 'watched_at']
    list_filter = ['watched_at', 'user']
    search_fields = ['user__username', 'video__title']
