import json
from dataclasses import asdict

from .tasks import Task, TaskList


def save(tasks, path):
    with open(path, "w", encoding="utf-8") as f:
        json.dump([asdict(t) for t in tasks.items], f, ensure_ascii=False, indent=2)


def load(path):
    tasks = TaskList()
    try:
        f = open(path, encoding="utf-8")
    except FileNotFoundError:
        return tasks
    with f:
        for raw in json.load(f):
            tasks._tasks.append(Task(**raw))
    return tasks
