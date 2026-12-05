#!/usr/bin/env python3
"""Offline smoke tests for task intake and draft generation."""
import json
import os
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

def run(script, env):
    subprocess.run([sys.executable, str(ROOT / script)], cwd=ROOT, env=env, check=True)

def main():
    with tempfile.TemporaryDirectory() as tmp:
        tmp_path = Path(tmp)
        event = {
            "issue": {
                "number": 987654,
                "title": "[Task] Translate a short menu",
                "body": """### Task category
Arabic-English translation

### What do you need?
Translate the sample menu into English.

### Source material
كبسة دجاج

### Desired deadline
Flexible

### Contact method (optional)
(Not provided)
"""
            }
        }
        event_path = tmp_path / "event.json"
        event_path.write_text(json.dumps(event), encoding="utf-8")
        env = os.environ.copy()
        env["GITHUB_EVENT_PATH"] = str(event_path)
        run("task_worker.py", env)

        env = os.environ.copy()
        env["TASK_NUMBER"] = "987654"
        env["TASK_TITLE"] = "[Task] Translate a short menu"
        env["TASK_BODY"] = event["issue"]["body"]
        env.pop("AI_API_KEY", None)
        run("generate_ai_draft.py", env)

        out = ROOT / "task-output" / "task-987654"
        assert (out / "task-brief.md").is_file()
        assert (out / "execution-workbench.md").is_file()
        draft = (out / "ai-draft.md").read_text(encoding="utf-8")
        assert "Offline template" in draft
        assert "no translation has been generated" in draft.lower()
        print("Offline smoke tests passed.")

if __name__ == "__main__":
    main()
