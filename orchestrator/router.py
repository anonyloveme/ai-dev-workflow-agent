"""Route subtasks to the appropriate specialized agent."""

from __future__ import annotations

from typing import Any

from agents.code_agent import generate_code
from agents.doc_agent import generate_docs
from agents.test_agent import generate_tests


def route_tasks(subtasks: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """Dispatch each subtask to the matching agent implementation."""

    results: list[dict[str, Any]] = []
    for subtask in sorted(subtasks, key=lambda item: item["priority"]):
        task_type = subtask["type"]
        description = subtask["description"]
        if task_type == "code":
            output = generate_code(description)
        elif task_type == "test":
            output = generate_tests(description)
        else:
            output = generate_docs(description)
        results.append({"type": task_type, "description": description, "output": output})
    return results
