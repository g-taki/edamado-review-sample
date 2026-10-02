import unittest

from tinytasks.tasks import TaskList


class TaskListTest(unittest.TestCase):
    def test_add_and_complete(self):
        tasks = TaskList()
        tasks.add("write the report")
        tasks.add("buy tea")
        tasks.complete(0)
        self.assertEqual(len(tasks), 2)
        self.assertEqual([t.title for t in tasks.pending()], ["buy tea"])


if __name__ == "__main__":
    unittest.main()
