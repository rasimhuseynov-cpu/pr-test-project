VALID_PRIORITIES = ("low", "medium", "high")
tasks = []

def add_task(title, priority="medium"):
    if not isinstance(title, str) or not title.strip():
        raise ValueError("title must not be empty")
    if priority not in VALID_PRIORITIES:
        raise ValueError(f"priority must be one of {VALID_PRIORITIES}")
    tasks.append({"title": title, "done": False, "priority": priority})
    return len(tasks) - 1

def complete_task(index):
    if not 0 <= index < len(tasks):
        raise IndexError(f"no task at index {index}")
    tasks[index]["done"] = True

def list_tasks(sort_by_priority=False):
    if sort_by_priority:
        order = {p: i for i, p in enumerate(reversed(VALID_PRIORITIES))}
        return sorted(tasks, key=lambda t: order[t["priority"]])
    return tasks
