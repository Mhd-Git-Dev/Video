from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.db.models import Q
from django.utils import timezone
from .models import Video, VideoHistory


def home(request):
    videos = Video.objects.all()[:12]  # Limite à 12 vidéos pour la page d'accueil
    context = {'videos': videos}
    return render(request, 'videos/home.html', context)


@login_required
def my_videos(request):
    videos = Video.objects.filter(user=request.user)
    context = {'videos': videos}
    return render(request, 'videos/my_videos.html', context)


@login_required
def history(request):
    history_entries = VideoHistory.objects.filter(user=request.user)[:20]  # Limite à 20 entrées
    context = {'history_entries': history_entries}
    return render(request, 'videos/history.html', context)


def video_detail(request, video_id):
    video = get_object_or_404(Video, id=video_id)
    
    # Ajouter à l'historique si l'utilisateur est connecté
    if request.user.is_authenticated:
        VideoHistory.objects.update_or_create(
            user=request.user,
            video=video,
            defaults={'watched_at': timezone.now()}
        )
    
    context = {'video': video}
    return render(request, 'videos/video_detail.html', context)


def search(request):
    query = request.GET.get('q', '')
    videos = Video.objects.filter(
        Q(title__icontains=query) | Q(description__icontains=query)
    ) if query else Video.objects.none()
    
    context = {'videos': videos, 'query': query}
    return render(request, 'videos/search.html', context)

# Create your views here.
