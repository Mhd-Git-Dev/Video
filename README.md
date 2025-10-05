# MyTube - Lecteur Vidéo Django

Un clone de YouTube avec Django, Tailwind CSS et un lecteur vidéo personnalisé.

## 🚀 Installation

### Prérequis
- Python 3.13+
- FFmpeg (pour la compression vidéo)
- Node.js et npm (pour Tailwind CSS)

### Installation
```bash
# Cloner le projet
git clone <repo-url>
cd video

# Créer un environnement virtuel
python -m venv .venv
source .venv/bin/activate  # Linux/Mac
# ou
.venv\Scripts\activate     # Windows

# Installer les dépendances Python
pip install -r requirements.txt

# Installer les dépendances Node.js
npm install

# Compiler le CSS
npm run build:css

# Migrations Django
python manage.py makemigrations
python manage.py migrate

# Créer un superutilisateur
python manage.py createsuperuser

# Lancer le serveur
python manage.py runserver 8001
```

## 📹 Format Vidéo Recommandé

### ✅ Format qui fonctionne parfaitement
```bash
ffmpeg -f lavfi -i testsrc=duration=10:size=1280x720:rate=30 \
       -f lavfi -i sine=frequency=1000:duration=10 \
       -c:v libx264 -c:a aac -shortest \
       output.mp4
```

### 🎯 Paramètres optimaux pour vos vidéos
```bash
# Commande optimisée pour le seeking parfait
ffmpeg -i input_video.mp4 \
       -c:v libx264 -g 60 -keyint_min 60 \
       -sc_threshold 0 -movflags +faststart \
       output_optimized.mp4
```

**Paramètres expliqués :**
- `-c:v libx264` : Codec vidéo H.264 (compatible)
- `-g 60 -keyint_min 60` : Keyframes toutes les 60 frames (seeking parfait)
- `-sc_threshold 0` : Désactive la détection de scène (keyframes réguliers)
- `-movflags +faststart` : Optimise pour le streaming web

## 🧩 Streaming HLS (seeking parfait, sans plugin)

Pour un seeking instantané et robuste, le lecteur tente d'abord HLS via hls.js, puis retombe sur le MP4.

### Générer HLS pour une vidéo (ex: ID 1)

```bash
ffmpeg -y -i "media/videos/Vivi_Run_seeking_optimized.mp4" \
  -c:v libx264 -preset veryfast -crf 20 -profile:v main \
  -g 60 -keyint_min 60 -sc_threshold 0 \
  -c:a aac -b:a 128k \
  -hls_time 4 -hls_playlist_type vod \
  -hls_segment_filename "media/hls/id1/seg_%03d.ts" \
  -movflags +faststart media/hls/id1/index.m3u8
```

Ensuite, ouvrez `/video/1/`. La page utilise `\`/media/hls/id1/index.m3u8\`` si présent.

### Contrôles intégrés
- Plein écran (natif)
- Sélecteur de qualité (Auto + niveaux HLS)
- Vitesse (0.5x → 2x)
- PiP (Picture-in-Picture)
- Raccourcis: ←/→ (±5s), Espace (Play/Pause)
- Reprise de lecture par vidéo (localStorage)

## 🎮 Fonctionnalités

### Lecteur Vidéo
- ✅ **Contrôles HTML5 natifs** (play/pause, volume, plein écran)
- ✅ **Raccourcis clavier** :
  - `Flèche gauche` : -10 secondes
  - `Flèche droite` : +10 secondes
  - `Espace` : Play/Pause
- ✅ **Seeking optimisé** avec keyframes
- ✅ **Interface responsive** avec Tailwind CSS

### Pages
- 🏠 **Accueil** : Liste des vidéos
- 📁 **Mes vidéos** : Vidéos uploadées par l'utilisateur
- 📚 **Historique** : Historique de visionnage
- 🔍 **Recherche** : Recherche par titre et description

## 🛠️ Développement

### Structure du projet
```
video/
├── ytclone/           # Configuration Django
├── videos/            # App principale
│   ├── models.py      # Modèles Video et VideoHistory
│   ├── views.py       # Vues (home, video_detail, etc.)
│   └── urls.py        # URLs de l'app
├── templates/         # Templates HTML
├── static/           # Fichiers statiques
│   ├── css/          # Styles personnalisés
│   ├── js/           # JavaScript du lecteur
│   └── tailwind.css  # CSS compilé
├── media/            # Fichiers uploadés
└── assets/           # Fichiers source (Tailwind)
```

### Commandes utiles
```bash
# Compiler le CSS en mode watch
npm run watch:css

# Créer une vidéo de test
ffmpeg -f lavfi -i testsrc=duration=30:size=1280x720:rate=30 \
       -f lavfi -i sine=frequency=1000:duration=30 \
       -c:v libx264 -c:a aac -movflags +faststart \
       -preset fast -crf 23 -g 30 -keyint_min 30 \
       media/videos/test_video.mp4

# Optimiser une vidéo existante
ffmpeg -i input.mp4 -c:v libx264 -c:a aac \
       -movflags +faststart -preset fast -crf 23 \
       -g 30 -keyint_min 30 output.mp4
```

## 🐛 Résolution de problèmes

### Problème : Vidéo ne se lance pas
**Solution :** Le fichier vidéo n'est pas dans le bon format
```bash
# Recompresser avec les paramètres optimaux
ffmpeg -i problem_video.mp4 -c:v libx264 -c:a aac \
       -movflags +faststart -preset fast -crf 23 \
       -g 30 -keyint_min 30 fixed_video.mp4
```

### Problème : Seeking ne fonctionne pas
**Solution :** Ajouter des keyframes réguliers
```bash
# Ajouter -g 30 -keyint_min 30 à la compression
ffmpeg -i input.mp4 -c:v libx264 -g 30 -keyint_min 30 output.mp4
```

### Problème : Vidéo trop lourde
**Solution :** Réduire la qualité ou la résolution
```bash
# Réduire la résolution
ffmpeg -i input.mp4 -vf scale=1280:720 -c:v libx264 -crf 28 output.mp4

# Réduire la qualité
ffmpeg -i input.mp4 -c:v libx264 -crf 28 output.mp4
```

## 📝 Notes techniques

- **Format recommandé** : MP4 avec H.264/AAC
- **Résolution** : 1280x720 (720p) ou moins
- **Keyframes** : Toutes les 30 frames (1 seconde à 30fps)
- **Taille optimale** : < 100MB pour un bon streaming
- **Contrôles** : HTML5 natifs + raccourcis clavier personnalisés

## 🎯 Prochaines étapes

- [ ] Ajouter des sous-titres
- [ ] Implémenter Picture-in-Picture
- [ ] Ajouter des miniatures personnalisées
- [ ] Système de playlist
- [ ] Upload de vidéos via interface web