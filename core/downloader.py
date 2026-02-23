import requests
from PyQt6.QtCore import QObject, pyqtSignal


class Downloader(QObject):
    progress_changed = pyqtSignal(int)

    def download(self, url, filepath):
        with requests.get(url, stream=True) as response:
            response.raise_for_status()

            total = response.headers.get("content-length")
            total = int(total) if total else None

            downloaded = 0

            with open(filepath, "wb") as f:
                for chunk in response.iter_content(chunk_size=8192):
                    if not chunk:
                        continue
                    f.write(chunk)
                    downloaded += len(chunk)

                    if total:
                        percent = int(downloaded * 100 / total)
                        self.progress_changed.emit(min(percent, 100))
                    else:
                        self.progress_changed.emit(0)

        self.progress_changed.emit(100)
        return filepath
