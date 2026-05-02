"""Command-line interface for running the workflow."""

from __future__ import annotations

import argparse
import json
from typing import Sequence

from main import run_workflow


def build_parser() -> argparse.ArgumentParser:
    """Create the CLI parser and subcommands."""

    parser = argparse.ArgumentParser(prog="ai-dev-workflow-agent")
    subparsers = parser.add_subparsers(dest="command", required=True)
    run_parser = subparsers.add_parser("run", help="Run a feature request")
    run_parser.add_argument("--request", required=True, help="Feature request text")
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    """Parse CLI arguments and execute the requested command."""

    parser = build_parser()
    args = parser.parse_args(argv)
    if args.command == "run":
        results = run_workflow(args.request)
        print(json.dumps(results, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
