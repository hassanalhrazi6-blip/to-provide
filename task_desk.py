#!/usr/bin/env python3
"""Local task desk for the Freedom System.

Uses only Python's standard library. The SQLite database is local runtime data;
never commit it or put passwords, identity documents, or payment secrets in it.
"""
from __future__ import annotations

import argparse
import json
import os
import sqlite3
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DEFAULT_DB = Path(os.getenv("TASK_DB_PATH", str(ROOT / "data" / "task_desk.sqlite3")))
STATUSES = ("inbox", "planned", "in_progress", "blocked", "done", "cancelled")


def now() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


class TaskDesk:
    def __init__(self, db_path: Path = DEFAULT_DB):
        self.db_path = Path(db_path)
        self.db_path.parent.mkdir(parents=True, exist_ok=True)
        self.db = sqlite3.connect(self.db_path)
        self.db.row_factory = sqlite3.Row
        self.db.execute("PRAGMA foreign_keys = ON")
        self._init_db()

    def _init_db(self) -> None:
        self.db.executescript("""
        CREATE TABLE IF NOT EXISTS tasks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            description TEXT NOT NULL DEFAULT '',
            status TEXT NOT NULL DEFAULT 'inbox',
            priority INTEGER NOT NULL DEFAULT 3,
            created_at TEXT NOT NULL,
            updated_at TEXT NOT NULL
        );
        CREATE TABLE IF NOT EXISTS steps (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            task_id INTEGER NOT NULL REFERENCES tasks(id) ON DELETE CASCADE,
            title TEXT NOT NULL,
            status TEXT NOT NULL DEFAULT 'pending',
            created_at TEXT NOT NULL,
            completed_at TEXT
        );
        CREATE INDEX IF NOT EXISTS idx_tasks_status_priority
            ON tasks(status, priority, created_at);
        CREATE INDEX IF NOT EXISTS idx_steps_task ON steps(task_id, id);
        """)
        self.db.commit()

    def add(self, title: str, description: str = "", priority: int = 3) -> int:
        title = title.strip()
        if not title:
            raise ValueError("Task title cannot be empty.")
        if not 1 <= priority <= 5:
            raise ValueError("Priority must be between 1 (highest) and 5 (lowest).")
        stamp = now()
        cur = self.db.execute(
            "INSERT INTO tasks(title, description, priority, created_at, updated_at) VALUES (?, ?, ?, ?, ?)",
            (title[:200], description.strip()[:8000], priority, stamp, stamp),
        )
        self.db.commit()
        return int(cur.lastrowid)

    def add_step(self, task_id: int, title: str) -> int:
        if not title.strip():
            raise ValueError("Step title cannot be empty.")
        if not self.db.execute("SELECT 1 FROM tasks WHERE id=?", (task_id,)).fetchone():
            raise ValueError(f"Task {task_id} does not exist.")
        cur = self.db.execute(
            "INSERT INTO steps(task_id, title, created_at) VALUES (?, ?, ?)",
            (task_id, title.strip()[:300], now()),
        )
        self.db.execute("UPDATE tasks SET updated_at=? WHERE id=?", (now(), task_id))
        self.db.commit()
        return int(cur.lastrowid)

    def set_status(self, task_id: int, status: str) -> None:
        if status not in STATUSES:
            raise ValueError("Invalid status. Choose: " + ", ".join(STATUSES))
        cur = self.db.execute(
            "UPDATE tasks SET status=?, updated_at=? WHERE id=?",
            (status, now(), task_id),
        )
        if cur.rowcount == 0:
            raise ValueError(f"Task {task_id} does not exist.")
        self.db.commit()

    def complete_step(self, step_id: int) -> None:
        cur = self.db.execute(
            "UPDATE steps SET status='done', completed_at=? WHERE id=?",
            (now(), step_id),
        )
        if cur.rowcount == 0:
            raise ValueError(f"Step {step_id} does not exist.")
        self.db.commit()

    def list_tasks(self, status: str | None = None) -> list[dict]:
        if status and status not in STATUSES:
            raise ValueError("Invalid status. Choose: " + ", ".join(STATUSES))
        query = "SELECT * FROM tasks"
        params: tuple = ()
        if status:
            query += " WHERE status=?"
            params = (status,)
        query += " ORDER BY CASE status WHEN 'in_progress' THEN 0 WHEN 'inbox' THEN 1 WHEN 'planned' THEN 2 WHEN 'blocked' THEN 3 ELSE 4 END, priority, created_at"
        return [dict(row) for row in self.db.execute(query, params).fetchall()]

    def show(self, task_id: int) -> dict:
        row = self.db.execute("SELECT * FROM tasks WHERE id=?", (task_id,)).fetchone()
        if not row:
            raise ValueError(f"Task {task_id} does not exist.")
        task = dict(row)
        task["steps"] = [dict(s) for s in self.db.execute(
            "SELECT * FROM steps WHERE task_id=? ORDER BY id", (task_id,)
        ).fetchall()]
        return task

    def next_task(self) -> dict | None:
        row = self.db.execute(
            "SELECT * FROM tasks WHERE status IN ('inbox','planned','in_progress') "
            "ORDER BY CASE status WHEN 'in_progress' THEN 0 WHEN 'inbox' THEN 1 ELSE 2 END, priority, created_at LIMIT 1"
        ).fetchone()
        return dict(row) if row else None

    def close(self) -> None:
        self.db.close()


def main() -> int:
    parser = argparse.ArgumentParser(description="Freedom System local task desk")
    parser.add_argument("--db", type=Path, default=DEFAULT_DB, help=argparse.SUPPRESS)
    sub = parser.add_subparsers(dest="command", required=True)

    p = sub.add_parser("add", help="Create a task")
    p.add_argument("title")
    p.add_argument("--description", default="")
    p.add_argument("--priority", type=int, default=3)

    p = sub.add_parser("step", help="Add a step to a task")
    p.add_argument("task_id", type=int)
    p.add_argument("title")

    p = sub.add_parser("status", help="Change task status")
    p.add_argument("task_id", type=int)
    p.add_argument("value", choices=STATUSES)

    p = sub.add_parser("done-step", help="Mark a step complete")
    p.add_argument("step_id", type=int)

    p = sub.add_parser("list", help="List tasks")
    p.add_argument("--status", choices=STATUSES)

    p = sub.add_parser("show", help="Show a task and its steps")
    p.add_argument("task_id", type=int)

    sub.add_parser("next", help="Show the next active task")
    args = parser.parse_args()

    desk = TaskDesk(args.db)
    try:
        if args.command == "add":
            result = {"created_task_id": desk.add(args.title, args.description, args.priority)}
        elif args.command == "step":
            result = {"created_step_id": desk.add_step(args.task_id, args.title)}
        elif args.command == "status":
            desk.set_status(args.task_id, args.value)
            result = {"task_id": args.task_id, "status": args.value}
        elif args.command == "done-step":
            desk.complete_step(args.step_id)
            result = {"completed_step_id": args.step_id}
        elif args.command == "list":
            result = {"tasks": desk.list_tasks(args.status)}
        elif args.command == "show":
            result = desk.show(args.task_id)
        else:
            result = {"next_task": desk.next_task()}
        print(json.dumps(result, ensure_ascii=False, indent=2))
    except ValueError as exc:
        parser.error(str(exc))
    finally:
        desk.close()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
