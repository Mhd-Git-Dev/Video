from django.urls import path
from . import views


urlpatterns = [
    path('', views.home, name='home'),
    path('my-videos/', views.my_videos, name='my_videos'),
    path('history/', views.history, name='history'),
    path('video/<int:video_id>/', views.video_detail, name='video_detail'),
    path('search/', views.search, name='search'),
]

