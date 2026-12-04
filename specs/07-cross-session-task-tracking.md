# Spec 07 — Cross-Session Anti-Amnesia Task Tracking System

> **Status:** `LOCKED` (`ADR-007` & `ADR-008`)
> **Canonical Ledger:** [`memory/TASKS.json`](file:///C:/Users/ubaid/OneDrive/Desktop/ringassist/memory/TASKS.json)
> **Human-Readable Dashboard:** [`docs/TASKS.md`](file:///C:/Users/ubaid/OneDrive/Desktop/ringassist/docs/TASKS.md)
> **CLI Tool:** [`pipelines/ops/task_tracker.py`](file:///C:/Users/ubaid/OneDrive/Desktop/ringassist/pipelines/ops/task_tracker.py)

---

## 1. Purpose & Anti-Amnesia Guarantee

Long multi-engine sessions across **Engine A (RingAssist Voice AI SaaS)** and **Engine B (Enterprise AI Data Licensing)** frequently cross context-window compaction boundaries or span multiple days and agents. Without a single deterministic, machine-readable task ledger, agents risk:
1. Forgetting small operational tasks discussed on calls or in mid-session reviews.
2. Re-suggesting or re-asking about tasks that the operator already completed outside the agent session (`done`).
3. Re-proposing or executing tasks that the operator explicitly cancelled or excluded (`dropped`).
4. Prematurely nudging items that are intentionally parked awaiting external legal or executive signoff (`parked_signoff`).

This specification establishes `memory/TASKS.json` as the **Single Source of Truth** for every operational task in the repository, paired with `pipelines/ops/task_tracker.py` to deterministically filter, mutate, and render `docs/TASKS.md`.

---

## 2. Schema (`memory/TASKS.json`)

`memory/TASKS.json` is a UTF-8 JSON document with top-level metadata (`schema_version`, `updated_at`, `description`) and a `tasks` array of task objects:

| Field | Type | Required | Allowed Values / Format |
| :--- | :--- | :--- | :--- |
| `id` | `string` | Yes | Stable unique ID (`TASK-001`, `TASK-002`, ...) |
| `title` | `string` | Yes | Concise imperative summary of the task |
| `engine` | `string` | Yes | `"Engine A — RingAssist"`, `"Engine B — AI Data Licensing"`, or `"Shared Ops & Infrastructure"` |
| `category` | `string` | Yes | e.g., `"Deliverability & Apollo"`, `"Scraping & Verification"`, `"Buyer Replies & NDAs"`, `"Meetings & Calls"`, `"Architecture & Governance"`, `"Supply & Partnerships"` |
| `owner` | `string` | Yes | `"agent"`, `"operator"`, `"shehriyar"`, or `"external"` |
| `priority` | `string` | Yes | `"P0"`, `"P1"`, `"P2"`, or `"P3"` |
| `status` | `string` | Yes | `"todo"`, `"in_progress"`, `"blocked"`, `"parked_signoff"`, `"done"`, or `"dropped"` |
| `due` | `string \| null` | No | ISO date or timestamp description (e.g., `"2026-12-04 18:00 PKT"`) |
| `source` | `string` | Yes | Provenance (e.g., `"Dec 1 Call [01:12:41]"`, `"Dec 4 Operator Directive"`, `"Gmail 1a23c571a7b68d13"`) |
| `notes` | `string` | Yes | Actionable context, IDs, links, or exact reason why `done` / `dropped` / `parked_signoff` |
| `evidence_links` | `array<string>` | No | Relative repo paths or external URLs proving completion or context |
| `created_at` | `string` | Yes | ISO-8601 UTC timestamp |
| `updated_at` | `string` | Yes | ISO-8601 UTC timestamp |

---

## 3. Strict Lifecycle State Machine & Agent Enforcement Rules

1. **`todo` / `in_progress` / `blocked`:**
   - Surfaced by `python pipelines/ops/task_tracker.py --open`.
   - Agents inspect these at **Phase A (Session Boot)** to know what is genuinely left to do.
2. **`parked_signoff`:**
   - Reserved for items awaiting human/legal review (e.g., `8` pending buyer NDAs awaiting Shehriyar/legal countersignature, SourceX exclusion list).
   - **Agent Rule:** Report count/status accurately when asked, **never** sign, click, or send reminders on `parked_signoff` items without explicit operator instruction.
3. **`done`:**
   - Completed and verified either by an agent (with `evidence_links`) or explicitly confirmed complete by the operator.
   - **Agent Rule:** **NEVER** re-ask the operator whether a `done` task needs to be done, and **NEVER** list it under "What's Left / Pending Tasks".
4. **`dropped`:**
   - Permanently cancelled or excluded by explicit operator directive (`ADR-008`).
   - **Agent Rule:** **NEVER** execute, draft, stage, or re-propose any `dropped` task in future sessions unless the operator explicitly asks to reopen that exact `TASK-ID`.

---

## 4. CLI Usage (`pipelines/ops/task_tracker.py`)

```powershell
# 1. Session Boot: Show all open actionable tasks (todo, in_progress, blocked) + parked_signoff summary
python pipelines/ops/task_tracker.py --open

# 2. List tasks filtered by status, owner, or engine
python pipelines/ops/task_tracker.py --list --status dropped
python pipelines/ops/task_tracker.py --list --owner operator

# 3. Add a new task (automatically re-renders docs/TASKS.md)
python pipelines/ops/task_tracker.py --add `
  --title "Enroll Pakistan Clinics top batch into WhatsApp/Email campaign" `
  --engine "Engine A — RingAssist" `
  --category "Scraping & Verification" `
  --owner operator `
  --priority P1 `
  --source "Dec 4 Session" `
  --notes "Use RingAssist — Pakistan Specialist Clinics Google Sheet."

# 4. Update task status + notes (automatically re-renders docs/TASKS.md)
python pipelines/ops/task_tracker.py --set-status TASK-003 done --notes "Cleaned all 3 flagged contacts + Padel Malta misfit."

# 5. Force re-render docs/TASKS.md from memory/TASKS.json and validate schema
python pipelines/ops/task_tracker.py --render
```

---

## 5. Mandatory Session Hooks (`AGENTS.md`)

- **Phase A (Session Boot):** Every session MUST inspect `memory/TASKS.json` (or run `python pipelines/ops/task_tracker.py --open`) alongside `memory/CURRENT_STATE.md` and `memory/DECISIONS.md`.
- **Phase C (Session Shutdown):** Before concluding any session where tasks were added, completed, parked, or dropped, the agent MUST update `memory/TASKS.json` and run `python pipelines/ops/task_tracker.py --render` so `docs/TASKS.md` stays 100% synchronized.
