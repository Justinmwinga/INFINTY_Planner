from PySide6.QtWidgets import (
    QFrame,
    QLabel,
    QVBoxLayout,
)


class StatCard(QFrame):
    """Reusable dashboard statistics card."""

    def __init__(self, title, value, description):
        super().__init__()

        self.setObjectName("stat_card")
        self.setFixedHeight(140)

        layout = QVBoxLayout(self)
        layout.setContentsMargins(20, 18, 20, 18)
        layout.setSpacing(8)

        title_label = QLabel(title)
        title_label.setObjectName("stat_title")

        self.value_label = QLabel(str(value))
        self.value_label.setObjectName("stat_value")

        description_label = QLabel(description)
        description_label.setObjectName("stat_description")

        layout.addWidget(title_label)
        layout.addWidget(self.value_label)
        layout.addWidget(description_label)
        layout.addStretch()

    def set_value(self, value):
        """Update the displayed statistic."""
        self.value_label.setText(str(value))
