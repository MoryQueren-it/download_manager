from PyQt6.QtWidgets import (
    QDialog, QHBoxLayout, QVBoxLayout,
    QListWidget, QTextBrowser, QPushButton
)
from PyQt6.QtCore import Qt


class ManualDialog(QDialog):
    def __init__(self, parent=None):
        super().__init__(parent)

        self.setWindowTitle("Manuel d'utilisation – Downloader QDM")
        self.resize(900, 600)

        main_layout = QHBoxLayout(self)

        self.menu_list = QListWidget()
        self.menu_list.addItems([
            "Présentation générale",
            "Interface du logiciel",
            "Ajouter un téléchargement",
            "Gestion des téléchargements",
            "Menu Fichier",
            "Menu Téléchargement",
            "Menu Affichage",
            "Enregistrement / Historique",
            "Raccourcis clavier",
            "Bonnes pratiques",
            "Dépannage",
            "À propos"
        ])
        self.menu_list.setFixedWidth(260)

        self.content = QTextBrowser()
        self.content.setOpenExternalLinks(True)

        close_btn = QPushButton("Fermer")
        close_btn.clicked.connect(self.close)

        right_layout = QVBoxLayout()
        right_layout.addWidget(self.content)
        right_layout.addWidget(close_btn, alignment=Qt.AlignmentFlag.AlignRight)

        main_layout.addWidget(self.menu_list)
        main_layout.addLayout(right_layout)

        self.menu_list.currentRowChanged.connect(self.load_section)

        self.menu_list.setCurrentRow(0)

    def load_section(self, index):
        sections = [
            self.section_overview(),
            self.section_interface(),
            self.section_add_download(),
            self.section_download_management(),
            self.section_file_menu(),
            self.section_download_menu(),
            self.section_display_menu(),
            self.section_log(),
            self.section_shortcuts(),
            self.section_best_practices(),
            self.section_troubleshooting(),
            self.section_about()
        ]

        if 0 <= index < len(sections):
            self.content.setHtml(sections[index])


    def section_overview(self):
        return """
        <h1>Présentation générale</h1>
        <p><b>Downloader IDM</b> est un gestionnaire de téléchargements
        conçu pour accélérer, organiser et fiabiliser vos téléchargements.</p>

        <ul>
            <li>Téléchargement de fichiers via URL</li>
            <li>Gestion centralisée des téléchargements</li>
            <li>Interface claire et professionnelle</li>
            <li>Contrôle total par menus et raccourcis</li>
        </ul>
        """

    def section_interface(self):
        return """
        <h1>Interface du logiciel</h1>
        <p>L'interface est composée de :</p>
        <ul>
            <li><b>Barre de menu</b> (Tâches, Fichier, Téléchargement, Affichage, Aide)</li>
            <li><b>Zone principale</b> listant les téléchargements</li>
            <li><b>Barre d'état</b> indiquant l'état global</li>
        </ul>

        <p>L'application supporte plusieurs résolutions
        (1027×728, 800×600, 320×240).</p>
        """

    def section_add_download(self):
        return """
        <h1>Ajouter un téléchargement</h1>
        <p>Accessible via :</p>
        <ul>
            <li><b>Tâches → Ajouter un nouveau téléchargement</b></li>
        </ul>

        <p>Dans la fenêtre d'ajout :</p>
        <ul>
            <li>Saisissez l'URL du fichier</li>
            <li>Choisissez le dossier de destination</li>
            <li>Confirmez pour démarrer le téléchargement</li>
        </ul>
        """

    def section_download_management(self):
        return """
        <h1>Gestion des téléchargements</h1>
        <ul>
            <li>Suivi de progression en temps réel</li>
            <li>État : En cours, Terminé, Erreur</li>
            <li>Suppression individuelle ou groupée</li>
        </ul>
        """

    def section_file_menu(self):
        return """
        <h1>Menu Fichier</h1>
        <ul>
            <li><b>Supprimer</b> : supprime l'élément sélectionné</li>
            <li><b>Renommer</b> : renomme un téléchargement</li>
        </ul>
        """

    def section_download_menu(self):
        return """
        <h1>Menu Téléchargement</h1>
        <ul>
            <li>Supprimer tous les téléchargements terminés</li>
            <li>Rechercher un téléchargement spécifique</li>
        </ul>
        """

    def section_display_menu(self):
        return """
        <h1>Menu Affichage</h1>
        <ul>
            <li>Personnalisation de l'URL</li>
            <li>Options d'affichage de l'interface</li>
        </ul>
        """

    def section_log(self):
        return """
        <h1>Enregistrement / Historique</h1>
        <p>Cette section conserve :</p>
        <ul>
            <li>Historique des téléchargements</li>
            <li>Statut des fichiers</li>
            <li>Journal d'activité</li>
        </ul>
        """

    def section_shortcuts(self):
        return """
        <h1>Raccourcis clavier</h1>
        <ul>
            <li><b>Ctrl + N</b> : Nouveau téléchargement</li>
            <li><b>Ctrl + Q</b> : Quitter l'application</li>
            <li><b>Suppr</b> : Supprimer un téléchargement</li>
        </ul>
        """

    def section_best_practices(self):
        return """
        <h1>Bonnes pratiques</h1>
        <ul>
            <li>Vérifiez toujours l'URL avant de lancer</li>
            <li>Évitez de fermer l'application pendant un téléchargement</li>
            <li>Utilisez un dossier dédié pour vos fichiers</li>
        </ul>
        """

    def section_troubleshooting(self):
        return """
        <h1>Dépannage</h1>
        <ul>
            <li><b>Le téléchargement ne démarre pas</b> :
                Vérifiez la connexion Internet</li>
            <li><b>Erreur de fichier</b> :
                Vérifiez l'espace disque</li>
            <li><b>L'application ne répond plus</b> :
                Redémarrez le logiciel</li>
        </ul>
        """

    def section_about(self):
        return """
        <h1>À propos</h1>
        <p><b>Downloader IDM</b></p>
        <p>Gestionnaire de téléchargements moderne<br>
        Développé en Python & PyQt6</p>
        <p>Version : 1.0.0</p>
        """
