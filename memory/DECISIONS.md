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

## ADR-005: Mandatory `email-marketing-bible` + `humanizer` Pre-Send Copy & Deliverability Gate
- **Date:** `2026-12-01`
- **Status:** `LOCKED`
- **Decision:** Both [`services/email-marketing-bible`](file:///C:/Users/ubaid/OneDrive/Desktop/ringassist/services/email-marketing-bible) and [`services/humanizer`](file:///C:/Users/ubaid/OneDrive/Desktop/ringassist/services/humanizer) are registered in `.agents/skills/` and enforced programmatically by [`pipelines/copy_engine/humanizer_and_bible_linter.py`](file:///C:/Users/ubaid/OneDrive/Desktop/ringassist/pipelines/copy_engine/humanizer_and_bible_linter.py) across all outbound sequence templates and manual prospect follow-ups.

---

## ADR-006: Live Sync Between `docs/AI_DATA_BUYERS_REPLIES.md` and Google Doc `1vDBn4Ohlo2i1htc8wOv9mZw_6lm0jAAfmpA9zMWLKrs`
- **Date:** `2026-12-01`
- **Status:** `LOCKED`
- **Decision:** Every inbound reply from AI Labs, AI Data Foundries, and Data Aggregators on `widad@ring-assist.net` must be recorded verbatim (with UTC timestamps, responder emails, action links, and Gmail `#inbox/<messageId>` links) in both [`docs/AI_DATA_BUYERS_REPLIES.md`](file:///C:/Users/ubaid/OneDrive/Desktop/ringassist/docs/AI_DATA_BUYERS_REPLIES.md) and [Responses Data Buyers (Google Doc)](https://docs.google.com/document/d/1vDBn4Ohlo2i1htc8wOv9mZw_6lm0jAAfmpA9zMWLKrs/edit).
