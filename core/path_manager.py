import os
from core.categorizer import get_category

BASE_DIR = os.path.join(os.path.expanduser("~"), "Downloads")

def get_download_path(filename):
    category = get_category(filename)
    path = os.path.join(BASE_DIR, category)
    os.makedirs(path, exist_ok=True)
    return os.path.join(path, filename)