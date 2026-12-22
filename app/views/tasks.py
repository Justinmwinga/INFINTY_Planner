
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
        main_layout.setContentsMargins(30, 25, 30, 25)
        main_layout.setSpacing(16)

        # ==============================
        # ACTION BUTTONS
        # ==============================

        button_layout = QHBoxLayout()
        button_layout.setSpacing(10)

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

        # ==============================
        # TASK TABLE
        # ==============================

        self.task_table = QTableWidget(0, 5)

        self.task_table.setHorizontalHeaderLabels(
            ["ID", "Task", "Priority", "Due Date", "Status"]
        )

        self.task_table.setAlternatingRowColors(True)
        self.task_table.setShowGrid(False)
        self.task_table.setMinimumHeight(400)

        self.task_table.setSelectionBehavior(
            QAbstractItemView.SelectionBehavior.SelectRows
        )

        self.task_table.setSelectionMode(
            QAbstractItemView.SelectionMode.SingleSelection
        )

        self.task_table.setEditTriggers(
            QAbstractItemView.EditTrigger.NoEditTriggers
        )

        # Table header configuration
        header = self.task_table.horizontalHeader()

        header.setSectionResizeMode(
            0, QHeaderView.ResizeMode.ResizeToContents
        )

        header.setSectionResizeMode(
            1, QHeaderView.ResizeMode.Stretch
        )

        header.setSectionResizeMode(
            2, QHeaderView.ResizeMode.ResizeToContents
        )

        header.setSectionResizeMode(
            3, QHeaderView.ResizeMode.ResizeToContents
        )

        header.setSectionResizeMode(
            4, QHeaderView.ResizeMode.ResizeToContents
        )

        header.setMinimumHeight(42)

        self.task_table.verticalHeader().setVisible(False)

        main_layout.addWidget(self.task_table)

    # ==============================
    # LOAD TASKS
    # ==============================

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

    # ==============================
    # SELECT TASK
    # ==============================

    def get_selected_task_id(self):
        row = self.task_table.currentRow()

        if row < 0:
            QMessageBox.information(
                self,
                "No task selected",
                "Please select a task first.",
            )
            return None

        task_item = self.task_table.item(row, 0)

        if task_item is None:
            return None

        return int(task_item.text())

    # ==============================
    # ADD TASK
    # ==============================

    def add_task(self):
        dialog = TaskDialog(parent=self)

        if dialog.exec():
            task = dialog.get_task()

            TaskService.create_task(task)

            self.load_tasks()

    # ==============================
    # EDIT TASK
    # ==============================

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

    # ==============================
    # COMPLETE / REOPEN TASK
    # ==============================

    def complete_task(self):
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

        TaskService.set_completed(
            task_id,
            not task.completed,
        )

        self.load_tasks()

    # ==============================
    # DELETE TASK
    # ==============================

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
