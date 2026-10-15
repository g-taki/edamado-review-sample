from dataclasses import dataclass, field


@dataclass
class Task:
    title: str
    done: bool = False
    tags: list = field(default_factory=list)


class TaskList:
    def __init__(self):
        self._tasks = []

    @property
    def items(self):
        return list(self._tasks)

    def add(self, title, tags=()):
        task = Task(title, tags=list(tags))
        self._tasks.append(task)
        return task

    def add_task(self, task):
        self._tasks.append(task)
        return task

    def complete(self, index):
        self._tasks[index].done = True

    def pending(self):
        return [t for t in self._tasks if not t.done]

    def __len__(self):
        return len(self._tasks)

    def with_tag(self, tag):
        return [t for t in self._tasks if tag in t.tags]
