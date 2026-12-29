# INFINTY Planner

A desktop productivity and task management application built with Python and PySide6.

INFINTY Planner aims to provide a simple, organised workspace for managing daily tasks, planning activities, tracking projects, setting goals, and keeping notes.

## Current Features

### Application Interface
- Desktop interface built with PySide6.
- Sidebar navigation.
- Dashboard.
- Modular application structure.
- Cream, sage, and dark green visual theme.

### Task Management
- Create new tasks.
- View all saved tasks.
- Edit existing tasks.
- Set task priorities:
  - Low
  - Medium
  - High
  - Urgent
- Assign due dates.
- Mark tasks as completed.
- Reopen completed tasks.
- Delete tasks with confirmation.
- Store tasks persistently using SQLite.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python 3.14 | Main programming language |
| PySide6 | Desktop graphical interface |
| SQLite | Local database |
| PyCharm | Development environment |
| Git and GitHub | Version control |

## Project Structure

```text
INFINTY_Planner/
│
├── app/
│   ├── components/
│   │   ├── sidebar.py
│   │   ├── stat_card.py
│   │   └── task_dialog.py
│   │
│   ├── database/
│   │   └── database.py
│   │
│   ├── models/
│   │   └── task.py
│   │
│   ├── services/
│   │   └── task_service.py
│   │
│   ├── styles/
│   │   └── theme.qss
│   │
│   ├── views/
│   │   ├── dashboard.py
│   │   └── tasks.py
│   │
│   └── main_window.py
│
├── data/
│   └── infinty.db
│
├── tests/
│
├── main.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Installation

Clone the repository:

```bash
git clone https://github.com/Justinmwinga/INFINTY_Planner.git
cd INFINTY_Planner
```

Create a virtual environment:

```bash
python -m venv .venv
source .venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Running the Application

From the project root:

```bash
python main.py
```

The SQLite database is initialized locally by the application.

## Development Status

| Module | Status |
|---|---|
| Development environment | Complete |
| Application shell | Complete |
| Dashboard interface | Initial implementation |
| SQLite database | Complete |
| Task model | Complete |
| Task service (CRUD) | Complete |
| Task management interface | Implemented and manually tested |
| Planner | Pending |
| Projects | Pending |
| Goals | Pending |
| Notes | Pending |

## Planned Development

1. Improve dashboard with live database statistics.
2. Develop the Planner module.
3. Develop project management.
4. Develop goal tracking.
5. Develop notes management.
6. Add application-wide search and filtering.
7. Improve user experience and interface consistency.
8. Add automated tests and package the application.

## Project Philosophy

INFINTY Planner is being developed incrementally, with an emphasis on:

- Clean and modular Python architecture.
- Local-first data storage.
- Practical productivity features.
- Maintainable and testable code.
- A consistent user experience.

---

**Project:** INFINTY Planner  
**Status:** Active Development

## License

This project is licensed under the MIT License. See [LICENSE](LICENSE).
