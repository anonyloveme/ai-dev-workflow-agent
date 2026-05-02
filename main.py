"""Application entrypoint for the multi-agent workflow.

Flow:
1. Accept a feature request from the CLI or webhook layer.
2. Pass it to the planner to produce structured subtasks.
3. Route subtasks to specialized agents.
4. Print the final aggregated results to stdout.
"""

from __future__ import annotations

from typing import Any

from orchestrator.planner import plan_task
from orchestrator.router import route_tasks


def run_workflow(feature_request: str) -> list[dict[str, Any]]:
    """Run the full planning and routing workflow for a feature request."""

    subtasks = plan_task(feature_request)
    return route_tasks(subtasks)


def main() -> None:
    """Read input, execute the workflow, and print the results."""

    import argparse
    import json

    parser = argparse.ArgumentParser(description="AI Dev Workflow Agent")
    parser.add_argument("request", nargs="?", help="Feature request to process")
    args = parser.parse_args()
    feature_request = args.request or input("Enter a feature request: ").strip()
    results = run_workflow(feature_request)
    print(json.dumps(results, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
