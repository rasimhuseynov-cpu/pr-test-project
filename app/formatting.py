def fmt(task):
    mark = "x" if task["done"] else " "
    return f"[{mark}] ({task['priority']}) {task['title']}"
