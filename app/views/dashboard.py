from PySide6.QtCore import QDate, Qt
from PySide6.QtWidgets import (
    QGridLayout,
    QLabel,
    QVBoxLayout,
    QWidget,
)

from app.components.stat_card import StatCard
from app.services.task_service import TaskService


class Dashboard(QWidget):
    """Main productivity dashboard."""

    def __init__(self):
        super().__init__()
        self.setup_ui()
        self.refresh()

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

        self.total_card = StatCard(
            "Total tasks",
            0,
            "Tasks in your workspace",
        )

        self.pending_card = StatCard(
            "Pending",
            0,
            "Tasks awaiting completion",
        )

        self.completed_card = StatCard(
            "Completed",
            0,
            "Tasks finished",
        )

        self.overdue_card = StatCard(
            "Overdue",
            0,
            "Tasks past their deadline",
        )

        stats_layout.addWidget(self.total_card, 0, 0)
        stats_layout.addWidget(self.pending_card, 0, 1)
        stats_layout.addWidget(self.completed_card, 1, 0)
        stats_layout.addWidget(self.overdue_card, 1, 1)

        layout.addLayout(stats_layout)

        # Upcoming tasks section
        upcoming_title = QLabel("UPCOMING TASKS")
        upcoming_title.setObjectName("section_heading")

        layout.addWidget(upcoming_title)

        self.upcoming_layout = QVBoxLayout()
        self.upcoming_layout.setSpacing(10)

        layout.addLayout(self.upcoming_layout)
        layout.addStretch()

    def refresh(self):
        """Refresh dashboard information from the database."""

        stats = TaskService.get_dashboard_stats()

        self.total_card.set_value(stats["total"])
        self.pending_card.set_value(stats["pending"])
        self.completed_card.set_value(stats["completed"])
        self.overdue_card.set_value(stats["overdue"])

        self.load_upcoming_tasks()

    def load_upcoming_tasks(self):
        """Display upcoming tasks from the database."""

        while self.upcoming_layout.count():
            item = self.upcoming_layout.takeAt(0)

            widget = item.widget()

            if widget is not None:
                widget.deleteLater()

        tasks = TaskService.get_upcoming_tasks()

        if not tasks:
            empty_state = QLabel(
                "No upcoming tasks yet.\n"
                "Your scheduled tasks will appear here."
            )

            empty_state.setObjectName("empty_state")
            empty_state.setMinimumHeight(120)
            empty_state.setAlignment(
                Qt.AlignmentFlag.AlignCenter
            )

            self.upcoming_layout.addWidget(empty_state)
            return

        for task in tasks:
            task_label = QLabel(
                f"{task.title}  |  "
                f"{task.due_date}  |  "
                f"{task.priority}"
            )

            task_label.setObjectName("upcoming_task")
            self.upcoming_layout.addWidget(task_label)
