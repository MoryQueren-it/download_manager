# Queren Downloader Manager (QDM)

Un gestionnaire de téléchargement vidéo YouTube avec interface PyQt6.

## Installation

### 1. Installer les dépendances Python

```bash
pip install -r requirements.txt
```

**Dépendances:**
- `PyQt6` - Interface graphique Qt
- `yt-dlp` - Téléchargement YouTube
- `requests` - Requêtes HTTP
- `imageio-ffmpeg` - Fusion vidéo/audio (inclut ffmpeg)

### 2. Lancer l'application

```bash
python main.py
```

## Fonctionnalités

- ✓ Téléchargement de vidéos YouTube
- ✓ Support des raccourcis YouTube (youtu.be)
- ✓ Support des YouTube Shorts
- ✓ Barre de progression en temps réel
- ✓ Qualité maximale (vidéo + audio)
- ✓ Téléchargement en MP4
- ✓ Gestion des téléchargements multiples
- ✓ Interface graphique intuitive

## Architecture

```
core/              - Logique métier
├── yt_downloader.py       - Téléchargement YouTube
├── download_worker.py     - Thread de téléchargement
├── downloader.py          - Downloader HTTP
└── ...

ui/                - Interface utilisateur (PyQt6)
├── main_window.py         - Fenêtre principale
├── downloads_table.py     - Tableau des téléchargements
├── progress_dialog.py     - Dialogue de progression
└── ...

database/          - Gestion de la base de données
dowload/           - Gestion des URL et des téléchargements
```

## Correction des erreurs corrigées

### Erreur: `ModuleNotFoundError: No module named 'yt_dlp'`
✓ **Résolu:** Installation de `yt-dlp`

### Erreur: `ffmpeg not installed`
✓ **Résolu:** Installation de `imageio-ffmpeg` qui inclut ffmpeg

### JavaScript runtime warning
⚠️ **Non critique:** YouTube extraction fonctionne même sans runtime JavaScript
- yt_dlp utilise l'API Android en fallback

## Problèmes connus

- Avertissement JavaScript runtime lors de l'extraction YouTube (fonctionne quand même)
- Nécessite une connexion Internet stable pour les téléchargements YouTube

## Support

Pour plus d'informations sur yt-dlp, voir: https://github.com/yt-dlp/yt-dlp
