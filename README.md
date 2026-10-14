# edamado-review-sample

A tiny **fictional** project used only so that App Store reviewers can try
*Edamado for Git*. Nothing here is real code, company data or personal data.

See [REVIEW_SAMPLE.md](REVIEW_SAMPLE.md) for what this repository contains.

## tinytasks

A toy command-line to-do list written in Python (standard library only).

```
python -m tinytasks add "write the report"
python -m tinytasks list
```

Tasks are stored in `tasks.json` in the current directory. If the file does not
exist yet, you start with an empty list.

### Tags

Tags can be given from Python code:

```python
from tinytasks.tasks import TaskList

tasks = TaskList()
tasks.add("write the report", tags=["work"])
print(tasks.with_tag("work"))
```
