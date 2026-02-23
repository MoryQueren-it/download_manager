import os
from PyQt6.QtWidgets import (QMainWindow, QWidget, QHBoxLayout,
                             QApplication, QMessageBox)
from dowload.add_url import AjoutUrlDialog
from database.db_manager import ajouter_fichier, recuperer_tous_fichiers
from database.db_manager import mettre_a_jour_fichier
from datetime import datetime
from urllib.parse import urlparse, unquote
from ui.tool_bar import MainToolBar
from ui.downloads_table import DownloadsTable
from ui.menu_bar import MainMenuBar
from dowload.add_url import AjoutUrlDialog
from ui.progress_dialog import DownloadProgressDialog
from core.download_worker import DownloadWorker
from core.downloader import Downloader
from core.path_manager import get_download_path
from ui.progress_dialog import DownloadProgressDialog
from ui.manual_dialog import ManualDialog
from dowload.download_manager import DownloadManager


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Queren Downloader Manager (QDM V0.0.0) ")
        self.resize(800, 600)

        self.move(
            QApplication.primaryScreen().availableGeometry().center()
            - self.rect().center()
        )

        self._setup_ui()
        self.downloader = Downloader()

        self.load_downloads_from_db()

        self.menubar.add_download_action.triggered.connect(
            self.open_add_url_dialog
        )

        self.menubar.quit_action.triggered.connect(
            self.close
        )
     
        self.menubar.manual_action.triggered.connect(self.open_manual)

        self.toolbar.delete_requested.connect(self.on_delete)


    def _setup_ui(self):
        self.toolbar = MainToolBar(self)
        self.addToolBar(self.toolbar)

        self.menubar = MainMenuBar(self)
        self.setMenuBar(self.menubar)

        central = QWidget()
        layout = QHBoxLayout(central)

        self.table = DownloadsTable()

        self.manager = DownloadManager(self.table)

        layout.addWidget(self.table, 4)

        self.setCentralWidget(central)

        self.toolbar.add_requested.connect(self.open_add_url_dialog)

    def load_downloads_from_db(self):
        fichiers = recuperer_tous_fichiers()
        for row in fichiers:
            download_item = self.table.add_download_from_db(row)
            self.manager.downloads.append(download_item)

    def sanitize_filename(self, url):
        parsed_url = urlparse(url)
        filename = os.path.basename(parsed_url.path)
        filename = unquote(filename)
        filename = filename.split('?')[0]
        forbidden_chars = '<>:"/\\|?*'
        for c in forbidden_chars:
            filename = filename.replace(c, '_')
        return filename
    
    def get_file_type(self, filename):
        ext = filename.lower().split('.')[-1]
        if ext in ['mp4',
                   'mkv', 
                   'avi', 
                   'mov'
                   ]:
            return "VIDEO"
        elif ext in ['pdf', 
                     'doc', 
                     'docx', 
                     'txt'
                    ]:
            return "DOCUMENT"
        elif ext in ['mp3', 
                     'wav'
                     ]:
            return "AUDIO"
        else:
            return "AUTRE"

    def open_add_url_dialog(self):
        dialog = AjoutUrlDialog(self)
        if not dialog.exec():
            return

        url = dialog.get_url()
        if not url:
            QMessageBox.warning(self, "Erreur", "URL invalide")
            return

        print("URL saisie :", url)

        parsed_url = urlparse(url)
        filename = os.path.basename(parsed_url.path)
        filename = unquote(filename)
        filename = self.sanitize_filename(url)
        dest_path = get_download_path(filename)

        print("Chemin destination nettoyé :", dest_path)

        filename = url.split("/")[-1]
        dest_path = get_download_path(filename)

        # Pour l'instant, fichier pas encore téléchargé, taille = 0
        taille = 0
        date_ajout = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        file_id = ajouter_fichier(
            url,
            filename,
            self.get_file_type(filename),
            taille,
            date_ajout
        )

        self.table.add_download_from_db((
            file_id,
            url,
            filename,
            type_fichier := self.get_file_type(filename),
            "En cours"
        ))

        # Lancement du téléchargement
        self.worker = DownloadWorker(url, dest_path)
        self.progress_dialog = DownloadProgressDialog()
        self.worker.progress.connect(self.progress_dialog.update_progress)
        self.worker.finished.connect(lambda: self.on_download_finished(dest_path, file_id))

        self.progress_dialog.show()
        self.worker.start()



    def on_download_error(self, message):
        QMessageBox.critical(
        self,
        "Erreur de téléchargement",
        message
        )

    def on_delete(self):
        item = self.table.get_selected_download()
        if item:
            self.manager.delete(item)

    def on_download_finished(self, path, file_id):
        if not isinstance(path, str):
            print(f"Erreur : path n’est pas une string : {path}")
            return
        
        if not os.path.exists(path):
            print(f"Erreur : fichier introuvable au chemin : {path}")
            return

        taille = os.path.getsize(path)
        date_ajout = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        # Mise à jour dans la base de données
        mettre_a_jour_fichier(file_id, taille, date_ajout, "Terminé")

        self.progress_dialog.close()

    def open_manual(self):
        dialog = ManualDialog(self)
        dialog.exec()