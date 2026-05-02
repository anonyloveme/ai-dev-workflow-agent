"""Flask webhook handler for GitHub push events."""

from __future__ import annotations

from flask import Flask, jsonify, request

from main import run_workflow

app = Flask(__name__)


@app.post("/webhook")
def webhook() -> tuple[object, int]:
    """Process GitHub webhook payloads and trigger the workflow on push."""

    payload = request.get_json(silent=True) or {}
    if payload.get("hook_event") not in (None, "push") and request.headers.get("X-GitHub-Event") != "push":
        return jsonify({"status": "ignored"}), 200
    feature_request = payload.get("head_commit", {}).get("message", "Process repository push event")
    results = run_workflow(feature_request)
    return jsonify({"status": "processed", "results": results}), 200


if __name__ == "__main__":
    app.run(debug=True)
