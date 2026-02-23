import os

CATEGORIES = {
    "videos": [".mp4", ".mkv", ".avi"],
    "audio": [".mp3", ".wav"],
    "archives": [".zip", ".rar", ".7z"]
}

def get_category(filename):
    ext = os.path.splitext(filename)[1].lower()
    for category, exts in CATEGORIES.items():
        if ext in exts:
            return category
    return "others"
