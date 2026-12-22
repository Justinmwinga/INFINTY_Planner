
from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QAbstractItemView,
    QHBoxLayout,
    QHeaderView,
    QMessageBox,
    QPushButton,
    QTableWidget,
    QTableWidgetItem,
    QVBoxLayout,
    QWidget,
)

from app.components.task_dialog import TaskDialog
from app.services.task_service import TaskService


class TasksView(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)

        self.setObjectName("tasks_view")

        self.setup_ui()
        self.load_tasks()

    def setup_ui(self):
        main_layout = QVBoxLayout(self)
        main_layout.setSpacing(16)

        # Action buttons
        button_layout = QHBoxLayout()

        self.add_button = QPushButton("Add Task")
        self.edit_button = QPushButton("Edit Task")
        self.complete_button = QPushButton("Complete Task")
        self.delete_button = QPushButton("Delete Task")
        self.refresh_button = QPushButton("Refresh")

        self.add_button.clicked.connect(self.add_task)
        self.edit_button.clicked.connect(self.edit_task)
        self.complete_button.clicked.connect(self.complete_task)
        self.delete_button.clicked.connect(self.delete_task)
        self.refresh_button.clicked.connect(self.load_tasks)

        button_layout.addWidget(self.add_button)
        button_layout.addWidget(self.edit_button)
        button_layout.addWidget(self.complete_button)
        button_layout.addWidget(self.delete_button)
        button_layout.addStretch()
        button_layout.addWidget(self.refresh_button)

        main_layout.addLayout(button_layout)

        # Task table
        self.task_table = QTableWidget(0, 5)
        self.task_table.setHorizontalHeaderLabels(
            ["ID", "Task", "Priority", "Due Date", "Status"]
        )

        self.task_table.setSelectionBehavior(
            QAbstractItemView.SelectionBehavior.SelectRows
        )
        self.task_table.setSelectionMode(
            QAbstractItemView.SelectionMode.SingleSelection
        )
        self.task_table.setEditTriggers(
            QAbstractItemView.EditTrigger.NoEditTriggers
        )

        self.task_table.horizontalHeader().setSectionResizeMode(
            1, QHeaderView.ResizeMode.Stretch
        )
        self.task_table.verticalHeader().setVisible(False)

        main_layout.addWidget(self.task_table)

    def load_tasks(self):
        tasks = TaskService.get_all_tasks()

        self.task_table.setRowCount(0)

        for task in tasks:
            row = self.task_table.rowCount()
            self.task_table.insertRow(row)

            values = [
                str(task.task_id),
                task.title,
                task.priority,
                task.due_date or "No due date",
                "Completed" if task.completed else "Pending",
            ]

            for column, value in enumerate(values):
                item = QTableWidgetItem(value)

                item.setFlags(
                    item.flags()
                    & ~Qt.ItemFlag.ItemIsEditable
                )

                self.task_table.setItem(row, column, item)

    def get_selected_task_id(self):
        row = self.task_table.currentRow()

        if row < 0:
            QMessageBox.information(
                self,
                "No task selected",
                "Please select a task first.",
            )
            return None

        return int(self.task_table.item(row, 0).text())

    def add_task(self):
        dialog = TaskDialog(self)

        if dialog.exec():
            task = dialog.get_task()
            TaskService.create_task(task)
            self.load_tasks()

    def edit_task(self):
        task_id = self.get_selected_task_id()

        if task_id is None:
            return

        task = TaskService.get_task(task_id)

        if task is None:
            QMessageBox.warning(
                self,
                "Task not found",
                "The selected task could not be found.",
            )
            self.load_tasks()
            return

        dialog = TaskDialog(task, self)

        if dialog.exec():
            updated_task = dialog.get_task()
            TaskService.update_task(updated_task)
            self.load_tasks()

    def complete_task(self):
        task_id = self.get_selected_task_id()

        if task_id is None:
            return

        task = TaskService.get_task(task_id)

        if task is None:
            self.load_tasks()
            return

        TaskService.set_completed(task_id, not task.completed)
        self.load_tasks()

    def delete_task(self):
        task_id = self.get_selected_task_id()

        if task_id is None:
            return

        confirmation = QMessageBox.question(
            self,
            "Delete Task",
            "Are you sure you want to delete this task?",
            QMessageBox.StandardButton.Yes
            | QMessageBox.StandardButton.No,
        )

        if confirmation == QMessageBox.StandardButton.Yes:
            TaskService.delete_task(task_id)
            self.load_tasks()
