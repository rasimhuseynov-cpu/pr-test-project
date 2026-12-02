from app import tasks

def test_add_and_complete():
    tasks.tasks.clear()
    i = tasks.add_task("a")
    tasks.complete_task(i)
    assert tasks.list_tasks()[0]["done"] is True

import pytest

def test_rejects_empty_title():
    with pytest.raises(ValueError):
        tasks.add_task("  ")

def test_rejects_bad_priority():
    with pytest.raises(ValueError):
        tasks.add_task("a", priority="urgent")

def test_sort_by_priority():
    tasks.tasks.clear()
    tasks.add_task("l", "low"); tasks.add_task("h", "high")
    assert tasks.list_tasks(sort_by_priority=True)[0]["title"] == "h"
