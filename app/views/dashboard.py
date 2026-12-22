
from PySide6.QtCore import QDate
from PySide6.QtWidgets import (
    QGridLayout,
    QLabel,
    QVBoxLayout,
    QWidget,
)

from app.components.stat_card import StatCard


class Dashboard(QWidget):
    """Main productivity dashboard."""

    def __init__(self):
        super().__init__()
        self.setup_ui()

    def setup_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(35, 30, 35, 30)
        layout.setSpacing(18)

        # Dashboard heading
        heading = QLabel("Your day at a glance")
        heading.setObjectName("page_heading")

        today = QDate.currentDate().toString(
            "dddd, d MMMM yyyy"
        )

        date_label = QLabel(today)
        date_label.setObjectName("page_description")

        layout.addWidget(heading)
        layout.addWidget(date_label)

        # Statistics section
        section_title = QLabel("YOUR OVERVIEW")
        section_title.setObjectName("section_heading")

        layout.addWidget(section_title)

        stats_layout = QGridLayout()
        stats_layout.setSpacing(15)

        stats_layout.addWidget(
            StatCard(
                "Total tasks",
                0,
                "Tasks in your workspace",
            ),
            0,
            0,
        )

        stats_layout.addWidget(
            StatCard(
                "Completed",
                0,
                "Tasks finished",
            ),
            0,
            1,
        )

        stats_layout.addWidget(
            StatCard(
                "Overdue",
                0,
                "Tasks past their deadline",
            ),
            0,
            2,
        )

        layout.addLayout(stats_layout)

        # Upcoming tasks section
        upcoming_title = QLabel("UPCOMING TASKS")
        upcoming_title.setObjectName("section_heading")

        layout.addWidget(upcoming_title)

        empty_state = QLabel(
            "No upcoming tasks yet.\n"
            "Your scheduled tasks will appear here."
        )

        empty_state.setObjectName("empty_state")
        empty_state.setMinimumHeight(120)

        layout.addWidget(empty_state)

        layout.addStretch()
