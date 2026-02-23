from .download_item import DownloadItem
import os

class DownloadManager:
    def __init__(self, table):
        self.downloads = []
        self.table = table

    def add_download(self, url, path):
        item = DownloadItem(url, path)
        self.downloads.append(item)
        self.table.add_download(item)

    def delete(self, item):
        item.delete_file()
        self.table.remove_download(item)
