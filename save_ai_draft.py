#!/usr/bin/env python3
"""Save the AI-generated task draft as a workflow artifact."""
import os
from pathlib import Path

number = os.environ["TASK_NUMBER"]
draft = os.environ.get("AI_RESPONSE", "").strip()
if not draft:
    raise SystemExit("The model returned an empty response.")
out = Path("task-output") / f"task-{number}"
out.mkdir(parents=True, exist_ok=True)
(out / "ai-draft.md").write_text(
    "# AI-generated task draft\n\n"
    "> Draft only. Review accuracy, rights, privacy, and scope before delivery. "
    "This is not an accepted paid order.\n\n"
    + draft + "\n",
    encoding="utf-8",
)
print(f"Saved AI draft for task #{number}")
