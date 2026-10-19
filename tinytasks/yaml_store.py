# Experiment: store tasks as YAML. Abandoned because it needs a third-party package.
def save(tasks, path):
    lines = []
    for t in tasks.items:
        lines.append(f"- title: {t.title}")
        lines.append(f"  done: {str(t.done).lower()}")
    with open(path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")
