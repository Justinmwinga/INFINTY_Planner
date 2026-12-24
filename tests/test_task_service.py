
import unittest
from datetime import date, timedelta

from app.models.task import Task
from app.services.task_service import TaskService


class TestTaskService(unittest.TestCase):
    """Test task operations and dashboard database queries."""

    def setUp(self):
        self.created_task_ids = []

    def tearDown(self):
        # Remove only the tasks created by these tests.
        for task_id in self.created_task_ids:
            TaskService.delete_task(task_id)

    def create_test_task(self, **kwargs):
        """Create and track a task for testing."""

        task = Task(
            title=kwargs.get("title", "Automated test task"),
            description=kwargs.get("description", ""),
            priority=kwargs.get("priority", "Medium"),
            due_date=kwargs.get("due_date"),
            completed=kwargs.get("completed", False),
        )

        task_id = TaskService.create_task(task)
        self.created_task_ids.append(task_id)

        return TaskService.get_task(task_id)

    def test_create_and_retrieve_task(self):
        task = self.create_test_task(title="Create test")

        self.assertIsNotNone(task)
        self.assertEqual(task.title, "Create test")
        self.assertEqual(task.priority, "Medium")

    def test_update_task(self):
        task = self.create_test_task(title="Original title")

        task.title = "Updated title"
        task.priority = "High"

        result = TaskService.update_task(task)
        updated_task = TaskService.get_task(task.task_id)

        self.assertTrue(result)
        self.assertEqual(updated_task.title, "Updated title")
        self.assertEqual(updated_task.priority, "High")

    def test_set_completed(self):
        task = self.create_test_task()

        result = TaskService.set_completed(
            task.task_id,
            True,
        )

        updated_task = TaskService.get_task(task.task_id)

        self.assertTrue(result)
        self.assertTrue(updated_task.completed)

    def test_delete_task(self):
        task = self.create_test_task()

        result = TaskService.delete_task(task.task_id)

        self.assertTrue(result)
        self.assertIsNone(
            TaskService.get_task(task.task_id)
        )

    def test_dashboard_statistics_and_upcoming_tasks(self):
        before = TaskService.get_dashboard_stats()

        today = date.today()

        overdue_task = self.create_test_task(
            title="Automated overdue test",
            due_date=(today - timedelta(days=1)).isoformat(),
        )

        upcoming_task = self.create_test_task(
            title="Automated upcoming test",
            due_date=(today + timedelta(days=3)).isoformat(),
        )

        after = TaskService.get_dashboard_stats()

        self.assertEqual(after["total"], before["total"] + 2)
        self.assertEqual(after["pending"], before["pending"] + 2)
        self.assertEqual(after["completed"], before["completed"])
        self.assertEqual(after["overdue"], before["overdue"] + 1)

        upcoming_tasks = TaskService.get_upcoming_tasks(
            limit=100
        )

        upcoming_ids = {
            task.task_id for task in upcoming_tasks
        }

        self.assertIn(upcoming_task.task_id, upcoming_ids)
        self.assertNotIn(overdue_task.task_id, upcoming_ids)


    def test_get_tasks_for_date_range(self):
        today = date.today()

        start_date = today.isoformat()
        end_date = (today + timedelta(days=7)).isoformat()

        first_task = self.create_test_task(
            title="Planner task one",
            due_date=start_date,
        )

        second_task = self.create_test_task(
            title="Planner task two",
            due_date=end_date,
        )

        outside_task = self.create_test_task(
            title="Outside planner range",
            due_date=(today + timedelta(days=8)).isoformat(),
        )

        tasks = TaskService.get_tasks_for_date_range(
            start_date,
            end_date,
        )

        task_ids = {task.task_id for task in tasks}

        self.assertIn(first_task.task_id, task_ids)
        self.assertIn(second_task.task_id, task_ids)
        self.assertNotIn(outside_task.task_id, task_ids)

    def test_get_tasks_for_date_range_rejects_invalid_range(self):
        today = date.today()

        start_date = (today + timedelta(days=7)).isoformat()
        end_date = today.isoformat()

        with self.assertRaises(ValueError):
            TaskService.get_tasks_for_date_range(
                start_date,
                end_date,
            )

if __name__ == "__main__":
    unittest.main()
