import pytest

from app import tasks
from app.formatting import fmt


@pytest.fixture(autouse=True)
def clear_tasks():
    tasks.tasks.clear()
    yield
    tasks.tasks.clear()


def test_add_and_complete():
    i = tasks.add_task("a")
    tasks.complete_task(i)
    assert tasks.list_tasks()[0]["done"] is True

def test_default_priority_is_medium():
    tasks.add_task("a")
    assert tasks.list_tasks()[0]["priority"] == "medium"

def test_title_is_stripped():
    tasks.add_task("  a  ")
    assert tasks.list_tasks()[0]["title"] == "a"

def test_rejects_empty_title():
    with pytest.raises(ValueError):
        tasks.add_task("  ")

@pytest.mark.parametrize("title", [None, 123])
def test_rejects_non_string_title(title):
    with pytest.raises(TypeError):
        tasks.add_task(title)

def test_rejects_bad_priority():
    with pytest.raises(ValueError):
        tasks.add_task("a", priority="urgent")

@pytest.mark.parametrize("index", [-1, 1])
def test_complete_rejects_out_of_range_index(index):
    tasks.add_task("a")
    with pytest.raises(IndexError):
        tasks.complete_task(index)

@pytest.mark.parametrize("index", [0.5, True, "0", None])
def test_complete_rejects_non_int_index(index):
    tasks.add_task("a")
    tasks.add_task("b")
    with pytest.raises(TypeError):
        tasks.complete_task(index)
    assert not any(t["done"] for t in tasks.list_tasks())

def test_sort_by_priority_full_order_and_stable():
    tasks.add_task("m1", "medium")
    tasks.add_task("l", "low")
    tasks.add_task("h", "high")
    tasks.add_task("m2", "medium")
    titles = [t["title"] for t in tasks.list_tasks(sort_by_priority=True)]
    assert titles == ["h", "m1", "m2", "l"]

@pytest.mark.parametrize("sort", [False, True])
def test_list_tasks_returns_copy(sort):
    tasks.add_task("a")
    result = tasks.list_tasks(sort_by_priority=sort)
    result[0]["done"] = True
    result[0]["title"] = "changed"
    result.clear()
    assert tasks.list_tasks() == [{"title": "a", "done": False, "priority": "medium"}]

def test_fmt_shows_priority():
    assert fmt({"title": "a", "done": True, "priority": "high"}) == "[x] (high) a"
