import os
from PyQt6.QtCore import QObject, pyqtSignal

class DownloadItem(QObject):
    progress_changed = pyqtSignal(int)
    finished = pyqtSignal()
    error = pyqtSignal(str)

    def __init__(self, id_fichier, url, file_path):
        super().__init__()
        self.id_fichier = id_fichier
        self.url = url
        self.file_path = file_path
        self.paused = False
        self.stopped = False

    def delete_file(self):
        if self.file_path and os.path.exists(self.file_path):
            os.remove(self.file_path)
