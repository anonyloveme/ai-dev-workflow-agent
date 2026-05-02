"""Execute generated tests in an isolated temp file with pytest."""

from __future__ import annotations

import subprocess
import sys
import tempfile
from pathlib import Path


def run_tests(test_code: str) -> dict[str, object]:
    """Write test code to a temp file and execute it with pytest."""

    with tempfile.TemporaryDirectory() as temp_dir:
        test_file = Path(temp_dir) / "test_generated.py"
        test_file.write_text(test_code, encoding="utf-8")
        completed = subprocess.run(
            [sys.executable, "-m", "pytest", str(test_file)],
            capture_output=True,
            text=True,
            check=False,
        )
    return {"passed": completed.returncode == 0, "output": completed.stdout + completed.stderr}
