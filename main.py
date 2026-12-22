import sys
from pathlib import Path

from PySide6.QtWidgets import QApplication

from app.main_window import MainWindow


def main():
    app = QApplication(sys.argv)

    # Load the application stylesheet
    stylesheet = (
        Path(__file__).parent
        / "app"
        / "styles"
        / "theme.qss"
    )

    app.setStyleSheet(
        stylesheet.read_text(encoding="utf-8")
    )

    # Create and display the main window
    window = MainWindow()
    window.show()

    sys.exit(app.exec())


if __name__ == "__main__":
    main()
