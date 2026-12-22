from PySide6.QtCore import Qt
from PySide6.QtCore import Signal
from PySide6.QtWidgets import (
    QLabel,
    QPushButton,
    QVBoxLayout,
    QWidget,
)


class Sidebar(QWidget):
    """Application navigation sidebar."""

    navigation_requested = Signal(str)

    def __init__(self):
        super().__init__()

        self.setObjectName("sidebar")
        self.setFixedWidth(230)

        self.setup_ui()

    def setup_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(20, 25, 20, 20)
        layout.setSpacing(12)

        # Application branding
        logo = QLabel("INFINTY")
        logo.setObjectName("logo")

        subtitle = QLabel("PERSONAL PLANNER")
        subtitle.setObjectName("sidebar_subtitle")

        layout.addWidget(logo)
        layout.addWidget(subtitle)
        layout.addSpacing(30)

        # Navigation
        self.add_navigation_button(layout, "Dashboard")
        self.add_navigation_button(layout, "Tasks")
        self.add_navigation_button(layout, "Planner")
        self.add_navigation_button(layout, "Projects")
        self.add_navigation_button(layout, "Goals")
        self.add_navigation_button(layout, "Notes")

        layout.addStretch()

        footer = QLabel("Stay focused. Keep progressing.")
        footer.setObjectName("sidebar_footer")
        footer.setWordWrap(True)

        layout.addWidget(footer)

    def add_navigation_button(self, layout, page_name):
        button = QPushButton(page_name)
        button.setObjectName("navigation_button")
        button.setCursor(Qt.CursorShape.PointingHandCursor)

        button.clicked.connect(
            lambda checked=False, name=page_name:
            self.navigation_requested.emit(name)
        )

        layout.addWidget(button)
