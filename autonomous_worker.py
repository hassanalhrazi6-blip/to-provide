#!/usr/bin/env python3
"""Long-running cloud supervisor for the opportunity research prototype.

Runs the existing discovery and content pipeline on a repeating schedule.
This is an always-on process, not an unrestricted AI agent: it does not spend,
publish, contact customers, create accounts, or claim that leads are verified.
"""
from __future__ import annotations

import os
import signal
import subprocess
import sys
import time
import traceback
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent
INTERVAL_SECONDS = max(3600, int(os.getenv("SCAN_INTERVAL_SECONDS", "21600")))
STOP = False


def request_stop(signum, _frame):
    global STOP
    STOP = True
    print(f"[{datetime.now(timezone.utc).isoformat()}] Shutdown requested ({signum}); finishing current step.", flush=True)


def run_step(label: str, script: str) -> bool:
    print(f"\n[{datetime.now(timezone.utc).isoformat()}] START {label}", flush=True)
    result = subprocess.run(
        [sys.executable, str(ROOT / script)],
        cwd=ROOT,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        timeout=20 * 60,
        check=False,
    )
    if result.stdout:
        print(result.stdout[-24000:], flush=True)
    print(f"[{datetime.now(timezone.utc).isoformat()}] END {label} exit={result.returncode}", flush=True)
    return result.returncode == 0


def main():
    signal.signal(signal.SIGTERM, request_stop)
    signal.signal(signal.SIGINT, request_stop)
    print(
        f"Cloud opportunity worker started. Interval={INTERVAL_SECONDS}s; "
        "no paid AI key configured unless explicitly supplied by the owner.",
        flush=True,
    )
    while not STOP:
        started = time.monotonic()
        try:
            scan_ok = run_step("market/opportunity discovery", "agent.py")
            content_ok = run_step("marketing content preparation", "content_factory.py")
            queue_ok = run_step("safe task inbox", "task_inbox.py")
            status = "completed" if scan_ok and content_ok and queue_ok else "completed_with_errors"
            print(
                f"[{datetime.now(timezone.utc).isoformat()}] CYCLE {status}; "
                f"scan_ok={scan_ok}; content_ok={content_ok}. "
                "Leads are unverified and require source-level validation.",
                flush=True,
            )
        except subprocess.TimeoutExpired as exc:
            print(f"Cycle step timed out: {exc}", flush=True)
        except Exception:
            traceback.print_exc()
        elapsed = time.monotonic() - started
        wait_for = max(0, INTERVAL_SECONDS - int(elapsed))
        print(f"Sleeping {wait_for}s before next cycle.", flush=True)
        while wait_for > 0 and not STOP:
            chunk = min(wait_for, 5)
            time.sleep(chunk)
            wait_for -= chunk
    print("Cloud opportunity worker stopped cleanly.", flush=True)


if __name__ == "__main__":
    main()
