"""Break feature requests into prioritized subtasks."""

from __future__ import annotations

from typing import Any

from utils.llm_client import call_llm


def plan_task(feature_request: str) -> list[dict[str, Any]]:
    """Turn a feature request into structured code, test, and doc subtasks."""

    prompt = f"Create a plan for: {feature_request}"
    _ = call_llm(prompt, model="planner-llm")
    return [
        {"type": "code", "description": f"Implement {feature_request}", "priority": 1},
        {"type": "test", "description": f"Write tests for {feature_request}", "priority": 2},
        {"type": "doc", "description": f"Document {feature_request}", "priority": 3},
    ]
