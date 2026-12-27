from PySide6.QtCore import (
    QThread,
    Signal
)

from modules.username_lookup import (
    username_lookup
)

class UsernameWorker(QThread):

    finished = Signal(str)

    def __init__(self, username):

        super().__init__()

        self.username = username

    def run(self):

        result = username_lookup(
            self.username
        )

        self.finished.emit(result)