import os


def get_category(filename: str) -> str:
    """
    Détermine la catégorie d'un fichier à partir de son extension
    """
    ext = os.path.splitext(filename.lower())[1]

    if ext in [".mp4", ".mkv", ".avi", ".mov", ".webm"]:
        return "videos"

    if ext in [".mp3", ".wav", ".aac", ".ogg", ".flac"]:
        return "audio"

    if ext in [".zip", ".rar", ".7z", ".tar", ".gz"]:
        return "archives"

    if ext in [".pdf", ".doc", ".docx", ".xls", ".xlsx", ".ppt", ".pptx", ".txt"]:
        return "documents"

    if ext in [".exe", ".msi", ".apk"]:
        return "programmes"

    if ext in [".jpg", ".jpeg", ".png", ".gif", ".bmp", ".webp"]:
        return "images"

    return "autres"
