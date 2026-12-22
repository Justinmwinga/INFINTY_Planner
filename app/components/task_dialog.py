
from PySide6.QtCore import QDate
from PySide6.QtWidgets import (
    QCheckBox,
    QComboBox,
    QDateEdit,
    QDialog,
    QDialogButtonBox,
    QFormLayout,
    QLineEdit,
    QMessageBox,
    QTextEdit,
    QVBoxLayout,
)

from app.models.task import Task


class TaskDialog(QDialog):
    def __init__(self, task: Task | None = None, parent=None):
        super().__init__(parent)

        self.task = task

        self.setWindowTitle("Edit Task" if task else "Add Task")
        self.setMinimumWidth(400)

        # Task title
        self.title_input = QLineEdit()
        self.title_input.setPlaceholderText("Enter task title")

        # Task description
        self.description_input = QTextEdit()
        self.description_input.setPlaceholderText(
            "Add more details (optional)"
        )
        self.description_input.setFixedHeight(100)

        # Task priority
        self.priority_input = QComboBox()
        self.priority_input.addItems(
            ["Low", "Medium", "High", "Urgent"]
        )

        # Optional due date
        self.due_date_checkbox = QCheckBox("Set a due date")

        self.due_date_input = QDateEdit()
        self.due_date_input.setCalendarPopup(True)
        self.due_date_input.setDisplayFormat("dd MMM yyyy")
        self.due_date_input.setDate(QDate.currentDate())
        self.due_date_input.setEnabled(False)

        self.due_date_checkbox.toggled.connect(
            self.due_date_input.setEnabled
        )

        # Form layout
        form_layout = QFormLayout()
        form_layout.addRow("Title:", self.title_input)
        form_layout.addRow("Description:", self.description_input)
        form_layout.addRow("Priority:", self.priority_input)
        form_layout.addRow(self.due_date_checkbox)
        form_layout.addRow("Due date:", self.due_date_input)

        # Save and Cancel buttons
        self.buttons = QDialogButtonBox(
            QDialogButtonBox.StandardButton.Save
            | QDialogButtonBox.StandardButton.Cancel
        )

        self.buttons.accepted.connect(self.accept)
        self.buttons.rejected.connect(self.reject)

        # Main layout
        layout = QVBoxLayout(self)
        layout.addLayout(form_layout)
        layout.addWidget(self.buttons)

        # Populate fields when editing an existing task
        if task:
            self.title_input.setText(task.title)
            self.description_input.setPlainText(task.description)
            self.priority_input.setCurrentText(task.priority)

            if task.due_date:
                due_date = QDate.fromString(
                    task.due_date, "yyyy-MM-dd"
                )
                if due_date.isValid():
                    self.due_date_checkbox.setChecked(True)
                    self.due_date_input.setDate(due_date)

    def accept(self):
        """Validate the form before closing the dialog."""
        if not self.title_input.text().strip():
            QMessageBox.warning(
                self,
                "Missing title",
                "Please enter a task title.",
            )
            self.title_input.setFocus()
            return

        super().accept()

    def get_task(self) -> Task:
        """Convert the dialog fields into a Task object."""
        due_date = None

        if self.due_date_checkbox.isChecked():
            due_date = self.due_date_input.date().toString(
                "yyyy-MM-dd"
            )

        return Task(
            title=self.title_input.text().strip(),
            description=self.description_input.toPlainText().strip(),
            priority=self.priority_input.currentText(),
            due_date=due_date,
            completed=self.task.completed if self.task else False,
            task_id=self.task.task_id if self.task else None,
            created_at=(
                self.task.created_at
                if self.task
                else Task(title="").created_at
            ),
        )
