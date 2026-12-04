# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Commands

- Run the demo: `python3 main.py`
- Run all tests: `python3 -m pytest -q`
- Run one test: `python3 -m pytest -q tests/test_tasks.py::test_add_and_complete`

Use the system `python3`: the `.venv` in the repo does not have pytest installed. There is no linter, formatter or build step configured, and no dependency file.

## Architecture

A tiny in-memory todo library (`app/`) with a demo script (`main.py`). There is no persistence and no CLI argument parsing.

- `app/tasks.py` holds all state in a module-level list, `tasks`. Each task is a plain dict: `{"title", "done", "priority"}`. Tasks are identified by their list index; `add_task` returns that index.
- `app/formatting.py` renders one task dict as a line of text; it depends only on the dict keys above.

## Behaviour contracts

These are documented in `README.md` and pinned by tests; keep the README, code and tests in step when changing them.

- Priorities are `VALID_PRIORITIES = ("low", "medium", "high")`, default `medium`. Sort order is derived from this tuple (last = highest), and the sort must stay stable so equal priorities keep insertion order.
- `list_tasks()` returns copies of the task dicts, so callers cannot mutate stored state.
- `add_task`: `TypeError` for a non-str title; `ValueError` for an empty/blank title or unknown priority; titles are stored stripped.
- `complete_task`: `TypeError` for a non-int index (`bool` is rejected explicitly); `IndexError` when out of range, including negative indexes.

## Tests

Because state is a module global, `tests/test_tasks.py` uses an autouse fixture that clears `tasks.tasks` before and after each test. New test files need the same fixture (or a shared `conftest.py`).

## Workflow

- The main branch is `main`; changes land via pull requests.
- A project subagent, `code-reviewer` (`.claude/agents/code-reviewer.md`), reviews `main...HEAD` and runs the tests. Use it before opening a PR.
