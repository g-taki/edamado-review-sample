"""Reading and writing the task file."""
import json
from dataclasses import asdict

from .tasks import Task, TaskList


def save(tasks, path):
    data = [asdict(t) for t in tasks.items]
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)


def load(path):
    tasks = TaskList()
    try:
        with open(path, encoding="utf-8") as f:
            raw_items = json.load(f)
    except FileNotFoundError:
        return tasks
    for raw in raw_items:
        tasks.add_task(Task(**raw))
    return tasks
