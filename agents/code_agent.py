"""Code generation agent backed by a mock Codex call."""

from __future__ import annotations

from utils.llm_client import call_llm


def generate_code(description: str) -> str:
    """Generate scaffold code for a requested task."""

    return call_llm(f"Generate code: {description}", model="codex")
