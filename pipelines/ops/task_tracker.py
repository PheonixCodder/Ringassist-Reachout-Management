#!/usr/bin/env python3
"""
Cross-Session Anti-Amnesia Task Tracker CLI (`ADR-007` & `ADR-008`).

Reads and mutates `memory/TASKS.json` (canonical machine-readable task ledger)
and deterministically renders `docs/TASKS.md` (human-readable dashboard).

Usage:
  python pipelines/ops/task_tracker.py --open
  python pipelines/ops/task_tracker.py --list [--status todo|in_progress|blocked|parked_signoff|done|dropped] [--owner agent|operator|shehriyar|external] [--engine "..."]
  python pipelines/ops/task_tracker.py --add --title "..." --engine "..." --category "..." --owner operator --priority P1 --source "..." --notes "..."
  python pipelines/ops/task_tracker.py --set-status TASK-001 done [--notes "..."] [--add-evidence "..."]
  python pipelines/ops/task_tracker.py --render
"""
import argparse
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parents[2]
TASKS_JSON_PATH = ROOT_DIR / "memory" / "TASKS.json"
TASKS_MD_PATH = ROOT_DIR / "docs" / "TASKS.md"

VALID_STATUSES = ("todo", "in_progress", "blocked", "parked_signoff", "done", "dropped")
VALID_PRIORITIES = ("P0", "P1", "P2", "P3")
VALID_OWNERS = ("agent", "operator", "shehriyar", "external")
VALID_ENGINES = (
    "Engine A — RingAssist",
    "Engine B — AI Data Licensing",
    "Shared Ops & Infrastructure",
)


def utc_now_iso() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def load_ledger() -> dict:
    if not TASKS_JSON_PATH.exists():
        raise FileNotFoundError(f"Canonical ledger not found at {TASKS_JSON_PATH}")
    data = json.loads(TASKS_JSON_PATH.read_text(encoding="utf-8"))
    validate_ledger(data)
    return data


def validate_ledger(data: dict) -> None:
    if not isinstance(data, dict) or "tasks" not in data or not isinstance(data["tasks"], list):
        raise ValueError("memory/TASKS.json must be an object containing a 'tasks' array.")
    seen_ids = set()
    for idx, t in enumerate(data["tasks"]):
        for req in ("id", "title", "engine", "category", "owner", "priority", "status", "source", "notes", "created_at", "updated_at"):
            if req not in t:
                raise ValueError(f"Task at index {idx} ({t.get('id', '?')}) missing required field '{req}'.")
        tid = t["id"]
        if tid in seen_ids:
            raise ValueError(f"Duplicate task ID '{tid}' in memory/TASKS.json.")
        seen_ids.add(tid)
        if t["status"] not in VALID_STATUSES:
            raise ValueError(f"Task {tid} has invalid status '{t['status']}'. Allowed: {VALID_STATUSES}")
        if t["priority"] not in VALID_PRIORITIES:
            raise ValueError(f"Task {tid} has invalid priority '{t['priority']}'. Allowed: {VALID_PRIORITIES}")
        if t["owner"] not in VALID_OWNERS:
            raise ValueError(f"Task {tid} has invalid owner '{t['owner']}'. Allowed: {VALID_OWNERS}")


def save_ledger(data: dict) -> None:
    validate_ledger(data)
    data["updated_at"] = utc_now_iso()
    TASKS_JSON_PATH.parent.mkdir(parents=True, exist_ok=True)
    TASKS_JSON_PATH.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def _md_escape(val: str) -> str:
    return (val or "").replace("|", "\\|").replace("\n", " ").strip()


def _format_evidence(links: list) -> str:
    if not links:
        return "—"
    parts = []
    for link in links:
        link_str = str(link).strip()
        if link_str.startswith("http://") or link_str.startswith("https://"):
            label = link_str.split("//", 1)[1].split("/")[0]
            parts.append(f"[{label}]({link_str})")
        else:
            norm = link_str.replace("\\", "/").lstrip("/")
            base = Path(norm).name or norm
            abs_uri = f"file:///C:/Users/ubaid/OneDrive/Desktop/ringassist/{norm}"
            parts.append(f"[{base}]({abs_uri})")
    return ", ".join(parts)


def render_markdown(data: dict) -> str:
    tasks = data["tasks"]
    counts = {s: sum(1 for t in tasks if t["status"] == s) for s in VALID_STATUSES}
    active_open = counts["todo"] + counts["in_progress"] + counts["blocked"]

    lines = [
        "# TASKS.md — RingAssist Master Cross-Session Task Board",
        "",
        "> **AUTO-GENERATED FROM [`memory/TASKS.json`](file:///C:/Users/ubaid/OneDrive/Desktop/ringassist/memory/TASKS.json) VIA [`pipelines/ops/task_tracker.py`](file:///C:/Users/ubaid/OneDrive/Desktop/ringassist/pipelines/ops/task_tracker.py) (`ADR-007` & `ADR-008`).**",
        "> Do not hand-edit this file directly — run `python pipelines/ops/task_tracker.py --set-status ...` or edit `memory/TASKS.json` and run `python pipelines/ops/task_tracker.py --render`.",
        f"> **Last Synchronized (UTC):** `{data.get('updated_at', utc_now_iso())}`",
        "",
        "## Executive Summary Counts",
        "",
        "| Bucket | Status Codes | Count | Operational Rule |",
        "| :--- | :--- | :---: | :--- |",
        f"| **Open Actionable** | `todo` (`{counts['todo']}`), `in_progress` (`{counts['in_progress']}`), `blocked` (`{counts['blocked']}`) | **`{active_open}`** | Inspect at Session Boot (`--open`); execute when owned by `agent` or surface cleanly when owned by `operator`. |",
        f"| **Parked — Awaiting External / Legal Signoff** | `parked_signoff` | **`{counts['parked_signoff']}`** | **DO NOT** sign, click, or nudge without explicit operator instruction (e.g., `8` pending buyer NDAs). |",
        f"| **Completed & Verified** | `done` | **`{counts['done']}`** | **NEVER** re-ask or list under pending work. |",
        f"| **Permanently Dropped / Excluded (`ADR-008`)** | `dropped` | **`{counts['dropped']}`** | **NEVER** execute, draft, or re-propose in any future session. |",
        f"| **Total Tracked Tasks** | All statuses | **`{len(tasks)}`** | Zero-amnesia cross-session ledger. |",
        "",
        "---",
        "",
    ]

    sections = [
        (
            "1. Open Actionable Tasks (`todo`, `in_progress`, `blocked`)",
            [t for t in tasks if t["status"] in ("in_progress", "todo", "blocked")],
            "No open actionable tasks remaining.",
        ),
        (
            "2. Parked — Awaiting Legal / Director Signoff (`parked_signoff`)",
            [t for t in tasks if t["status"] == "parked_signoff"],
            "No items currently parked for signoff.",
        ),
        (
            "3. Permanently Dropped / Excluded Tasks (`dropped` — `ADR-008` LOCKED)",
            [t for t in tasks if t["status"] == "dropped"],
            "No dropped tasks recorded.",
        ),
        (
            "4. Completed & Verified Tasks (`done`)",
            [t for t in tasks if t["status"] == "done"],
            "No completed tasks recorded yet.",
        ),
    ]

    prio_rank = {"P0": 0, "P1": 1, "P2": 2, "P3": 3}

    for heading, items, empty_msg in sections:
        lines.append(f"## {heading}")
        lines.append("")
        if not items:
            lines.append(f"*{empty_msg}*")
            lines.append("")
            continue
        sorted_items = sorted(items, key=lambda x: (prio_rank.get(x["priority"], 9), x["id"]))
        lines.append("| ID | Priority | Status | Owner | Engine | Task | Due | Notes / Resolution | Evidence |")
        lines.append("| :--- | :---: | :---: | :---: | :--- | :--- | :--- | :--- | :--- |")
        for t in sorted_items:
            due = _md_escape(t.get("due") or "—")
            ev = _format_evidence(t.get("evidence_links") or [])
            lines.append(
                f"| `{t['id']}` | **{t['priority']}** | `{t['status']}` | `{t['owner']}` | "
                f"{_md_escape(t['engine'])} | **{_md_escape(t['title'])}** | {due} | "
                f"{_md_escape(t['notes'])} | {ev} |"
            )
        lines.append("")

    return "\n".join(lines).rstrip() + "\n"


def write_rendered_markdown(data: dict) -> None:
    TASKS_MD_PATH.parent.mkdir(parents=True, exist_ok=True)
    TASKS_MD_PATH.write_text(render_markdown(data), encoding="utf-8")


def next_task_id(tasks: list) -> str:
    max_num = 0
    for t in tasks:
        tid = t.get("id", "")
        if tid.startswith("TASK-"):
            try:
                max_num = max(max_num, int(tid.split("-", 1)[1]))
            except ValueError:
                pass
    return f"TASK-{max_num + 1:03d}"


def cmd_open(data: dict) -> None:
    tasks = data["tasks"]
    open_items = [t for t in tasks if t["status"] in ("in_progress", "todo", "blocked")]
    parked = [t for t in tasks if t["status"] == "parked_signoff"]
    dropped = [t for t in tasks if t["status"] == "dropped"]
    done = [t for t in tasks if t["status"] == "done"]

    summary = {
        "updated_at": data.get("updated_at"),
        "counts": {
            "open_actionable": len(open_items),
            "parked_signoff": len(parked),
            "done": len(done),
            "dropped_never_repropose": len(dropped),
            "total": len(tasks),
        },
        "open_tasks": open_items,
        "parked_signoff_summary": [{"id": t["id"], "title": t["title"], "owner": t["owner"], "notes": t["notes"]} for t in parked],
        "dropped_do_not_touch": [{"id": t["id"], "title": t["title"], "notes": t["notes"]} for t in dropped],
    }
    print(json.dumps(summary, indent=2, ensure_ascii=False))


def cmd_list(data: dict, status_filter: str | None, owner_filter: str | None, engine_filter: str | None) -> None:
    items = data["tasks"]
    if status_filter:
        items = [t for t in items if t["status"] == status_filter]
    if owner_filter:
        items = [t for t in items if t["owner"] == owner_filter]
    if engine_filter:
        items = [t for t in items if engine_filter.lower() in t["engine"].lower()]
    print(json.dumps({"matched": len(items), "tasks": items}, indent=2, ensure_ascii=False))


def main() -> None:
    parser = argparse.ArgumentParser(description="RingAssist Cross-Session Anti-Amnesia Task Tracker CLI")
    parser.add_argument("--open", action="store_true", help="Print open actionable tasks + parked/dropped guardrails")
    parser.add_argument("--list", action="store_true", help="List tasks with optional filters")
    parser.add_argument("--render", action="store_true", help="Validate memory/TASKS.json and render docs/TASKS.md")
    parser.add_argument("--add", action="store_true", help="Add a new task to memory/TASKS.json and re-render docs/TASKS.md")
    parser.add_argument("--set-status", nargs=2, metavar=("TASK_ID", "NEW_STATUS"), help="Update status of TASK_ID and re-render")

    parser.add_argument("--status", choices=VALID_STATUSES, help="Filter by status (for --list) or initial status (for --add)")
    parser.add_argument("--owner", choices=VALID_OWNERS, help="Filter by owner (for --list) or task owner (for --add)")
    parser.add_argument("--engine", help="Filter by engine substring (for --list) or engine name (for --add)")
    parser.add_argument("--title", help="Task title (for --add)")
    parser.add_argument("--category", default="General Ops", help="Task category (for --add)")
    parser.add_argument("--priority", choices=VALID_PRIORITIES, default="P1", help="Priority P0..P3 (for --add)")
    parser.add_argument("--due", default=None, help="Optional due date/time string")
    parser.add_argument("--source", default="CLI Session", help="Provenance / source of task (for --add)")
    parser.add_argument("--notes", default=None, help="Notes (required for --add; optional update for --set-status)")
    parser.add_argument("--add-evidence", action="append", default=[], help="Append evidence path/URL (repeatable)")

    args = parser.parse_args()
    data = load_ledger()

    if args.add:
        if not args.title or not args.engine or not args.owner or args.notes is None:
            parser.error("--add requires --title, --engine, --owner, and --notes.")
        now = utc_now_iso()
        new_task = {
            "id": next_task_id(data["tasks"]),
            "title": args.title.strip(),
            "engine": args.engine.strip(),
            "category": args.category.strip(),
            "owner": args.owner,
            "priority": args.priority,
            "status": args.status or "todo",
            "due": args.due,
            "source": args.source.strip(),
            "notes": args.notes.strip(),
            "evidence_links": list(args.add_evidence),
            "created_at": now,
            "updated_at": now,
        }
        data["tasks"].append(new_task)
        save_ledger(data)
        write_rendered_markdown(data)
        print(json.dumps({"added": new_task, "rendered": str(TASKS_MD_PATH)}, indent=2, ensure_ascii=False))
        return

    if args.set_status:
        tid, new_status = args.set_status
        if new_status not in VALID_STATUSES:
            parser.error(f"Invalid status '{new_status}'. Choose from: {VALID_STATUSES}")
        matched = None
        for t in data["tasks"]:
            if t["id"] == tid:
                matched = t
                break
        if not matched:
            print(f"ERROR: Task ID '{tid}' not found in {TASKS_JSON_PATH}", file=sys.stderr)
            sys.exit(1)
        matched["status"] = new_status
        if args.notes is not None:
            matched["notes"] = args.notes.strip()
        if args.due is not None:
            matched["due"] = args.due
        if args.add_evidence:
            existing = matched.get("evidence_links") or []
            for ev in args.add_evidence:
                if ev not in existing:
                    existing.append(ev)
            matched["evidence_links"] = existing
        matched["updated_at"] = utc_now_iso()
        save_ledger(data)
        write_rendered_markdown(data)
        print(json.dumps({"updated": matched, "rendered": str(TASKS_MD_PATH)}, indent=2, ensure_ascii=False))
        return

    if args.render:
        save_ledger(data)
        write_rendered_markdown(data)
        print(json.dumps({"status": "ok", "tasks_count": len(data["tasks"]), "rendered": str(TASKS_MD_PATH)}, indent=2))
        return

    if args.list:
        cmd_list(data, args.status, args.owner, args.engine)
        return

    # Default to --open if --open or no action flag passed
    cmd_open(data)


if __name__ == "__main__":
    main()
