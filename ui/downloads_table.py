from PyQt6.QtWidgets import QTableView
from PyQt6.QtGui import QStandardItemModel, QStandardItem
from PyQt6.QtCore import Qt
from database.db_manager import supprimer_download

from dowload import download
from dowload.download_item import DownloadItem

class DownloadsTable(QTableView):
    def __init__(self, parent=None):
        super().__init__(parent)
        self._setup_model()

        self.setModel(self.model)
        self.setSelectionBehavior(QTableView.SelectionBehavior.SelectRows)
        self.setSelectionMode(QTableView.SelectionMode.SingleSelection)
        

    def _setup_model(self):
        self.model = QStandardItemModel(0, 7)
        self.setColumnWidth(0, 200)  # Nom
        self.setColumnWidth(1, 80)   # Taille
        self.setColumnWidth(2, 90)   # Statut
        self.setColumnWidth(3, 120)  # Temps restant
        self.setColumnWidth(4, 100)  # Vitesse
        self.setColumnWidth(5, 120)  # Date
        self.setColumnWidth(6, 50)  # Description

        self.model.setHorizontalHeaderLabels([
            "Nom du fichier",
            "Taille",
            "Statut",
            "Temps restant",
            "Vitesse",
            "Date",
            "Description"
        ])
        self.setModel(self.model)
        self.setSortingEnabled(True)
        self.horizontalHeader().setStretchLastSection(True)

    def get_selected_download(self):
        index = self.currentIndex()
        if not index.isValid():
            return None

        row = index.row()
        item = self.model.item(row, 0)
        return item.data(Qt.ItemDataRole.UserRole)

    def add_download_from_db(self, row):
        id_fichier, url, nom, type_fichier, statut = row

        download_item = DownloadItem(id_fichier,url, "")
        file_item = QStandardItem(nom)
        file_item.setData(download_item, Qt.ItemDataRole.UserRole)
        
        size_item = QStandardItem("—")
        status_item = QStandardItem(statut or "En attente")
        time_item = QStandardItem("—")
        speed_item = QStandardItem("—")
        date_item = QStandardItem("—")
        desc_item = QStandardItem(type_fichier)

        self.model.appendRow([
            file_item,
            size_item,
            status_item,
            time_item,
            speed_item,
            date_item,
            desc_item
        ])

        return download_item


    # 🔹 Supprimer un téléchargement de la table
    def remove_download(self, download):
        if not download:
            return

        # Supprimer en base
        supprimer_download(download.id_fichier)

        # Supprimer dans la table
        for row in range(self.model.rowCount()):
            item = self.model.item(row, 0)
            if item.data(Qt.ItemDataRole.UserRole) == download:
                self.model.removeRow(row)
                break