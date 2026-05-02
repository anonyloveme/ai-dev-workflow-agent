"""Test generation agent backed by a mock Claude Code call."""

from __future__ import annotations

from utils.llm_client import call_llm


def generate_tests(description: str) -> str:
    """Generate unit test code for a requested task."""

    return call_llm(f"Generate tests: {description}", model="claude-code")
