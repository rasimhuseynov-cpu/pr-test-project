VALID_PRIORITIES = ("low", "medium", "high")
tasks = []

def add_task(title, priority="medium"):
    if not isinstance(title, str):
        raise TypeError("title must be a str")
    if not title.strip():
        raise ValueError("title must not be empty")
    if priority not in VALID_PRIORITIES:
        raise ValueError(f"priority must be one of {VALID_PRIORITIES}")
    tasks.append({"title": title.strip(), "done": False, "priority": priority})
    return len(tasks) - 1

def complete_task(index):
    if not isinstance(index, int) or isinstance(index, bool):
        raise TypeError("index must be an int")
    if not 0 <= index < len(tasks):
        raise IndexError(f"no task at index {index}")
    tasks[index]["done"] = True

def list_tasks(sort_by_priority=False):
    """Return copies of the tasks; changing them does not change stored tasks."""
    result = [dict(t) for t in tasks]
    if sort_by_priority:
        order = {p: i for i, p in enumerate(reversed(VALID_PRIORITIES))}
        result.sort(key=lambda t: order[t["priority"]])
    return result
