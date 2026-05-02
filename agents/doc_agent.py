"""Documentation generation agent backed by a mock MiniMax call."""

from __future__ import annotations

from utils.llm_client import call_llm


def generate_docs(description: str) -> str:
    """Generate Markdown documentation for a requested task."""

    return call_llm(f"Generate docs: {description}", model="minimax")
