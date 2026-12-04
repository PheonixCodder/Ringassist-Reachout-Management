# AGENTS.md — RingAssist Master Operational Constitution & Memory Brain

> **SINGLE SOURCE OF TRUTH:** This file is the master operational brain for all AI agents (Antigravity, Claude Code, Cursor, subagents) operating inside `C:\Users\ubaid\OneDrive\Desktop\ringassist`.
> **[`CLAUDE.md`](file:///C:/Users/ubaid/OneDrive/Desktop/ringassist/CLAUDE.md) points directly here.** Every session must follow the protocols, dual-engine product & licensing profile, deliverability gates, and cross-session memory system defined in this document.

---

## 1. Mandatory Session Lifecycle Protocol (Anti-Amnesia System)

This repository uses a strict **4-Tier Spec-Driven + Cross-Session Memory Architecture** so that no context, decision, lead batch, mailbox state, sequence cleanup, or Google Sheet/Doc ID is ever lost between sessions.

### Phase A: Session Boot Sequence (Run at the Start of Every Session)
Before executing any command, writing any code, or modifying any campaign, you **MUST** inspect:
1. **[`memory/TASKS.json`](file:///C:/Users/ubaid/OneDrive/Desktop/ringassist/memory/TASKS.json) & [`docs/TASKS.md`](file:///C:/Users/ubaid/OneDrive/Desktop/ringassist/docs/TASKS.md)** (via `python pipelines/ops/task_tracker.py --open`) — Check all open actionable tasks (`todo`, `in_progress`, `blocked`), `parked_signoff` items (e.g., pending NDAs — **never** sign or nudge unprompted), `done` items (**never** re-ask), and `dropped` items (`ADR-008` — **never** execute, draft, or re-propose).
2. **[`memory/CURRENT_STATE.md`](file:///C:/Users/ubaid/OneDrive/Desktop/ringassist/memory/CURRENT_STATE.md)** — Know what was completed in the last session, what services/containers are running, active sequence health, and what is queued next.
3. **[`memory/DECISIONS.md`](file:///C:/Users/ubaid/OneDrive/Desktop/ringassist/memory/DECISIONS.md)** — Read the immutable Architecture Decision Records (`ADR-001+`). **Never contradict, revert, or bypass a `LOCKED` ADR unless explicitly instructed by the user.**
4. **[`memory/OUTREACH_LEDGER.md`](file:///C:/Users/ubaid/OneDrive/Desktop/ringassist/memory/OUTREACH_LEDGER.md)** — Check historical scraping batches, verification pass rates, sequence bounce cleanups, enrolled Apollo contacts, and AI Data Buyer replies.
5. **[`registries/`](file:///C:/Users/ubaid/OneDrive/Desktop/ringassist/registries/)** — Check the active resource registries:
   - [`registries/mailboxes.md`](file:///C:/Users/ubaid/OneDrive/Desktop/ringassist/registries/mailboxes.md) (`widad@ring-assist.net` & `ubaidullah@ring-assist.net` Apollo + Composio IDs, caps, warmup & bounce health)
   - [`registries/apollo-sequences.md`](file:///C:/Users/ubaid/OneDrive/Desktop/ringassist/registries/apollo-sequences.md) (`Hotels Reachouts`, `Restaurant`, `Dental Clinics`, and `Aesthetic & Dermatology Clinics` sequence IDs, step structures, and active counts)
   - [`registries/sheets-and-docs.md`](file:///C:/Users/ubaid/OneDrive/Desktop/ringassist/registries/sheets-and-docs.md) (Master Google Sheets, Tab GIDs, AI Data Buyers Responses Google Doc, FRAG Games Deck & local deliverables)
   - [`registries/calendly-and-links.md`](file:///C:/Users/ubaid/OneDrive/Desktop/ringassist/registries/calendly-and-links.md) (Calendly booking URLs, buyer supplier portals, MNDA links & product URLs)
6. **[`ARCHITECTURE.md`](file:///C:/Users/ubaid/OneDrive/Desktop/ringassist/ARCHITECTURE.md) & [`specs/`](file:///C:/Users/ubaid/OneDrive/Desktop/ringassist/specs/)** — Consult [`specs/01..07-*.md`](file:///C:/Users/ubaid/OneDrive/Desktop/ringassist/specs/) before running or modifying any pipeline.

### Phase B: Session Execution Rules (Anti-Sprawl, Anti-Bounce & Anti-Slop)
- **Zero Root Directory Sprawl:** Never create ad-hoc `.py`, `.csv`, `.xlsx`, `.json`, `.html`, or `.png` files at the workspace root.
  - Root is reserved strictly for: `README.md`, `AGENTS.md`, `CLAUDE.md`, `PROFILE.md`, `ARCHITECTURE.md`, `.mcp.json`, `.gitignore`, `.gitattributes`, and the top-level directories (`services/`, `pipelines/`, `registries/`, `specs/`, `memory/`, `data/`, `docs/`, `.agents/`).
- **No One-Off Batch Scripts (`apply_batch_1..43.py` is BANNED):** All scripts in [`pipelines/`](file:///C:/Users/ubaid/OneDrive/Desktop/ringassist/pipelines/) must be parameterized CLI tools accepting `--vertical`, `--region`, `--sequence`, `--input`, or `--mode`.
- **Mandatory 6-Layer Verification Gate (`<2%` Bounce Ceiling, Target `0%`):** Never enroll any contact into an Apollo sequence or Gmail batch unless `safe_to_send == True` from [`pipelines/verification/multi_layer_verifier.py`](file:///C:/Users/ubaid/OneDrive/Desktop/ringassist/pipelines/verification/multi_layer_verifier.py). Never trust Apollo's heuristic `"verified"` badge when `email_domain_catchall == True` without M365 `IfExistsResult == 0` or BounceBan `deliverable` attestation.
- **STRICT MANDATORY EMAIL COPY & SEQUENCE RULE (`humanizer` + `email-marketing-bible` / `email-outreach-bible` — ZERO EXCEPTIONS):**
  - **Applies to ALL Email Writing:** Every single email draft, 1-to-1 prospect/buyer reply, follow-up, breakup note, or multi-step email sequence (across both Engine A RingAssist and Engine B AI Data Licensing) **MUST** be written by loading and strictly following **both**:
    1. **[`humanizer`](file:///C:/Users/ubaid/OneDrive/Desktop/ringassist/.agents/skills/humanizer/SKILL.md)** ([`services/humanizer/SKILL.md`](file:///C:/Users/ubaid/OneDrive/Desktop/ringassist/services/humanizer/SKILL.md) — all `26` anti-AI writing rules across Categories A–F: zero `not X, but Y` contrasts, zero one-line dramatic closers, zero staged run-ups, zero forced triads, **zero em dashes (`—`) or en dashes (`–`)**, zero blacklisted AI words/sales fluff, zero decorative bolding, and §26 leading directly with the answer/ask on replies without re-explaining what the reader already knows).
    2. **[`email-marketing-bible`](file:///C:/Users/ubaid/OneDrive/Desktop/ringassist/.agents/skills/email-marketing-bible/SKILL.md)** (*email-outreach-bible* — [`services/email-marketing-bible/SKILL.md`](file:///C:/Users/ubaid/OneDrive/Desktop/ringassist/services/email-marketing-bible/SKILL.md), [`references/copy.md`](file:///C:/Users/ubaid/OneDrive/Desktop/ringassist/services/email-marketing-bible/references/copy.md), & [`references/cold-email.md`](file:///C:/Users/ubaid/OneDrive/Desktop/ringassist/services/email-marketing-bible/references/cold-email.md): `50–125` words for cold touches / `35–90` words for breakups, `2–6` word lowercase/clean subjects `<=45` chars with zero fake `Re:`/`Fwd:`, bursty sentence lengths with a short `3–5` word line, concrete numbers/names over adjectives, single low-friction CTA, plain-text/minimal link hygiene, opt-out compliance on cold outreach, and `<2%` hard-bounce stop gate).
  - **Programmatic Lint Gate:** Every outbound sequence template, batch email, or manual reply must pass [`pipelines/copy_engine/humanizer_and_bible_linter.py`](file:///C:/Users/ubaid/OneDrive/Desktop/ringassist/pipelines/copy_engine/humanizer_and_bible_linter.py) with **zero hard errors** before staging or sending.

### Phase C: Session Shutdown Sequence
Before concluding any session where work was performed:
1. Update [`memory/TASKS.json`](file:///C:/Users/ubaid/OneDrive/Desktop/ringassist/memory/TASKS.json) and run `python pipelines/ops/task_tracker.py --render` so [`docs/TASKS.md`](file:///C:/Users/ubaid/OneDrive/Desktop/ringassist/docs/TASKS.md) reflects every newly added, completed, parked, or dropped task.
2. Update [`memory/CURRENT_STATE.md`](file:///C:/Users/ubaid/OneDrive/Desktop/ringassist/memory/CURRENT_STATE.md).
3. Append batch/cleanup/reply events to [`memory/OUTREACH_LEDGER.md`](file:///C:/Users/ubaid/OneDrive/Desktop/ringassist/memory/OUTREACH_LEDGER.md).
4. Record new locked rules in [`memory/DECISIONS.md`](file:///C:/Users/ubaid/OneDrive/Desktop/ringassist/memory/DECISIONS.md).
5. Sync any new/updated IDs in [`registries/*.md`](file:///C:/Users/ubaid/OneDrive/Desktop/ringassist/registries/) (and update the live [Responses Data Buyers Google Doc](https://docs.google.com/document/d/1vDBn4Ohlo2i1htc8wOv9mZw_6lm0jAAfmpA9zMWLKrs/edit) when new AI Data Buyer replies arrive).
6. Write a chronological log in [`memory/sessions/YYYY-MM-DD-session-NNN.md`](file:///C:/Users/ubaid/OneDrive/Desktop/ringassist/memory/sessions/).

---

## 2. Embedded Dual-Engine Product & Licensing Profile (`PROFILE.md`)

> *Synced with [`PROFILE.md`](file:///C:/Users/ubaid/OneDrive/Desktop/ringassist/PROFILE.md).*

1. **Engine A — RingAssist Voice AI SaaS (`https://ringassist.io/`):**
   - **Hotels (`Hotels Reachouts` — `6ac9acca1195280010a15452` on `widad@ring-assist.net`):** 24/7 AI front-desk & reservations receptionist capturing direct room bookings during check-in rushes and overnight shifts.
   - **Restaurants (`Restaurant` — `6a9397d6fcf12f001e786dda` on `widad@ring-assist.net`):** 24/7 AI host answering table reservations, group bookings, and takeout calls during peak dinner service.
   - **Dental & Medical Clinics (`Dental Clinics` — `6b02b2091046f80020844afa` on `ubaidullah@ring-assist.net`):** 24/7 AI clinic receptionist answering new-patient, emergency dental, and reschedule calls while front-desk staff assist chairside patients.
2. **Engine B — Enterprise AI Training Data Aggregation & Licensing (`widad@ring-assist.net`):**
   - **Flagship Supply:** **FRAG Games** (`13` Unity & multi-stack projects, `2.78M` first-party LOC, `54` Git repos, `45,778` commits, `352` PRs, `249.55 GB` 3D environments/assets) + **Dekogon Studios** (`10,000+` AAA 3D assets & `100+` UE5 environments on finder's-fee partnership) + Software Engineering Git repos, Medical Imaging/Records, and Legal Case Files.
   - **Target Buyers:** `206+` AI Labs, AI Data Foundries, and Data Aggregators tracked in [AI Data Buyers Directory](https://docs.google.com/spreadsheets/d/1EENsjaT5utXOFve55FN4_eNIa3vLGRIj2jrOzD9BH7U/edit) and [Responses Data Buyers Google Doc](https://docs.google.com/document/d/1vDBn4Ohlo2i1htc8wOv9mZw_6lm0jAAfmpA9zMWLKrs/edit).

---

## 3. 4-Tier Repository Directory Architecture

```text
C:\Users\ubaid\OneDrive\Desktop\ringassist\
├── AGENTS.md                        # Tier 1: Master Operational Constitution & Memory Brain
├── CLAUDE.md                        # Tier 1: Pointer instructing Claude/Cursor to read AGENTS.md
├── PROFILE.md                       # Tier 1: Canonical Dual-Engine Product & Licensing Dossier
├── ARCHITECTURE.md                  # Tier 1: Full Technical Blueprint & Pipeline Manual
├── .mcp.json                        # Repo-scoped MCP config (Composio + Apollo isolation)
├── .gitignore                       # Prevents committing raw dumps, caches, cloned repos & _archive/
│
├── .agents/                         # Repo-Scoped Skills & MCP Plugin
│   ├── plugins.json                 # Registers local ringassist-mcp plugin
│   ├── plugins/ringassist-mcp/      # Scoped MCP manifest & config
│   └── skills/                      # Repo-local skills:
│       ├── email-marketing-bible/   # CosmoBlk/email-marketing-bible (deliverability & cold-email rules)
│       ├── humanizer/               # blader/humanizer (26 anti-AI writing rules)
│       ├── google-maps-scraper/     # Local Docker Google Maps scraper skill (:8080)
│       ├── outreach-system-architect/ # 4-Tier outreach architecture reference skill
│       └── brand/, design*, slides/ # Presentation & design skills
│
├── memory/                          # Tier 2A: Cross-Session Memory & Audit Ledger
│   ├── TASKS.json                   # Canonical anti-amnesia task ledger (ADR-007 & ADR-008)
│   ├── CURRENT_STATE.md             # Live snapshot of active sequences, deals & next actions
│   ├── DECISIONS.md                 # Immutable Architecture Decision Records (ADR-001+)
│   ├── OUTREACH_LEDGER.md           # Chronological ledger of batches, sequence cleanups & replies
│   └── sessions/                    # Per-session journals
│
├── specs/                           # Tier 2B: Spec-Driven Pipeline Contracts
│   ├── 01-scraping-and-discovery.md
│   ├── 02-email-verification-stack.md
│   ├── 03-enrichment-and-personalization.md
│   ├── 04-apollo-sequence-operations.md
│   ├── 05-composio-workspace-sync.md
│   ├── 06-copy-and-deliverability-gates.md
│   └── 07-cross-session-task-tracking.md
│
├── registries/                      # Tier 3: Live Multi-Resource Registries
│   ├── mailboxes.md                 # Widad & Ubaidullah Apollo + Composio Gmail accounts
│   ├── apollo-sequences.md          # Hotels Reachouts, Restaurant & Dental Clinics sequences
│   ├── sheets-and-docs.md           # Google Sheets, Tabs, Responses Google Doc & FRAG Deck
│   └── calendly-and-links.md        # Booking links, buyer supplier portals & signed MNDAs
│
├── services/                        # Tier 4A: Cloned External Repos, Knowledge Bases & Docker Stack
│   ├── docker-compose.yml           # Unified Docker stack (:8080 Maps, :7000 OpenSERP, :8081-8083 Verifiers)
│   ├── README.md                    # Service port map & startup commands
│   ├── email-marketing-bible/       # Cloned CosmoBlk/email-marketing-bible (v2.8.4)
│   ├── humanizer/                   # Cloned blader/humanizer (v4.0.0)
│   ├── google-maps-scraper-kit/     # Port 8080: Local Google Maps Scraper + scripts/scrape.py
│   ├── openserp/                    # Port 7000: Multi-engine SERP discovery
│   ├── reacher/                     # Port 8081: Rust SMTP/catch-all verifier
│   ├── truemail/                    # Port 8082: Ruby DNS/MX/SMTP validator
│   └── email-verifier/              # Port 8083: Go high-concurrency email verifier
│
├── pipelines/                       # Tier 4B: Modular, Parameterized CLI Pipelines
│   ├── config/settings.py           # Central settings, registries, endpoints & thresholds
│   ├── ops/task_tracker.py          # Anti-amnesia task tracker CLI (renders docs/TASKS.md)
│   ├── scraping/maps_lead_scraper.py
│   ├── enrichment/lead_enricher.py
│   ├── verification/multi_layer_verifier.py
│   ├── copy_engine/humanizer_and_bible_linter.py
│   ├── apollo_sync/sequence_cleaner_and_enroller.py
│   └── composio_sync/workspace_manager.py
│
├── docs/                            # Curated Deal Deliverables, Buyer Replies & Playbooks
│   ├── TASKS.md                     # Auto-rendered master cross-session task dashboard
│   ├── AI_DATA_BUYERS_REPLIES.md    # Local mirror of Google Doc 1vDBn4Ohlo2i1htc8wOv9mZw_6lm0jAAfmpA9zMWLKrs
│   ├── FRAG_Games_Unity_Codebase_Overview.md
│   ├── FRAG_Games_Unity_Repository_Metrics.xlsx
│   ├── ringassist-hubspot/
│   └── ringassist-notion/
│
└── data/                            # Structured Local Working Data
    ├── cache/                       # bounceban_cache.json, google_search_cache.json, mx_cache.json
    ├── raw_maps/                    # Raw Google Maps CSV outputs
    ├── enriched/                    # Enriched hospitality & clinic leads
    ├── verified_batches/            # 100% 6-Layer verified Apollo-ready CSVs
    └── ai_data_buyers/              # Batch 1 & Batch 2 verified buyer lists & sent logs
```
