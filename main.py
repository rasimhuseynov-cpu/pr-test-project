from app.tasks import add_task, complete_task, list_tasks
from app.formatting import fmt

if __name__ == "__main__":
    add_task("Write code")
    add_task("Test code", priority="high")
    complete_task(0)
    for t in list_tasks(sort_by_priority=True):
        print(fmt(t))
