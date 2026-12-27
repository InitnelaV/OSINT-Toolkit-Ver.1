import sys

from PySide6.QtWidgets import QApplication

import qdarkstyle

from ui.main_window import CyberToolkit

from database.history import init_database


init_database()

app = QApplication(sys.argv)

app.setStyleSheet(
    qdarkstyle.load_stylesheet()
)

window = CyberToolkit()

window.show()

sys.exit(app.exec())