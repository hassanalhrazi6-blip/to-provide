#!/usr/bin/env python3
"""File-based task queue for safe, unattended research and draft jobs.

Drop one JSON task packet into tasks/inbox/. The worker validates it, runs
only allow-listed local jobs, and moves the packet to done/ or failed/.
This is not a private web/API inbox and does not send messages or publish.
"""
from __future__ import annotations

import json
import os
import shutil
import subprocess
import sys
import time
import uuid
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent
INBOX = ROOT / "tasks" / "inbox"
DONE = ROOT / "tasks" / "done"
FAILED = ROOT / "tasks" / "failed"
LOCK = ROOT / "tasks" / ".queue.lock"
MAX_TASK_BYTES = 16_000
ALLOWED = {
    "scan_opportunities": ["agent.py"],
    "prepare_marketing_drafts": ["content_factory.py"],
    "full_research_and_drafts": ["agent.py", "content_factory.py"],
}


def now() -> str:
    return datetime.now(timezone.utc).isoformat()


def process(path: Path) -> bool:
    try:
        if path.stat().st_size > MAX_TASK_BYTES:
            raise ValueError("Task packet exceeds 16 KB.")
        packet = json.loads(path.read_text(encoding="utf-8"))
        if not isinstance(packet, dict):
            raise ValueError("Task must be a JSON object.")
        task_id = str(packet.get("id") or uuid.uuid4())
        action = str(packet.get("action", "")).strip()
        title = str(packet.get("title", "")).strip()[:160]
        if action not in ALLOWED:
            raise ValueError("Unsupported action. Allowed: " + ", ".join(ALLOWED))
        if packet.get("approved") is not True:
            raise ValueError("Task packet must include approved: true for this safe local job.")
        if any(k in packet for k in ("command", "shell", "script", "url", "recipient", "payment")):
            raise ValueError("Arbitrary commands, URLs, recipients, and payment fields are not accepted.")

        log = [
            "# Task execution record", "",
            f"- ID: {task_id}", f"- Title: {title or '(untitled)'}",
            f"- Action: {action}", f"- Started: {now()}", ""
        ]
        success = True
        for script in ALLOWED[action]:
            result = subprocess.run(
                [sys.executable, str(ROOT / script)],
                cwd=ROOT, text=True, stdout=subprocess.PIPE,
                stderr=subprocess.STDOUT, timeout=20 * 60, check=False,
            )
            log += [f"## {script} (exit {result.returncode})", "", result.stdout[-12000:], ""]
            if result.returncode:
                success = False
                break
        log += [f"- Finished: {now()}", f"- Result: {'success' if success else 'failed'}", ""]
        outdir = DONE if success else FAILED
        outdir.mkdir(parents=True, exist_ok=True)
        (outdir / f"{path.stem}.result.md").write_text("\n".join(log), encoding="utf-8")
        shutil.move(str(path), str(outdir / path.name))
        print(f"{task_id}: {'completed' if success else 'failed'}")
        return success
    except Exception as exc:
        FAILED.mkdir(parents=True, exist_ok=True)
        (FAILED / f"{path.stem}.error.txt").write_text(f"{now()}\n{type(exc).__name__}: {exc}\n", encoding="utf-8")
        shutil.move(str(path), str(FAILED / path.name))
        print(f"{path.name}: rejected/failed: {exc}")
        return False


def main() -> int:
    INBOX.mkdir(parents=True, exist_ok=True)
    DONE.mkdir(parents=True, exist_ok=True)
    FAILED.mkdir(parents=True, exist_ok=True)
    # Simple process lock prevents overlapping queue consumers.
    try:
        fd = os.open(LOCK, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600)
    except FileExistsError:
        print("Another task queue consumer holds the lock; skipping.")
        return 0
    try:
        os.write(fd, f"{os.getpid()} {now()}".encode())
        os.close(fd)
        tasks = sorted(INBOX.glob("*.json"))
        if not tasks:
            print("Task inbox empty.")
            return 0
        failures = 0
        for path in tasks[:10]:
            if not process(path):
                failures += 1
        return 1 if failures else 0
    finally:
        try:
            LOCK.unlink()
        except FileNotFoundError:
            pass


if __name__ == "__main__":
    raise SystemExit(main())
