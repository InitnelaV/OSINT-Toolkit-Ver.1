from PySide6.QtWidgets import (
    QMainWindow,
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QLineEdit,
    QPushButton,
    QTextEdit,
    QLabel,
    QProgressBar
)
from PySide6.QtGui import QIcon

from modules.detector import detect_type

from modules.dns_lookup import dns_lookup

from modules.email_lookup import email_lookup

from modules.ip_lookup import ip_lookup

from modules.whois_lookup import whois_lookup

from database.history import (
    save_search,
    get_history
)

from ui.workers import (
    UsernameWorker
)


class CyberToolkit(QMainWindow):

    def __init__(self):

        super().__init__()

        import os

        base_dir = os.path.dirname(
            os.path.dirname(__file__)
        )

        icon_path = os.path.join(
            base_dir,
            "Tool-Box.ico"
        )

        print(icon_path)

        self.setWindowIcon(QIcon(icon_path))
        print("Icône trouvée :", not QIcon(icon_path).isNull())

        self.setWindowTitle("OSINT Toolkit")

        self.resize(900, 600)

        central_widget = QWidget()

        self.setCentralWidget(
            central_widget
        )

        main_layout = QHBoxLayout()

        #
        # Widgets
        #

        self.search_input = QLineEdit()

        self.search_input.setPlaceholderText(
            "Email, domaine, IP ou pseudo..."
        )

        self.search_button = QPushButton(
            "Analyser"
        )

        self.history_button = QPushButton(
            "Historique"
        )

        self.cancel_button = QPushButton(
            "Annuler"
        )

        self.cancel_button.setEnabled(
            False
        )

        self.progress = QProgressBar()

        self.progress.setRange(
            0,
            0
        )

        self.progress.setTextVisible(
            False
        )

        self.progress.hide()

        self.results = QTextEdit()

        self.results.setReadOnly(
            True
        )

        #
        # Titre
        #

        title = QLabel(
            "OSINT Toolkit"
        )

        title.setStyleSheet("""
                        font-size:18px;
                        font-weight:bold;
                        color:#4FC3F7;
                    """)

        #
        # Connexions
        #

        self.search_button.clicked.connect(
            self.analyse_input
        )

        self.history_button.clicked.connect(
            self.show_history
        )

        self.cancel_button.clicked.connect(
            self.cancel_search
        )

        #
        # Panneau gauche
        #

        left_panel = QWidget()

        left_panel.setMinimumWidth(
            250
        )

        left_layout = QVBoxLayout()

        left_layout.addWidget(title)

        left_layout.addSpacing(20)

        left_layout.addWidget(
            self.search_input
        )

        left_layout.addWidget(
            self.search_button
        )

        left_layout.addWidget(
            self.history_button
        )

        left_layout.addWidget(
            self.cancel_button
        )

        left_layout.addWidget(
            self.progress
        )

        left_layout.addStretch()

        left_panel.setLayout(
            left_layout
        )

        #
        # Panneau droit
        #

        right_panel = QWidget()

        right_layout = QVBoxLayout()

        right_layout.addWidget(
            self.results
        )

        right_panel.setLayout(
            right_layout
        )

        #
        # Assemblage
        #

        main_layout.addWidget(
            left_panel,
            1
        )

        main_layout.addWidget(
            right_panel,
            3
        )

        central_widget.setLayout(
            main_layout
        )

    def analyse_input(self):

        value = (
            self.search_input
            .text()
            .strip()
        )

        if not value:
            self.results.clear()

            self.results.append(
                "Veuillez saisir une valeur."
            )

            return

        type_detected = detect_type(
            value
        )

        save_search(
            value,
            type_detected
        )

        if type_detected == "domain":

            result = dns_lookup(
                value
            )

            result += "\n\n"

            result += whois_lookup(
                value
            )

            self.results.clear()

            self.results.append(
                result
            )

        elif type_detected == "email":

            result = email_lookup(
                value
            )

            self.results.clear()

            self.results.append(
                result
            )

        elif type_detected == "ip":

            result = ip_lookup(
                value
            )

            self.results.clear()

            self.results.append(
                result
            )

        else:

            self.results.clear()

            self.results.append(
                "Recherche Maigret en cours..."
            )

            self.progress.show()

            self.cancel_button.setEnabled(
                True
            )

            self.worker = UsernameWorker(
                value
            )

            self.worker.finished.connect(
                self.display_result
            )

            self.worker.start()

    def display_result(
            self,
            result
    ):

        self.progress.hide()

        self.cancel_button.setEnabled(
            False
        )

        self.results.clear()

        self.results.append(
            result
        )

    def show_history(self):

        history = get_history()

        self.results.clear()

        self.results.append(
            "📜 HISTORIQUE DES RECHERCHES\n"
        )

        self.results.append(
            "=" * 50
        )

        for row in history:
            self.results.append(
                f"\n[{row[2].upper()}]"
            )

            self.results.append(
                row[0]
            )

            self.results.append(
                row[1]
            )

    def cancel_search(self):

        if hasattr(
                self,
                "worker"
        ):
            self.worker.requestInterruption()

            self.progress.hide()

            self.cancel_button.setEnabled(
                False
            )

            self.results.append(
                "\nRecherche annulée."
            )