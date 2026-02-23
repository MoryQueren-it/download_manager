from PyQt6.QtWidgets import QDialog, QVBoxLayout, QLabel, QProgressBar

class DownloadProgressDialog(QDialog):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Téléchargement en cours")
        self.setFixedSize(300, 120)

        layout = QVBoxLayout()

        self.label = QLabel("Téléchargement...")
        self.progress = QProgressBar()
        self.progress.setValue(0)

        layout.addWidget(self.label)
        layout.addWidget(self.progress)
        self.setLayout(layout)

    def update_progress(self, percent):
        self.progress.setValue(percent)
    def set_status(self, text):
        self.label.setText(text)
        