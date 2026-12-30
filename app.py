"""Diagnose entry point. English is the default language; the Arabic toggle is in the app.

    python app.py              runs the app
    python app.py --demo       opens with the built-in sample case
"""

import sys

from PySide6.QtCore import Qt, QTimer
from PySide6.QtWidgets import QApplication

from tashkhees.ui import MainWindow


def main():
    app = QApplication(sys.argv)
    app.setApplicationName("Diagnose")
    app.setLayoutDirection(Qt.LeftToRight)

    window = MainWindow()
    args = sys.argv[1:]
    if "--demo" in args:
        window.load_demo()
    window.show()

    if "--shot" in args:
        target = args[args.index("--shot") + 1]

        def grab():
            window.grab().save(target)
            app.quit()

        QTimer.singleShot(600, grab)

    sys.exit(app.exec())


if __name__ == "__main__":
    main()
