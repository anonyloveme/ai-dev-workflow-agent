"""Mockable LLM client used by every agent in the workflow."""

from __future__ import annotations

from textwrap import shorten


def call_llm(prompt: str, model: str) -> str:
    """Simulate an LLM call and return deterministic mock output."""

    summary = shorten(" ".join(prompt.split()), width=120, placeholder="...")
    return f"[{model}] {summary}"
