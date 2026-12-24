from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QHBoxLayout,
    QLabel,
    QMainWindow,
    QStackedWidget,
    QVBoxLayout,
    QWidget,
)

from app.components.sidebar import Sidebar
from app.views.dashboard import Dashboard
from app.views.planner import PlannerView
from app.views.tasks import TasksView


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        # Main window configuration
        self.setWindowTitle("INFINTY Planner")
        self.resize(1200, 800)
        self.setMinimumSize(950, 650)

        # Create the main application layout
        self.central_widget = QWidget()
        self.setCentralWidget(self.central_widget)

        self.main_layout = QHBoxLayout(self.central_widget)
        self.main_layout.setContentsMargins(0, 0, 0, 0)
        self.main_layout.setSpacing(0)

        # Create sidebar
        self.sidebar = Sidebar()
        self.main_layout.addWidget(self.sidebar)

        # Create stacked pages
        self.pages = QStackedWidget()
        self.main_layout.addWidget(self.pages, 1)

        # Register application pages
        self.setup_pages()

        # Connect sidebar navigation
        self.sidebar.navigation_requested.connect(
            self.change_page
        )

        # Open Dashboard by default
        self.change_page("Dashboard")

    def setup_pages(self):
        """Create and register all application pages."""

        self.page_indexes = {}

        # Dashboard
        self.dashboard = Dashboard()
        self.add_page("Dashboard", self.dashboard)

        # Tasks
        self.tasks_view = TasksView()
        self.add_page("Tasks", self.tasks_view)

        # Planner
        self.planner_view = PlannerView()
        self.add_page("Planner", self.planner_view)

        # Placeholder pages for future development
        for page_name in [
            "Projects",
            "Goals",
            "Notes",
        ]:
            page = self.create_placeholder_page(page_name)
            self.add_page(page_name, page)

    def add_page(self, name, page):
        """Add a page and record its position."""
        index = self.pages.addWidget(page)
        self.page_indexes[name] = index

    def create_placeholder_page(self, page_name):
        """Create a temporary page for unfinished sections."""

        page = QWidget()
        layout = QVBoxLayout(page)

        layout.setContentsMargins(35, 30, 35, 30)
        layout.setAlignment(Qt.AlignmentFlag.AlignCenter)

        heading = QLabel(page_name)
        heading.setObjectName("page_heading")
        heading.setAlignment(Qt.AlignmentFlag.AlignCenter)

        description = QLabel(
            f"The {page_name} section is coming soon."
        )
        description.setObjectName("page_description")
        description.setAlignment(Qt.AlignmentFlag.AlignCenter)

        layout.addWidget(heading)
        layout.addWidget(description)

        return page

    def change_page(self, page_name):
        """Switch to the page requested by the sidebar."""

        if page_name not in self.page_indexes:
            return

        if page_name == "Dashboard":
            self.dashboard.refresh()

        elif page_name == "Planner":
            self.planner_view.refresh()

        page_index = self.page_indexes[page_name]
        self.pages.setCurrentIndex(page_index)