from PyQt6.QtWidgets import QMenuBar
from PyQt6.QtGui import QKeySequence


class MainMenuBar(QMenuBar):
    def __init__(self, parent=None):
        super().__init__(parent)
        self._create_menus()

        self.add_download_action.setShortcut(QKeySequence("Ctrl+N"))
        self.quit_action.setShortcut(QKeySequence("Ctrl+Q"))


    def _create_menus(self):
        self.task_menu = self.addMenu("Tâches")
        self.help_menu = self.addMenu("Aide")


        self.add_download_action = self.task_menu.addAction("Ajouter un nouveau téléchargement")
        self.quit_action = self.task_menu.addAction("Quitter")
        self.manual_action = self.help_menu.addAction("Manuel")
        