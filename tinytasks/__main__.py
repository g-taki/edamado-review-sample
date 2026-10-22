import sys

from . import store
from .tasks import TaskList

PATH = "tasks.json"


def main(argv):
    tasks = store.load(PATH)
    if argv[:1] == ["add"]:
        tasks.add(" ".join(argv[1:]))
        store.save(tasks, PATH)
    elif argv[:1] == ["list"]:
        for i, t in enumerate(tasks.items):
            mark = "\033[32mx\033[0m" if t.done else " "
            print(f"{i}. [{mark}] {t.title}")
    else:
        print("usage: tinytasks add TITLE | list")
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
