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

def test_rejects_non_string_title():
    with pytest.raises(ValueError):
        tasks.add_task(None)

@pytest.mark.parametrize("index", [-1, 1])
def test_complete_rejects_out_of_range_index(index):
    tasks.tasks.clear()
    tasks.add_task("a")
    with pytest.raises(IndexError):
        tasks.complete_task(index)

def test_fmt_shows_priority():
    from app.formatting import fmt
    assert fmt({"title": "a", "done": True, "priority": "high"}) == "[x] (high) a"
