"""Smoke tests for the workflow scaffold."""

from __future__ import annotations

from main import run_workflow


def test_run_workflow_returns_three_results() -> None:
    """The orchestrator should return code, test, and doc outputs."""

    results = run_workflow("add export endpoint")
    assert len(results) == 3
    assert {item["type"] for item in results} == {"code", "test", "doc"}
