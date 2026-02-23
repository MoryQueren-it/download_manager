import os
from PyQt6.QtWidgets import QToolBar, QWidget
from PyQt6.QtGui import QAction, QIcon
from PyQt6.QtCore import pyqtSignal, QSize, Qt

class MainToolBar(QToolBar):
    add_requested = pyqtSignal()
    pause_requested = pyqtSignal()
    stop_requested = pyqtSignal()
    delete_requested = pyqtSignal()

    def __init__(self, parent=None):
        super().__init__(parent)

        self.setMovable(False)
        self.setIconSize(QSize(52, 52))
        
        self.setToolButtonStyle(Qt.ToolButtonStyle.ToolButtonTextUnderIcon)

        self._setup_actions()

    def _icon(self, name):
        base_path = os.path.dirname(os.path.dirname(__file__))
        return QIcon(os.path.join(base_path, "resources", "icons", name))

    def _add_spacer(self, width = 10):
        spacer = QWidget()
        spacer.setFixedWidth(width)
        self.addWidget(spacer)

    def _setup_toolbar(self):
        self.toolbar = MainToolBar(self)
        self.addToolBar(self.toolbar)
        self.toolbar.add_requested.connect(self.open_add_url_dialog)

    def _setup_actions(self):
        self.add_action = QAction(
            self._icon("add.png"), "Ajout URL", self
        )
        self.delete_action = QAction(
            self._icon("delete.png"), "Supprimer", self
        )

        self._add_spacer(20)
        self.addAction(self.add_action)
        self._add_spacer(40)
        self.addAction(self.delete_action)

        self.add_action.triggered.connect(self.add_requested)
        self.delete_action.triggered.connect(self.delete_requested)