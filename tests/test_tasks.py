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

    def test_with_tag(self):
        tasks = TaskList()
        tasks.add("write the report", tags=["work"])
        tasks.add("buy tea", tags=["home"])
        self.assertEqual([t.title for t in tasks.with_tag("home")], ["buy tea"])
    def test_by_priority(self):
        tasks = TaskList()
        tasks.add("low", priority=1)
        tasks.add("high", priority=5)
        tasks.add("also high", priority=5)
        self.assertEqual([t.title for t in tasks.by_priority()], ["high", "also high", "low"])

if __name__ == "__main__":
    unittest.main()
