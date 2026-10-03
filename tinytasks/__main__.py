import sys

from . import storage
from .tasks import TaskList

PATH = "tasks.json"


def main(argv):
    tasks = storage.load(PATH)
    if argv[:1] == ["add"]:
        tasks.add(" ".join(argv[1:]))
        storage.save(tasks, PATH)
    elif argv[:1] == ["list"]:
        for i, t in enumerate(tasks.items):
            print(f"{i}. [{'x' if t.done else ' '}] {t.title}")
    else:
        print("usage: tinytasks add TITLE | list")
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
