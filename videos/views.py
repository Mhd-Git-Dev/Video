from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.db.models import Q
from django.utils import timezone
from django.http import HttpResponse, Http404, FileResponse, StreamingHttpResponse
import os
import re
from .models import Video, VideoHistory

def home(request):
    videos = Video.objects.all()[:12]  # Limite à 12 vidéos
    return render(request, 'videos/home.html', {'videos': videos})

@login_required
def my_videos(request):
    videos = Video.objects.filter(user=request.user)
    return render(request, 'videos/my_videos.html', {'videos': videos})

@login_required
def history(request):
    # Récupérer l'historique de l'utilisateur connecté
    history_entries = VideoHistory.objects.filter(user=request.user).order_by('-watched_at')
    return render(request, 'videos/history.html', {'history_entries': history_entries})

def video_detail(request, video_id):
    video = get_object_or_404(Video, id=video_id)
    
    # Enregistrer dans l'historique si l'utilisateur est connecté
    if request.user.is_authenticated:
        history_entry, created = VideoHistory.objects.get_or_create(
            user=request.user,
            video=video,
            defaults={'watched_at': timezone.now()}
        )
        if not created:
            # Mettre à jour la date si l'entrée existe déjà
            history_entry.watched_at = timezone.now()
            history_entry.save()
    
    return render(request, 'videos/video_detail.html', {'video': video})

def search(request):
    query = request.GET.get('q', '')
    videos = []
    
    if query:
        videos = Video.objects.filter(
            Q(title__icontains=query) | Q(description__icontains=query)
        )
    
    return render(request, 'videos/search.html', {'videos': videos, 'query': query})

def serve_video(request, video_id):
    """
    Serveur de streaming Django optimisé avec gestion complète des Range requests
    """
    try:
        video = get_object_or_404(Video, id=video_id)
        video_path = video.video_file.path
        
        if not os.path.exists(video_path):
            raise Http404("Fichier vidéo non trouvé")
        
        file_size = os.path.getsize(video_path)
        range_header = request.META.get('HTTP_RANGE')
        
        if range_header:
            # Range request - seeking optimisé
            range_match = re.match(r'bytes=(\d+)-(\d*)', range_header)
            if range_match:
                start = int(range_match.group(1))
                end = int(range_match.group(2)) if range_match.group(2) else file_size - 1
                
                # Ajuster les limites
                start = max(0, start)
                end = min(file_size - 1, end)
                
                if start > end:
                    return HttpResponse(status=416)
                
                # Lire le chunk demandé
                chunk_size = end - start + 1
                
                def file_generator():
                    with open(video_path, 'rb') as f:
                        f.seek(start)
                        remaining = chunk_size
                        while remaining:
                            chunk = f.read(min(8192, remaining))
                            if not chunk:
                                break
                            remaining -= len(chunk)
                            yield chunk
                
                response = StreamingHttpResponse(
                    file_generator(),
                    status=206,
                    content_type='video/mp4'
                )
                response['Content-Range'] = f'bytes {start}-{end}/{file_size}'
                response['Content-Length'] = str(chunk_size)
                response['Accept-Ranges'] = 'bytes'
                response['Cache-Control'] = 'public, max-age=3600'
                
                return response
        
        # Requête complète - streaming normal
        def file_generator():
            with open(video_path, 'rb') as f:
                while True:
                    chunk = f.read(8192)
                    if not chunk:
                        break
                    yield chunk
        
        response = StreamingHttpResponse(
            file_generator(),
            content_type='video/mp4'
        )
        response['Content-Length'] = str(file_size)
        response['Accept-Ranges'] = 'bytes'
        response['Cache-Control'] = 'public, max-age=3600'
        
        return response
        
    except Exception as e:
        print(f"Erreur dans serve_video: {e}")
        raise Http404("Erreur lors du chargement de la vidéo")