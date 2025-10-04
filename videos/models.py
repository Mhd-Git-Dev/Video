from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone


class Video(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    video_file = models.FileField(upload_to='videos/')
    thumbnail = models.ImageField(upload_to='thumbnails/', blank=True, null=True)
    duration = models.DurationField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='videos')
    
    class Meta:
        ordering = ['-created_at']
    
    def __str__(self):
        return self.title


class VideoHistory(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='video_history')
    video = models.ForeignKey(Video, on_delete=models.CASCADE, related_name='history_entries')
    watched_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['-watched_at']
        unique_together = ['user', 'video']
    
    def __str__(self):
        return f"{self.user.username} watched {self.video.title}"
