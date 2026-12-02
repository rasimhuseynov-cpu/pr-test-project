from app import tasks

def test_add_and_complete():
    tasks.tasks.clear()
    i = tasks.add_task("a")
    tasks.complete_task(i)
    assert tasks.list_tasks()[0]["done"] is True
