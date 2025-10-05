#!/usr/bin/env python3
"""
Script de démarrage du serveur de streaming
Choisit automatiquement la meilleure option disponible
"""

import os
import sys
import subprocess
import time
import requests
from pathlib import Path

def check_vlc_installed():
    """Vérifie si VLC est installé"""
    try:
        result = subprocess.run(['vlc', '--version'], 
                              capture_output=True, text=True, timeout=5)
        return result.returncode == 0
    except:
        return False

def check_nginx_installed():
    """Vérifie si Nginx est installé"""
    try:
        result = subprocess.run(['nginx', '-v'], 
                              capture_output=True, text=True, timeout=5)
        return result.returncode == 0
    except:
        return False

def start_django_streaming():
    """Démarre le serveur Django avec streaming optimisé"""
    print("🚀 Démarrage du serveur Django avec streaming optimisé...")
    
    # Vérifier que Django fonctionne
    try:
        os.system("python manage.py check")
        print("✅ Django prêt")
        
        # Démarrer le serveur Django
        print("🎬 Démarrage du serveur Django sur http://127.0.0.1:8001")
        print("📡 Streaming optimisé activé avec gestion Range requests")
        print("🔧 Teste maintenant : http://127.0.0.1:8001/video/1/")
        
        os.system("python manage.py runserver 8001")
        
    except Exception as e:
        print(f"❌ Erreur Django: {e}")

def start_vlc_streaming():
    """Démarre le serveur VLC streaming"""
    print("🎬 Démarrage du serveur VLC streaming...")
    
    if not check_vlc_installed():
        print("❌ VLC non installé. Installation recommandée :")
        print("   - Windows: https://www.videolan.org/vlc/")
        print("   - Utilisez l'option Django à la place")
        return start_django_streaming()
    
    print("✅ VLC détecté")
    print("🚀 Démarrage du serveur VLC sur http://localhost:8080")
    
    # Démarrer le serveur VLC
    os.system("python vlc-streaming-server.py")

def start_nginx_streaming():
    """Démarre Nginx avec configuration streaming"""
    print("🌐 Démarrage de Nginx avec streaming...")
    
    if not check_nginx_installed():
        print("❌ Nginx non installé. Installation recommandée :")
        print("   - Windows: https://nginx.org/en/download.html")
        print("   - Utilisez l'option Django à la place")
        return start_django_streaming()
    
    print("✅ Nginx détecté")
    print("🔧 Configuration du streaming Nginx...")
    
    # Copier la configuration
    nginx_conf = Path("nginx-streaming.conf")
    if nginx_conf.exists():
        print("📝 Configuration Nginx trouvée")
        print("🚀 Démarrage de Nginx sur le port 8080")
        print("📡 Django sur le port 8001")
        print("🔧 Teste : http://localhost:8080/video/1/")
        
        # Démarrer Nginx (nécessite des privilèges admin)
        try:
            os.system("nginx -c nginx-streaming.conf")
        except:
            print("❌ Erreur de démarrage Nginx (privilèges requis)")
            return start_django_streaming()
    else:
        print("❌ Fichier de configuration Nginx manquant")
        return start_django_streaming()

def main():
    """Fonction principale - choisit la meilleure option"""
    print("🎬 === SERVEUR DE STREAMING DÉDIÉ ===")
    print()
    
    print("🔍 Vérification des options disponibles...")
    
    # Vérifier les options
    vlc_available = check_vlc_installed()
    nginx_available = check_nginx_installed()
    
    print(f"📊 VLC disponible: {'✅' if vlc_available else '❌'}")
    print(f"📊 Nginx disponible: {'✅' if nginx_available else '❌'}")
    print(f"📊 Django: ✅ (toujours disponible)")
    print()
    
    # Choisir la meilleure option
    if nginx_available:
        print("🌐 Option recommandée: Nginx + Django")
        choice = input("Démarrer avec Nginx ? (y/n): ").lower()
        if choice == 'y':
            return start_nginx_streaming()
    
    if vlc_available:
        print("🎬 Option alternative: VLC Streaming")
        choice = input("Démarrer avec VLC ? (y/n): ").lower()
        if choice == 'y':
            return start_vlc_streaming()
    
    # Fallback vers Django
    print("🚀 Option par défaut: Django Streaming optimisé")
    return start_django_streaming()

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n🛑 Arrêt du serveur de streaming")
        sys.exit(0)
