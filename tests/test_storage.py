import os
import tempfile
import unittest

from tinytasks import storage
from tinytasks.tasks import TaskList


class StorageTest(unittest.TestCase):
    def test_round_trip(self):
        tasks = TaskList()
        tasks.add("one")
        tasks.complete(0)
        with tempfile.TemporaryDirectory() as d:
            path = os.path.join(d, "tasks.json")
            storage.save(tasks, path)
            loaded = storage.load(path)
        self.assertEqual([(t.title, t.done) for t in loaded.items], [("one", True)])

    def test_missing_file_gives_empty_list(self):
        with tempfile.TemporaryDirectory() as d:
            loaded = storage.load(os.path.join(d, "none.json"))
        self.assertEqual(len(loaded), 0)

if __name__ == "__main__":
    unittest.main()
