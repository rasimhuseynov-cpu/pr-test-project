from app.tasks import add_task, complete_task, list_tasks
from app.helpers import fmt

if __name__ == "__main__":
    add_task("Write code")
    add_task("Test code")
    complete_task(0)
    for t in list_tasks():
        print(fmt(t))
