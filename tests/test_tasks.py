import os
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
import tasks  # noqa: E402


class TasksTest(unittest.TestCase):
    def setUp(self):
        self.path = os.path.join(tempfile.mkdtemp(), "t.txt")

    def test_add_and_list(self):
        tasks.add_task("первая", self.path)
        tasks.add_task("вторая", self.path)
        self.assertEqual(tasks.list_tasks(self.path), ["первая", "вторая"])

    def test_empty_rejected(self):
        with self.assertRaises(ValueError):
            tasks.add_task("   ", self.path)

    def test_missing_file(self):
        self.assertEqual(tasks.list_tasks(self.path), [])


if __name__ == "__main__":
    unittest.main()
