# Todo CLI

A tiny task tracker.

Run: `python main.py`

## Priorities

Tasks accept `priority`: low, medium (default) or high.

`list_tasks(sort_by_priority=True)` returns tasks with the highest priority first
(tasks with the same priority keep the order they were added). `list_tasks()`
returns copies of the tasks, so changing the list or a task in it does not change
the stored tasks.

## Validation

- `add_task` raises `TypeError` if the title is not a string, and `ValueError` for
  an empty title or an unknown priority. Titles are stored with surrounding spaces
  removed.
- `complete_task` raises `TypeError` if the index is not an int, and `IndexError`
  if it is out of range (negative indexes are not allowed).
