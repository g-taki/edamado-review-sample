import csv


def to_csv(tasks, path):
    with open(path, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["title", "done", "tags"])
        for t in tasks.items:
            writer.writerow([t.title, t.done, ";".join(t.tags)])
