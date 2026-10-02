from dataclasses import dataclass


@dataclass
class Task:
    title: str
    done: bool = False


class TaskList:
    def __init__(self):
        self._tasks = []

    @property
    def items(self):
        return list(self._tasks)

    def add(self, title):
        task = Task(title)
        self._tasks.append(task)
        return task

    def complete(self, index):
        self._tasks[index].done = True

    def pending(self):
        return [t for t in self._tasks if not t.done]

    def __len__(self):
        return len(self._tasks)
