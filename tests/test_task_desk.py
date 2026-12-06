import tempfile
import unittest
from pathlib import Path

from task_desk import TaskDesk


class TaskDeskTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.desk = TaskDesk(Path(self.tmp.name) / "desk.sqlite3")

    def tearDown(self):
        self.desk.close()
        self.tmp.cleanup()

    def test_create_task_and_steps_persist(self):
        task_id = self.desk.add("Research a low-cost business", "Find evidence first", 1)
        step_id = self.desk.add_step(task_id, "Compare official supplier terms")
        self.desk.close()
        self.desk = TaskDesk(Path(self.tmp.name) / "desk.sqlite3")
        task = self.desk.show(task_id)
        self.assertEqual(task["title"], "Research a low-cost business")
        self.assertEqual(task["steps"][0]["id"], step_id)
        self.assertEqual(task["steps"][0]["status"], "pending")

    def test_next_task_prioritizes_in_progress_then_priority(self):
        later = self.desk.add("Lower priority", priority=5)
        first = self.desk.add("High priority", priority=1)
        self.assertEqual(self.desk.next_task()["id"], first)
        self.desk.set_status(later, "in_progress")
        self.assertEqual(self.desk.next_task()["id"], later)

    def test_invalid_priority_and_unknown_task_rejected(self):
        with self.assertRaises(ValueError):
            self.desk.add("Bad priority", priority=9)
        with self.assertRaises(ValueError):
            self.desk.set_status(999, "done")

    def test_step_completion(self):
        task_id = self.desk.add("Test")
        step_id = self.desk.add_step(task_id, "Run checks")
        self.desk.complete_step(step_id)
        self.assertEqual(self.desk.show(task_id)["steps"][0]["status"], "done")


if __name__ == "__main__":
    unittest.main()
