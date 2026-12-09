from __future__ import annotations

import re
import sqlite3
from datetime import datetime
from pathlib import Path
from typing import Any


TIME_RE = re.compile(r"^([01]?\d|2[0-3]):([0-5]\d)$")
INTERVAL_RE = re.compile(r"^(\d+)\s*([mh])$", re.IGNORECASE)
PCT_RE = re.compile(r"^(\d+(?:\.\d+)?)%?$")


def parse_natural_task(text: str) -> dict[str, Any] | None:
    """Parses plain-English scheduling / watch intents into structured task requests."""
    t = text.strip()

    # e.g. "every day at 09:00 audit SOL" or "daily at 20:30 scout"
    m = re.match(
        r"^(?:every\s+day|daily)\s+(?:at\s+)?([01]?\d|2[0-3]):([0-5]\d)\s+(?:audit\s+|report\s+)?(\S+)$",
        t,
        re.IGNORECASE,
    )
    if m:
        hhmm = f"{int(m.group(1)):02d}:{m.group(2)}"
        return {"action": "schedule", "spec": hhmm, "target": m.group(3)}

    # e.g. "every 60m audit JUP" or "every 2h scout"
    m = re.match(
        r"^every\s+(\d+\s*[mh])\s+(?:audit\s+|report\s+)?(\S+)$",
        t,
        re.IGNORECASE,
    )
    if m:
        spec = re.sub(r"\s+", "", m.group(1).lower())
        return {"action": "schedule", "spec": spec, "target": m.group(2)}

    # e.g. "watch BONK 10%" or "alert me if WIF moves 15%"
    m = re.match(
        r"^(?:watch\s+|alert\s+(?:me\s+)?(?:if\s+)?)(\S+?)(?:\s+moves?)?\s+(\d+(?:\.\d+)?)%?$",
        t,
        re.IGNORECASE,
    )
    if m:
        return {"action": "watch", "target": m.group(1), "threshold": m.group(2)}

    return None


class TaskManager:
    def __init__(self, db_path: str = "tasks.sqlite") -> None:
        self.db_path = Path(db_path)
        self._init_db()

    def _init_db(self) -> None:
        with sqlite3.connect(self.db_path) as conn:
            conn.execute(
                """
                CREATE TABLE IF NOT EXISTS dana_tasks (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    chat_id TEXT NOT NULL,
                    kind TEXT NOT NULL,
                    target TEXT NOT NULL,
                    schedule_spec TEXT NOT NULL,
                    daily_time TEXT DEFAULT '',
                    interval_min INTEGER DEFAULT 0,
                    threshold_pct REAL DEFAULT 0.0,
                    last_run_ts REAL DEFAULT 0.0,
                    last_run_date TEXT DEFAULT '',
                    last_alert_ts REAL DEFAULT 0.0,
                    last_guard TEXT DEFAULT '',
                    active INTEGER DEFAULT 1,
                    created_at TEXT NOT NULL
                )
                """
            )
            conn.commit()

    def add_schedule(self, chat_id: str | int, spec: str, target: str) -> dict[str, Any]:
        spec_clean = spec.strip()
        target_clean = target.strip().lstrip("$")
        is_scout = target_clean.lower() in {"scout", "ecosystem", "pools", "solana-pools"}
        norm_target = "scout" if is_scout else target_clean

        m_time = TIME_RE.match(spec_clean)
        m_int = INTERVAL_RE.match(spec_clean)

        if m_time:
            hhmm = f"{int(m_time.group(1)):02d}:{m_time.group(2)}"
            kind = "daily_scout" if is_scout else "daily_audit"
            daily_time = hhmm
            interval_min = 0
            norm_spec = f"daily {hhmm}"
        elif m_int:
            val = int(m_int.group(1))
            unit = m_int.group(2).lower()
            mins = val * 60 if unit == "h" else val
            mins = max(5, mins)  # Minimum 5 min to respect API rate limits
            kind = "interval_scout" if is_scout else "interval_audit"
            daily_time = ""
            interval_min = mins
            norm_spec = f"every {mins}m"
        else:
            return {
                "ok": False,
                "error": "Invalid schedule format. Use 24h time like `09:00` or interval like `60m` / `2h`.",
            }

        now_dt = datetime.now().astimezone()
        now_iso = now_dt.isoformat(timespec="seconds")
        # If daily time already passed today, wait for tomorrow (user can still click Run Now)
        init_last_date = now_dt.strftime("%Y-%m-%d") if (daily_time and now_dt.strftime("%H:%M") >= daily_time) else ""
        with sqlite3.connect(self.db_path) as conn:
            existing = conn.execute(
                "SELECT id, kind, target, schedule_spec FROM dana_tasks WHERE active = 1 AND chat_id = ? AND kind = ? AND LOWER(target) = LOWER(?) AND schedule_spec = ?",
                (str(chat_id), kind, norm_target, norm_spec),
            ).fetchone()
            if existing:
                return {"ok": True, "id": existing[0], "kind": existing[1], "target": existing[2], "schedule_spec": existing[3]}
            cur = conn.execute(
                """
                INSERT INTO dana_tasks (chat_id, kind, target, schedule_spec, daily_time, interval_min, last_run_date, created_at)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?)
                """,
                (str(chat_id), kind, norm_target, norm_spec, daily_time, interval_min, init_last_date, now_iso),
            )
            task_id = cur.lastrowid
            conn.commit()

        return {
            "ok": True,
            "id": task_id,
            "kind": kind,
            "target": norm_target,
            "schedule_spec": norm_spec,
        }

    def add_watch(
        self,
        chat_id: str | int,
        target: str,
        threshold_str: str,
        check_interval_min: int = 10,
    ) -> dict[str, Any]:
        m_pct = PCT_RE.match(threshold_str.strip())
        if not m_pct:
            return {"ok": False, "error": "Invalid threshold. Example: `/watch BONK 10%`"}
        pct = max(1.0, float(m_pct.group(1)))
        norm_target = target.strip().lstrip("$")
        norm_spec = f"move >= {pct:.1f}% or BLOCK (checks every {check_interval_min}m)"
        now_iso = datetime.now().astimezone().isoformat(timespec="seconds")

        with sqlite3.connect(self.db_path) as conn:
            existing = conn.execute(
                "SELECT id FROM dana_tasks WHERE active = 1 AND chat_id = ? AND kind = 'watch_token' AND LOWER(target) = LOWER(?)",
                (str(chat_id), norm_target),
            ).fetchone()
            if existing:
                conn.execute(
                    "UPDATE dana_tasks SET schedule_spec = ?, threshold_pct = ? WHERE id = ?",
                    (norm_spec, pct, existing[0]),
                )
                conn.commit()
                return {"ok": True, "id": existing[0], "kind": "watch_token", "target": norm_target, "threshold_pct": pct, "schedule_spec": norm_spec}
            cur = conn.execute(
                """
                INSERT INTO dana_tasks (chat_id, kind, target, schedule_spec, interval_min, threshold_pct, created_at)
                VALUES (?, 'watch_token', ?, ?, ?, ?, ?)
                """,
                (str(chat_id), norm_target, norm_spec, check_interval_min, pct, now_iso),
            )
            task_id = cur.lastrowid
            conn.commit()

        return {
            "ok": True,
            "id": task_id,
            "kind": "watch_token",
            "target": norm_target,
            "threshold_pct": pct,
            "schedule_spec": norm_spec,
        }

    @staticmethod
    def _row_to_dict(row: tuple[Any, ...]) -> dict[str, Any]:
        return {
            "id": row[0],
            "chat_id": row[1],
            "kind": row[2],
            "target": row[3],
            "schedule_spec": row[4],
            "daily_time": row[5],
            "interval_min": row[6],
            "threshold_pct": row[7],
            "last_run_ts": row[8],
            "last_run_date": row[9],
            "last_alert_ts": row[10],
            "last_guard": row[11],
            "active": bool(row[12]),
            "created_at": row[13],
        }

    def list_tasks(self, chat_id: str | int | None = None) -> list[dict[str, Any]]:
        with sqlite3.connect(self.db_path) as conn:
            if chat_id is not None:
                rows = conn.execute(
                    "SELECT * FROM dana_tasks WHERE active = 1 AND chat_id = ? ORDER BY id ASC",
                    (str(chat_id),),
                ).fetchall()
            else:
                rows = conn.execute(
                    "SELECT * FROM dana_tasks WHERE active = 1 ORDER BY id ASC"
                ).fetchall()
        return [self._row_to_dict(r) for r in rows]

    def get_task(self, task_id: int, chat_id: str | int | None = None) -> dict[str, Any] | None:
        with sqlite3.connect(self.db_path) as conn:
            if chat_id is not None:
                row = conn.execute(
                    "SELECT * FROM dana_tasks WHERE id = ? AND chat_id = ? AND active = 1",
                    (task_id, str(chat_id)),
                ).fetchone()
            else:
                row = conn.execute(
                    "SELECT * FROM dana_tasks WHERE id = ? AND active = 1",
                    (task_id,),
                ).fetchone()
        return self._row_to_dict(row) if row else None

    def cancel_task(self, chat_id: str | int, task_id: int) -> bool:
        with sqlite3.connect(self.db_path) as conn:
            cur = conn.execute(
                "UPDATE dana_tasks SET active = 0 WHERE id = ? AND chat_id = ? AND active = 1",
                (task_id, str(chat_id)),
            )
            conn.commit()
            return cur.rowcount > 0

    def get_due_tasks(self, now_local: datetime | None = None) -> list[dict[str, Any]]:
        now = now_local or datetime.now()
        now_ts = now.timestamp()
        today_str = now.strftime("%Y-%m-%d")
        hhmm_now = now.strftime("%H:%M")

        due: list[dict[str, Any]] = []
        for task in self.list_tasks():
            kind = task["kind"]
            if kind in ("daily_audit", "daily_scout"):
                if task["last_run_date"] != today_str and hhmm_now >= task["daily_time"]:
                    due.append(task)
            elif kind in ("interval_audit", "interval_scout", "watch_token"):
                wait_sec = max(60, int(task["interval_min"]) * 60)
                if (now_ts - float(task["last_run_ts"] or 0.0)) >= wait_sec:
                    due.append(task)
        return due

    def mark_ran(
        self,
        task_id: int,
        now_local: datetime | None = None,
        alerted: bool = False,
        guard: str | None = None,
    ) -> None:
        now = now_local or datetime.now()
        now_ts = now.timestamp()
        today_str = now.strftime("%Y-%m-%d")

        with sqlite3.connect(self.db_path) as conn:
            if alerted:
                conn.execute(
                    """
                    UPDATE dana_tasks
                    SET last_run_ts = ?, last_run_date = ?, last_alert_ts = ?, last_guard = COALESCE(?, last_guard)
                    WHERE id = ?
                    """,
                    (now_ts, today_str, now_ts, guard, task_id),
                )
            else:
                conn.execute(
                    """
                    UPDATE dana_tasks
                    SET last_run_ts = ?, last_run_date = ?, last_guard = COALESCE(?, last_guard)
                    WHERE id = ?
                    """,
                    (now_ts, today_str, guard, task_id),
                )
            conn.commit()
