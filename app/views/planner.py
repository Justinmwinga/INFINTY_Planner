from PySide6.QtCore import QDate, Qt
from PySide6.QtWidgets import (
    QFrame,
    QHBoxLayout,
    QLabel,
    QPushButton,
    QScrollArea,
    QVBoxLayout,
    QWidget,
)

from app.components.task_dialog import TaskDialog
from app.models.task import Task
from app.services.task_service import TaskService


class PlannerView(QWidget):
    """Weekly calendar displaying tasks scheduled by due date."""

    def __init__(self, parent=None):
        super().__init__(parent)

        self.setObjectName("planner_view")

        today = QDate.currentDate()
        self.current_week_start = today.addDays(
            1 - today.dayOfWeek()
        )

        self.setup_ui()
        self.refresh()

    def setup_ui(self):
        """Create the weekly Planner interface."""

        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(25, 25, 25, 25)
        main_layout.setSpacing(15)

        # Page heading
        heading = QLabel("Weekly Planner")
        heading.setObjectName("page_heading")

        description = QLabel(
            "Organise your scheduled tasks throughout the week."
        )
        description.setObjectName("page_description")

        main_layout.addWidget(heading)
        main_layout.addWidget(description)

        # Calendar navigation
        navigation_layout = QHBoxLayout()

        self.previous_button = QPushButton("Previous")
        self.today_button = QPushButton("Today")
        self.next_button = QPushButton("Next")

        self.previous_button.clicked.connect(
            self.show_previous_week
        )
        self.today_button.clicked.connect(
            self.show_current_week
        )
        self.next_button.clicked.connect(
            self.show_next_week
        )

        self.week_label = QLabel()
        self.week_label.setAlignment(
            Qt.AlignmentFlag.AlignCenter
        )

        navigation_layout.addWidget(self.previous_button)
        navigation_layout.addWidget(self.today_button)
        navigation_layout.addWidget(self.next_button)
        navigation_layout.addStretch()
        navigation_layout.addWidget(self.week_label)

        main_layout.addLayout(navigation_layout)

        # Add task button
        self.add_task_button = QPushButton("Add Task")
        self.add_task_button.clicked.connect(self.add_task)

        main_layout.addWidget(self.add_task_button)

        # Seven-day calendar
        self.calendar_layout = QHBoxLayout()
        self.calendar_layout.setSpacing(8)

        main_layout.addLayout(self.calendar_layout, 1)

    def refresh(self):
        """Reload tasks for the currently selected week."""

        week_end = self.current_week_start.addDays(6)

        start_date = self.current_week_start.toString(
            "yyyy-MM-dd"
        )
        end_date = week_end.toString("yyyy-MM-dd")

        tasks = TaskService.get_tasks_for_date_range(
            start_date,
            end_date,
        )

        self.week_label.setText(
            f"{self.current_week_start.toString('d MMM')} "
            f"- {week_end.toString('d MMM yyyy')}"
        )

        # Remove previous calendar columns
        while self.calendar_layout.count():
            item = self.calendar_layout.takeAt(0)

            widget = item.widget()

            if widget is not None:
                widget.deleteLater()

        # Create seven calendar columns
        for day_offset in range(7):
            current_date = self.current_week_start.addDays(
                day_offset
            )

            day_tasks = [
                task
                for task in tasks
                if task.due_date == current_date.toString(
                    "yyyy-MM-dd"
                )
            ]

            day_column = self.create_day_column(
                current_date,
                day_tasks,
            )

            self.calendar_layout.addWidget(
                day_column,
                1,
            )

    def create_day_column(
        self,
        current_date: QDate,
        tasks: list[Task],
    ) -> QWidget:
        """Create one calendar column for a particular day."""

        column = QFrame()
        column.setObjectName("planner_day")

        column_layout = QVBoxLayout(column)
        column_layout.setContentsMargins(6, 8, 6, 8)
        column_layout.setSpacing(8)

        # Day heading
        day_heading = QLabel(
            current_date.toString("ddd")
        )
        day_heading.setAlignment(
            Qt.AlignmentFlag.AlignCenter
        )

        date_heading = QLabel(
            current_date.toString("d MMM")
        )
        date_heading.setAlignment(
            Qt.AlignmentFlag.AlignCenter
        )

        column_layout.addWidget(day_heading)
        column_layout.addWidget(date_heading)

        # Scrollable task area
        scroll_area = QScrollArea()
        scroll_area.setWidgetResizable(True)
        scroll_area.setFrameShape(QFrame.Shape.NoFrame)

        task_container = QWidget()
        task_layout = QVBoxLayout(task_container)
        task_layout.setContentsMargins(2, 2, 2, 2)
        task_layout.setSpacing(6)

        if not tasks:
            empty_label = QLabel("No tasks")
            empty_label.setAlignment(
                Qt.AlignmentFlag.AlignCenter
            )
            empty_label.setWordWrap(True)

            task_layout.addWidget(empty_label)

        else:
            for task in tasks:
                task_button = QPushButton(
                    f"{task.title}\n"
                    f"{task.priority}\n"
                    f"{'Completed' if task.completed else 'Pending'}"
                )

                task_button.setMinimumHeight(65)
                task_button.setMaximumWidth(180)

                task_button.setToolTip(
                    task.description or task.title
                )

                task_button.clicked.connect(
                    lambda checked=False, task_id=task.task_id:
                    self.edit_task(task_id)
                )

                task_layout.addWidget(task_button)

        task_layout.addStretch()

        scroll_area.setWidget(task_container)

        column_layout.addWidget(scroll_area, 1)

        return column

    def show_previous_week(self):
        """Display the previous calendar week."""

        self.current_week_start = (
            self.current_week_start.addDays(-7)
        )

        self.refresh()

    def show_next_week(self):
        """Display the following calendar week."""

        self.current_week_start = (
            self.current_week_start.addDays(7)
        )

        self.refresh()

    def show_current_week(self):
        """Return to the week containing today's date."""

        today = QDate.currentDate()

        self.current_week_start = today.addDays(
            1 - today.dayOfWeek()
        )

        self.refresh()

    def add_task(self):
        """Create a task from the Planner."""

        dialog = TaskDialog(parent=self)

        if dialog.exec():
            task = dialog.get_task()
            TaskService.create_task(task)

            self.refresh()

    def edit_task(self, task_id: int):
        """Open the existing task editor."""

        task = TaskService.get_task(task_id)

        if task is None:
            self.refresh()
            return

        dialog = TaskDialog(task, self)

        if dialog.exec():
            updated_task = dialog.get_task()

            TaskService.update_task(updated_task)

            self.refresh()
