# DECISIONS.md — Immutable Architecture & Operational Decision Ledger (ADRs)

> **GOVERNANCE RULE:** Every decision marked `STATUS: LOCKED` in this file was explicitly agreed upon with the user. **No future AI session may contradict, revert, or bypass any locked decision below without explicit user authorization.**

---

## ADR-001: Dual-Engine Repository Scope (Voice AI SaaS + Enterprise AI Data Licensing)
- **Date:** `2026-12-01`
- **Status:** `LOCKED`
- **Decision:** `C:\Users\ubaid\OneDrive\Desktop\ringassist` governs both **(1) RingAssist Voice AI SaaS (`ringassist.io`)** across `Hotels Reachouts`, `Restaurant`, and `Dental Clinics` sequences, and **(2) Enterprise AI Training Data Aggregation & Licensing** (FRAG Games, Dekogon Studios, SWE, Medical, Legal -> 206+ AI Labs, Foundries & Aggregators).

---

## ADR-002: 4-Tier Repository Topology & Zero Root File Sprawl
- **Date:** `2026-12-01`
- **Status:** `LOCKED`
- **Decision:** Structured strictly into Tier 1 (`README.md`, `AGENTS.md`, `CLAUDE.md`, `PROFILE.md`, `ARCHITECTURE.md`), Tier 2 (`memory/`, `specs/`), Tier 3 (`registries/`, `.mcp.json`, `.agents/plugins/ringassist-mcp/`), and Tier 4 (`services/`, `pipelines/`, `data/`, `docs/`). Loose `.py`, `.csv`, `.xlsx`, `.json`, and `.png` files at the workspace root and numbered one-off `apply_batch_*.py` scripts are permanently banned.

---

## ADR-003: Repo-Scoped MCP Isolation
- **Date:** `2026-12-01`
- **Status:** `LOCKED`
- **Decision:** RingAssist's MCP connections (`composio` + `apollo`, templated in `.agents/plugins/ringassist-mcp/mcp_config.example.json`) are scoped inside gitignored `.mcp.json` and `.agents/plugins/ringassist-mcp/mcp_config.json` and never overwrite `sportsvector`'s isolated MCP keys.

---

## ADR-004: Strict 6-Layer Verification & Zero Unattested Catch-All Rule (`<2%` Bounce Ceiling)
- **Date:** `2026-12-01`
- **Status:** `LOCKED`
- **Decision:** Apollo's `"email_status": "verified"` badge is **insufficient** when `email_domain_catchall == True` or when a synthesized `first.last@` email sits behind `Mimecast`, `Proofpoint`, `Barracuda`, or `Mailinblack`. Every contact must pass [`pipelines/verification/multi_layer_verifier.py`](file:///C:/Users/ubaid/OneDrive/Desktop/ringassist/pipelines/verification/multi_layer_verifier.py) (`safe_to_send == True` via non-catchall MX/SMTP, M365 `IfExistsResult == 0`, BounceBan `deliverable`, or live-website HTML attestation).

---

## ADR-005: Strict Universal `humanizer` + `email-marketing-bible` (`email-outreach-bible`) Copy & Sequence Rule
- **Date:** `2026-12-01` (Strengthened `2026-12-02`)
- **Status:** `LOCKED`
- **Decision:** Every single email copy draft, 1-to-1 reply, follow-up, or multi-step sequence across RingAssist and AI Data Licensing **MUST** be written strictly according to both [`humanizer`](file:///C:/Users/ubaid/OneDrive/Desktop/ringassist/.agents/skills/humanizer/SKILL.md) (`26` anti-AI rules, zero em/en dashes, zero `not X but Y` contrasts, zero forced triads, zero AI buzzwords, §26 no context re-explanation in replies) and [`email-marketing-bible`](file:///C:/Users/ubaid/OneDrive/Desktop/ringassist/.agents/skills/email-marketing-bible/SKILL.md) (`email-outreach-bible`: [`copy.md`](file:///C:/Users/ubaid/OneDrive/Desktop/ringassist/services/email-marketing-bible/references/copy.md) + [`cold-email.md`](file:///C:/Users/ubaid/OneDrive/Desktop/ringassist/services/email-marketing-bible/references/cold-email.md)), and validated via [`pipelines/copy_engine/humanizer_and_bible_linter.py`](file:///C:/Users/ubaid/OneDrive/Desktop/ringassist/pipelines/copy_engine/humanizer_and_bible_linter.py) before staging or sending.

---

## ADR-006: Live Sync Between `docs/AI_DATA_BUYERS_REPLIES.md` and Google Doc `1vDBn4Ohlo2i1htc8wOv9mZw_6lm0jAAfmpA9zMWLKrs`
- **Date:** `2026-12-01`
- **Status:** `LOCKED`
- **Decision:** Every inbound reply from AI Labs, AI Data Foundries, and Data Aggregators on `widad@ring-assist.net` must be recorded verbatim (with UTC timestamps, responder emails, action links, and Gmail `#inbox/<messageId>` links) in both [`docs/AI_DATA_BUYERS_REPLIES.md`](file:///C:/Users/ubaid/OneDrive/Desktop/ringassist/docs/AI_DATA_BUYERS_REPLIES.md) and [Responses Data Buyers (Google Doc)](https://docs.google.com/document/d/1vDBn4Ohlo2i1htc8wOv9mZw_6lm0jAAfmpA9zMWLKrs/edit).

---

## ADR-007: Cross-Session Anti-Amnesia Task Tracking System (`memory/TASKS.json` -> `docs/TASKS.md`)
- **Date:** `2026-12-04`
- **Status:** `LOCKED`
- **Decision:** [`memory/TASKS.json`](file:///C:/Users/ubaid/OneDrive/Desktop/ringassist/memory/TASKS.json) is the canonical machine-readable task ledger for all Engine A (RingAssist) and Engine B (AI Data Licensing) tasks, governed by [`specs/07-cross-session-task-tracking.md`](file:///C:/Users/ubaid/OneDrive/Desktop/ringassist/specs/07-cross-session-task-tracking.md) and managed via [`pipelines/ops/task_tracker.py`](file:///C:/Users/ubaid/OneDrive/Desktop/ringassist/pipelines/ops/task_tracker.py) which deterministically renders [`docs/TASKS.md`](file:///C:/Users/ubaid/OneDrive/Desktop/ringassist/docs/TASKS.md). Every session MUST inspect `memory/TASKS.json` (`python pipelines/ops/task_tracker.py --open`) during **Phase A (Session Boot)** and re-render `docs/TASKS.md` (`python pipelines/ops/task_tracker.py --render`) during **Phase C (Session Shutdown)**. Agents must NEVER re-ask about `done` tasks, NEVER touch `parked_signoff` NDAs without explicit authorization, and NEVER execute or re-propose `dropped` tasks.

---

## ADR-008: Permanent Scope Exclusions & Operator-Completed Task Locks (`2026-12-04`)
- **Date:** `2026-12-04`
- **Status:** `LOCKED`
- **Decision:** Per explicit operator directive on `2026-12-04`:
  1. **Permanently Dropped (`status: "dropped"` — NEVER execute, draft, or re-suggest):**
     - `TASK-023`: Reply/engagement with **Mineers Smile Center** (`info@mineersmilecenter.com`).
     - `TASK-024`: **8-Slide Medical Imaging & Legal Sample Dataset Manifest Deck** (belonged to someone else on the call, not our team).
     - `TASK-025`: **Turning OFF TrulyInbox synthetic warmup** on `widad@ring-assist.net` & `ubaidullah@ring-assist.net` (warmup deliberately kept ON with Gmail filters configured by operator).
  2. **Locked Completed by Operator (`status: "done"` — NEVER re-ask):**
     - `TASK-014`: Activating **Aesthetic & Dermatology Clinics** (`6b11060dd5f6ba001c69e382` — live `active: true`).
     - `TASK-015`: **DKIM / DMARC / Deliverability, Warmup & Apollo Plan**.
     - `TASK-016`: **Formal Meeting Minutes** (`Created by Humans` & `Neudata`).
     - `TASK-017`: **WhatsApp Bot OTP Whitelisting with Hasnain** (operator confirmed whitelisted).
     - `TASK-018` & `TASK-019`: **RingAssist <-> FRAG Games written back-to-back agreement** and **FRAG / Jinnbyte / Hider Studios supply & technical housekeeping**.
