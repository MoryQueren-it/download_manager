from PyQt6.QtCore import QThread, pyqtSignal
from core.downloader import Downloader
from core.yt_downloader import YouTubeDownloader
import os


def is_youtube_url(url):
    return "youtube.com" in url or "youtu.be" in url

class DownloadWorker(QThread):
    progress = pyqtSignal(int)
    finished = pyqtSignal(str)
    error = pyqtSignal(str)

    def __init__(self, url, dest_path):
        super().__init__()
        self.url = url
        self.dest_path = dest_path

    def run(self):
        try:
            if is_youtube_url(self.url):
                yt = YouTubeDownloader()
                final_path = yt.download(
                    self.url,
                    os.path.dirname(self.dest_path),
                    progress_callback=self.progress.emit
                )
                self.finished.emit(final_path)
            else:
                dl = Downloader()
                dl.progress_changed.connect(self.progress.emit)
                path = dl.download(self.url, self.dest_path)
                self.finished.emit(path)

        except Exception as e:
            self.error.emit(str(e))
