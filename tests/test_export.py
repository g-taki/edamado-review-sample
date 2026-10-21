import csv
import os
import tempfile
import unittest

from tinytasks.export import to_csv
from tinytasks.tasks import TaskList


class ExportTest(unittest.TestCase):
    def test_csv_has_header_and_rows(self):
        tasks = TaskList()
        tasks.add("write the report", tags=["work", "urgent"])
        with tempfile.TemporaryDirectory() as d:
            path = os.path.join(d, "out.csv")
            to_csv(tasks, path)
            with open(path, newline="", encoding="utf-8") as f:
                rows = list(csv.reader(f))
        self.assertEqual(rows[0], ["title", "done", "tags"])
        # Known failing sample: the exporter writes "False", this test expects "no".
        self.assertEqual(rows[1], ["write the report", "no", "work;urgent"])


if __name__ == "__main__":
    unittest.main()
