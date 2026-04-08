import os
from datetime import datetime
from dowload.download_item import DownloadItem
from dowload.download_manager import DownloadManager

# dossier de téléchargement
download_path = os.path.join(os.getcwd(), "downloads")
os.makedirs(download_path, exist_ok=True)

url = "https://www.example.com/fichier_test.mp4"
nom_fichier = "fichier_test.mp4"
id_fichier = 1

# crée le DownloadItem
download_item = DownloadItem(id_fichier, url, download_path)
download_item.date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

# crée le manager sans table (test minimal)
manager = DownloadManager(None)

# ajoute le téléchargement
manager.add_download(download_item)

print("Téléchargement lancé…")
