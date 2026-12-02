tasks = []

def add_task(title):
    tasks.append({"title": title, "done": False})
    return len(tasks) - 1

def complete_task(index):
    tasks[index]["done"] = True

def list_tasks():
    return tasks
