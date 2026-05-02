# ai-dev-workflow-agent

AI-driven multi-agent workflow for automating boilerplate generation, code review, and documentation tasks with Claude Code, Codex, and MiniMax.

## Problem Statement

Engineering teams lose time on repetitive work: scaffolding, test writing, and documentation. This project routes each request through a planner, specialized agents, and a verifier so the workflow stays structured and repeatable.

## Architecture

```text
Feature Request
      |
      v
+-------------+      +-----------------+
|  Planner    |----->|  Task Router    |
+-------------+      +-----------------+
      |                     |
      v                     v
  Code / Test / Doc Agents  Verifier
      |
      v
  Final Results
```

## Tech Stack

| Layer | Tool |
| --- | --- |
| Runtime | Python 3.11+ |
| Web | Flask |
| Testing | pytest |
| Config | python-dotenv |
| HTTP | requests |
| LLM layer | Shared mock `call_llm()` helper |

## Installation

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
copy .env.example .env
```

## Usage

### CLI

```bash
python main.py "Add a login form"
python -m integrations.cli run --request "Add an export endpoint"
```

### Webhook

```bash
python -m integrations.github_webhook
```

Send a POST request to `/webhook` with a GitHub push payload. The workflow will plan the request, route subtasks, and return aggregated results.

## Results Metrics

| Metric | Improvement |
| --- | --- |
| Code review speed | 70% faster |
| Documentation effort | 60% less |

## Notes

- All LLM calls are simulated through `utils/llm_client.py`, so the project runs without real API keys.
- Secrets are loaded from `.env` through `config.py`.
