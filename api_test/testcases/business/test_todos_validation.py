import pytest


@pytest.mark.parametrize("title", ["", "x" * 101], ids=["empty", "too_long"])
def test_create_todo_invalid_title_returns_400(todo_api, title):
    r = todo_api.create_todo(title)
    assert r.status_code == 400
    assert r.json()["code"] == "INVALID_PARAM"


@pytest.mark.parametrize("priority", [0, 4], ids=["below_min", "above_max"])
def test_create_todo_invalid_priority_returns_400(todo_api, priority):
    r = todo_api.create_todo("priority 边界值", priority=priority)
    assert r.status_code == 400
    assert r.json()["code"] == "INVALID_PARAM"


@pytest.mark.parametrize(
    "params",
    [{"size": 51}, {"status": "unknown"}],
    ids=["size_over_max", "status_invalid"],
)
def test_list_todos_invalid_query_returns_400(todo_api, params):
    r = todo_api.list_todos(**params)
    assert r.status_code == 400
    assert r.json()["code"] == "INVALID_PARAM"
