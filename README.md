# RingAssist — Dual-Engine Outbound, Verification & Deal Intelligence Platform

> **Master Operational & Engineering Handbook** for the **RingAssist** repository (`Ringassist-Reachout-Management`).  
> Built on a strict **4-Tier Spec-Driven + Cross-Session Memory Architecture** so every team member and AI coding agent (**Antigravity**, **Claude Code**, **Cursor**) can clone, bootstrap in one command, and operate both revenue engines with `<1%` bounce rates and zero context loss.

---

## Table of Contents
1. [What We Do: Dual-Engine Revenue Architecture](#1-what-we-do-dual-engine-revenue-architecture)
2. [5-Minute Teammate Setup (Fresh Clone -> Fully Operational)](#2-5-minute-teammate-setup-fresh-clone---fully-operational)
3. [End-to-End System Flow](#3-end-to-end-system-flow)
4. [4-Tier Repository Structure & Git Tracking Policy](#4-4-tier-repository-structure--git-tracking-policy)
5. [CLI Pipelines Reference: Everything You Can Run](#5-cli-pipelines-reference-everything-you-can-run)
6. [Docker Microservices & Knowledge Repos (`services/`)](#6-docker-microservices--knowledge-repos-services)
7. [Connected Mailboxes, Apollo Sequences & Google Workspace Assets](#7-connected-mailboxes-apollo-sequences--google-workspace-assets)
8. [Curated Datasets & Deal Deliverables (`data/` & `docs/`)](#8-curated-datasets--deal-deliverables-data--docs)
9. [Repo-Scoped AI Agent Skills (`.agents/skills/`)](#9-repo-scoped-ai-agent-skills-agentsskills)
10. [Standard Operating Playbooks (Day-to-Day Workflows)](#10-standard-operating-playbooks-day-to-day-workflows)
11. [Governance Rules & Cross-Session Memory Protocol (`ADR-001`–`ADR-006`)](#11-governance-rules--cross-session-memory-protocol-adr-001adr-006)

---

## 1. What We Do: Dual-Engine Revenue Architecture

This repository powers **two outbound commercial engines** under unified deliverability, verification, and CRM/Doc sync infrastructure (defined in [`PROFILE.md`](PROFILE.md)):

### Engine A — RingAssist Voice AI SaaS (`https://ringassist.io/`)
RingAssist answers 100% of inbound business phone calls in **`<1 second`, 24/7/365**, in natural multi-lingual voice AI—handling bookings, table reservations, patient scheduling/rescheduling, FAQs, and warm transfers synced with the venue's PMS, POS, or clinic software.

| Vertical | Active Apollo Sequence | Sequence ID | Sender Mailbox | Target ICP & Core Operational Hook |
| :--- | :--- | :--- | :--- | :--- |
| **Hotels & Resorts** | `Hotels Reachouts` | `6ac9acca1195280010a15452` | `widad@ring-assist.net` | Boutique & independent 3–5 star hotels, aparthotels, resorts (Europe, UK/IE, MENA, AU/NZ). Captures direct commission-free room bookings during check-in rushes & overnight shifts instead of losing callers to Booking.com/Expedia. |
| **Restaurants & Groups** | `Restaurant` | `6a9397d6fcf12f001e786dda` | `widad@ring-assist.net` | High-volume casual/fine dining & multi-venue hospitality groups (Europe, UK/IE, MENA, AU, US). Answers table reservations, group inquiries & takeout calls during peak dinner service without pulling staff off the floor. |
| **Dental, Medical & Aesthetic Clinics** | `Dental Clinics` | `6b02b2091046f80020844afa` | `ubaidullah@ring-assist.net` | Private dental practices, orthodontics/implant clinics, dermatology, cosmetology & aesthetic clinics (AU, CA, UK, US, MENA). Converts missed chairside/after-hours new-patient and emergency calls into booked appointments. |

### Engine B — Enterprise AI Training Data Aggregation & Licensing
Aggregating and licensing rights-cleared, human-authored proprietary datasets from partner studios and operating companies to **`206+` frontier AI Labs, AI Data Foundries, and Data Aggregators**:

- **FRAG Games (Flagship Gaming & Multi-Stack Code + 3D Supply):**
  - `13` commercial Unity & multi-stack projects, **`2.78M` first-party studio LOC** across **`54` Git repositories**, **`45,778` commits**, **`352` merged PRs**, and `5–42` contributors/title (`C#`, `TypeScript/Next.js`, `Go`, `Protobuf/gRPC`), plus **`249.55 GB` of 3D environments, rigged characters, animations & Unity scenes** (`294.34 GB` Git + LFS).
- **Dekogon Studios (Finder's-Fee Partnership):**
  - **`10,000+` AAA realistic/semi-realistic 3D assets** and **`100+` Unreal Engine 5 environments** cleared for AI training.
- **Additional Active Supply Verticals:**
  - Production multi-year **Software Engineering Git repositories** (commits, PR reviews, issues).
  - **`100,000+` De-identified Medical Imaging studies** (X-rays, MRIs, CT scans, ultrasounds paired with radiologist reports) & longitudinal clinical records.
  - Multi-jurisdictional closed **Legal Case Files** (Pakistan & Europe).
- **Contracting & Thread Protocol:**
  - **Entity Split:** All Gaming / 3D / Unity NDAs & agreements execute under **FRAG Games**; all Non-Gaming (Medical, Legal, SaaS) NDAs & agreements execute under **RingAssist**.
  - **CC Rule:** Always CC `shehriyar@fraggames.com`, `widad@ring-assist.net`, and `ubaidullah@ring-assist.net` on buyer threads and calendar invites, and send **Meeting Minutes** immediately after every buyer call.

---

## 2. 5-Minute Teammate Setup (Fresh Clone -> Fully Operational)

Everything in `pipelines/` uses **pure Python 3.10+ standard library** (`urllib.request`, `csv`, `json`, `re`, `argparse`, `concurrent.futures`) and dynamic repo-relative paths—so there are zero fragile C-extension installs or hardcoded user paths.

### Prerequisites
- **Git** + **Git LFS** (`git lfs version` — required to pull [`docs/FRAG_Games_Codebase_Portfolio.pptx`](docs/FRAG_Games_Codebase_Portfolio.pptx))
- **Python 3.10+** (`python --version`)
- **Docker Desktop** (or Docker Engine + Compose plugin — required when running local Maps scraping `:8080`, OpenSERP `:7000`, or Reacher `:8081`)
- **AI Coding Environment:** Google Antigravity, Claude Code, or Cursor (automatically loads [`AGENTS.md`](AGENTS.md) / [`CLAUDE.md`](CLAUDE.md), `.agents/skills/`, and `.mcp.json`)

### Step 1: Clone the Repo & Pull Git LFS Assets
```bash
git clone https://github.com/PheonixCodder/Ringassist-Reachout-Management.git
cd Ringassist-Reachout-Management
git lfs install
git lfs pull
```

### Step 2: Run the One-Command Workspace Bootstrap
Ask a teammate for the team **Composio API Key** (`ak_...`), then run:
```bash
python pipelines/composio_sync/workspace_manager.py --bootstrap --composio-key <TEAM_COMPOSIO_API_KEY>
```
**What `--bootstrap` automatically sets up for you:**
1. Creates local working directories (`data/cache/`, `data/raw_maps/`, `data/enriched/`, `data/verified_batches/`).
2. Generates your local gitignored `.mcp.json` and `.agents/plugins/ringassist-mcp/mcp_config.json` from [`.agents/plugins/ringassist-mcp/mcp_config.example.json`](.agents/plugins/ringassist-mcp/mcp_config.example.json) and injects your Composio key without risking accidental Git commits.
3. Shallow-clones all **7 external service & knowledge repositories** into `services/` (`google-maps-scraper-kit`, `openserp`, `reacher`, `truemail`, `email-verifier`, `email-marketing-bible`, `humanizer`).
4. Installs local Git LFS hooks and prints a full JSON health report.

### Step 3: Start Local Docker Microservices (When Scraping or Deep-Verifying)
```bash
# Core Scraping (:8080) & SERP Discovery (:7000)
docker compose -f services/docker-compose.yml up -d google-maps-scraper openserp

# Optional: Include Reacher Rust SMTP Verifier (:8081)
docker compose -f services/docker-compose.yml --profile verifiers up -d
```

### Step 4: Verify Everything Passes Self-Test
```bash
python pipelines/copy_engine/humanizer_and_bible_linter.py --self-test
python pipelines/composio_sync/workspace_manager.py --status
```

---

## 3. End-to-End System Flow

```mermaid
flowchart TD
    Boot["1. Session Boot<br/>Read AGENTS.md, memory/CURRENT_STATE.md,<br/>DECISIONS.md, OUTREACH_LEDGER.md & registries/"] --> Discover["2. Lead & Buyer Discovery<br/>pipelines/scraping/maps_lead_scraper.py (:8080)<br/>+ OpenSERP (:7000)"]
    Discover --> Raw["data/raw_maps/*.csv<br/>(Gitignored Raw Scrapes)"]
    Raw --> Enrich["3. Zero-Credit Enrichment<br/>pipelines/enrichment/lead_enricher.py<br/>Crawl official site + build vertical pain opener"]
    Enrich --> EnrDir["data/enriched/*.csv"]
    EnrDir --> Verify["4. 6-Layer Email Verification Waterfall<br/>pipelines/verification/multi_layer_verifier.py<br/>DoH MX + Gateway + M365 + Reacher + BounceBan/Web"]
    Verify -->|safe_to_send == False| Quarantine["Quarantine / Reject<br/>(Unattested Catch-Alls, Mimecast/Proofpoint,<br/>M365 Nonexistent, Role Traps)"]
    Verify -->|safe_to_send == True| CopyGate["5. Copy & Deliverability Gate<br/>pipelines/copy_engine/humanizer_and_bible_linter.py<br/>email-marketing-bible + 26-rule humanizer"]
    CopyGate --> VerifiedDir["data/verified_batches/*.csv<br/>(Committed Clean Leads)"]
    VerifiedDir --> Dispatch["6. Campaign Execution<br/>Apollo Sequences (Hotels / Restaurant / Dental)<br/>or Gmail Threads (AI Data Buyers)"]
    Dispatch --> Audit["7. Bounce & Reply Loop<br/>Stop Gmail/Catch-All Bounces (<2% Hard Ceiling)<br/>+ Sync AI Buyer Replies to Google Doc & docs/"]
    Audit --> Shutdown["8. Session Shutdown<br/>Update memory/CURRENT_STATE.md,<br/>OUTREACH_LEDGER.md & memory/sessions/"]
```

---

## 4. 4-Tier Repository Structure & Git Tracking Policy

```text
Ringassist-Reachout-Management/
├── README.md                        # Tier 1: Exhaustive onboarding, pipeline & workflow manual
├── AGENTS.md                        # Tier 1: Master Operational Constitution & AI agent rules
├── CLAUDE.md                        # Tier 1: Entry pointer directing Claude Code / Cursor to AGENTS.md
├── PROFILE.md                       # Tier 1: Dual-Engine product, ICP, sequence & licensing dossier
├── ARCHITECTURE.md                  # Tier 1: Deep technical architecture & verification blueprint
├── .gitignore                       # Protects secrets, .venv, raw scrape dumps & cloned services
├── .gitattributes                   # LF normalization + Git LFS tracking for *.pptx decks
├── .mcp.json                        # [GITIGNORED] Local repo-scoped Composio + Apollo MCP config
│
├── .agents/                         # Repo-Scoped Skills & MCP Plugin Templates
│   ├── plugins.json                 # Registers local ringassist-mcp plugin
│   ├── plugins/ringassist-mcp/
│   │   ├── plugin.json
│   │   ├── mcp_config.example.json  # Committed template for .mcp.json & mcp_config.json
│   │   └── mcp_config.json          # [GITIGNORED] Local live MCP key config
│   └── skills/                      # 11 committed skills (email-marketing-bible, humanizer, etc.)
│
├── memory/                          # Tier 2A: Anti-Amnesia Cross-Session Memory Brain
│   ├── CURRENT_STATE.md             # Live snapshot of sequences, active buyer deals & next priorities
│   ├── DECISIONS.md                 # Immutable Architecture Decision Records (ADR-001..ADR-006)
│   ├── OUTREACH_LEDGER.md           # Chronological audit log of scrapes, cleanups & outreach waves
│   └── sessions/                    # Per-session chronological execution logs
│
├── specs/                           # Tier 2B: Pipeline Contracts (SPEC-01 through SPEC-06)
│   ├── 01-scraping-and-discovery.md
│   ├── 02-email-verification-stack.md
│   ├── 03-enrichment-and-personalization.md
│   ├── 04-apollo-sequence-operations.md
│   ├── 05-composio-workspace-sync.md
│   └── 06-copy-and-deliverability-gates.md
│
├── registries/                      # Tier 3: Live IDs, Mailboxes, Sequences, Sheets & Deal Portals
│   ├── mailboxes.md                 # Widad & Ubaidullah Apollo + Composio Gmail/Docs IDs
│   ├── apollo-sequences.md          # Sequence IDs, cadences, clean active counts & stop stats
│   ├── sheets-and-docs.md           # Master Google Sheets, Responses Google Doc & FRAG Slides IDs
│   └── calendly-and-links.md        # Calendly links, buyer supplier portals & signed MNDAs
│
├── services/                        # Tier 4A: Docker Compose Stack & Auto-Bootstrapped Upstream Repos
│   ├── docker-compose.yml           # Unified local stack (:8080 Maps, :7000 OpenSERP, :8081 Reacher)
│   ├── README.md                    # Service port map & quick commands
│   └── [7 cloned upstream repos]    # [GITIGNORED] Auto-cloned by workspace_manager.py --bootstrap
│
├── pipelines/                       # Tier 4B: Parameterized Python CLI Pipelines (Zero One-Off Scripts)
│   ├── config/settings.py           # Central paths, sequence IDs, thresholds & service URLs
│   ├── scraping/maps_lead_scraper.py
│   ├── enrichment/lead_enricher.py
│   ├── verification/multi_layer_verifier.py
│   ├── copy_engine/humanizer_and_bible_linter.py
│   ├── apollo_sync/sequence_cleaner_and_enroller.py
│   └── composio_sync/workspace_manager.py
│
├── docs/                            # Curated Deal Deliverables, Buyer Replies & CRM Playbooks
│   ├── AI_DATA_BUYERS_REPLIES.md    # Verbatim mirror of Responses Data Buyers Google Doc
│   ├── FRAG_Games_Codebase_Portfolio.pptx  # [GIT LFS] 241.4 MB visual & technical portfolio deck
│   ├── FRAG_Games_Unity_Codebase_Overview.md
│   ├── FRAG_Games_Unity_Repository_Metrics.xlsx
│   ├── Bitbucket_Project_Stats-1.xlsx
│   ├── RINGASSIST_OUTREACH_DOCUMENTATION.md
│   ├── ringassist-hubspot/          # 6-part HubSpot CRM architecture & SOPs
│   └── ringassist-notion/           # 6-part Notion workspace architecture & SOPs
│
└── data/                            # Structured Campaign Data (Curated Committed; Raw Scrapes Ignored)
    ├── ai_data_buyers/              # [COMMITTED] Verified Batch 1 & Batch 2 AI buyer CSVs + sent logs
    ├── daily_batches/               # [COMMITTED] Dated verified hotel & restaurant batches
    ├── verified_batches/            # [COMMITTED] Master verified RingAssist CSV/XLSX datasets
    ├── clinics/                     # [COMMITTED] Clean/verified clinic lists (clinics/raw/ is gitignored)
    ├── hotels/                      # [COMMITTED] Clean Europe hotel lists (hotels/raw/ is gitignored)
    ├── restaurants/                 # [COMMITTED] Clean Europe restaurant lists (restaurants/raw/ ignored)
    ├── enriched/                    # Working enriched outputs prior to verification
    ├── raw_maps/                    # [GITIGNORED] Raw Google Maps CSV dumps
    └── cache/                       # [GITIGNORED] Local MX & BounceBan JSON caches
```

---

## 5. CLI Pipelines Reference: Everything You Can Run

> **Anti-Sprawl Rule (`ADR-002`):** Numbered one-off scripts (`apply_batch_1..43.py`) and loose root `.py`/`.csv` files are banned. Every operation runs through the 6 parameterized CLI pipelines below.

### 5.1 Multi-Vertical Google Maps Lead Scraper
- **Script:** [`pipelines/scraping/maps_lead_scraper.py`](pipelines/scraping/maps_lead_scraper.py) (`SPEC-01`)
- **What it does:** Geocodes any target city via OpenStreetMap Nominatim, dispatches a job to the local Dockerized Google Maps Scraper (`http://localhost:8080`), strips noisy Maps metadata, optionally crawls websites for Instagram/Facebook/LinkedIn links (`--socials`), and writes timestamped CSVs into `data/raw_maps/`.
- **Commands:**
  ```bash
  # Scrape boutique hotels in Dublin with social links
  python pipelines/scraping/maps_lead_scraper.py \
    --query "boutique hotels in Dublin" \
    --city "Dublin, Ireland" \
    --vertical hotels \
    --depth 5 \
    --socials

  # Scrape cosmetic & dermatology clinics in Sydney
  python pipelines/scraping/maps_lead_scraper.py \
    --query "cosmetic dermatology clinics in Sydney" \
    --city "Sydney, Australia" \
    --vertical dental \
    --depth 5 \
    --socials

  # Multi-keyword batch file via underlying kit runner
  python services/google-maps-scraper-kit/scripts/scrape.py \
    --keywords-file services/google-maps-scraper-kit/examples/queries.example.txt \
    --city "Toronto, Canada" \
    --output data/raw_maps/toronto_clinics.csv
  ```

### 5.2 Zero-Credit Website & Decision-Maker Enricher
- **Script:** [`pipelines/enrichment/lead_enricher.py`](pipelines/enrichment/lead_enricher.py) (`SPEC-03`)
- **What it does:** Extracts the exact corporate root domain (never fabricates domains), crawls `/`, `/contact`, `/contact-us`, `/about`, and `/about-us` to harvest live published emails when missing from Maps, prioritizes on-domain addresses (`@<corporate_domain>`), generates a vertical-specific operational pain opener (`custom_pain_opener`), and saves to `data/enriched/`.
- **Command:**
  ```bash
  python pipelines/enrichment/lead_enricher.py \
    --input-csv data/raw_maps/hotels_dublin_ireland_20261202.csv \
    --vertical hotels
  ```

### 5.3 6-Layer Zero-Bounce Email Verification Waterfall
- **Script:** [`pipelines/verification/multi_layer_verifier.py`](pipelines/verification/multi_layer_verifier.py) (`SPEC-02`, `ADR-004`)
- **Why this exists:** Apollo frequently marks catch-all corporate domains (`@accor.com`, `@hilton.com`, `@fourseasons.com`, `@rotana.com`, `.com.au`/`.ae` clinics) and synthesized `first.last@` guesses behind `Mimecast` / `Proofpoint` as `"verified"`—causing `5–15%` hard bounces. Our 6-Layer Waterfall enforces a **`<2.0%` hard-bounce ceiling (target `<0.5%`)**:
  1. **Layer 1 — Syntax, Role/Vendor Trap Filter & Google DoH MX/Gateway Fingerprinting:** Rejects `noreply@`, `postmaster@`, `privacy@`, `dpo@`, `billing@`, `hr@`, `accounts@`, `wixpress.com`, `sentry.io`, and dead/null MX domains; fingerprints `m365`, `google_workspace`, `mimecast`, `proofpoint`, `barracuda`, `mailinblack`, `zoho`, or `custom_smtp`.
  2. **Layer 2 — Microsoft 365 Passive Enumeration (`GetCredentialType`):** Passively queries Entra ID without sending an email:
     - `IfExistsResult == 0` -> **Mailbox definitively exists** (`m365_verified_exists` — safely rescues valid M365 contacts even on catch-all domains!).
     - `IfExistsResult == 1` (`ThrottleStatus == 0`) -> **Mailbox does NOT exist** (`m365_nonexistent_mailbox` — blocks guaranteed `550 5.1.10` hard bounces!).
  3. **Layer 3–5 — Local SMTP & Disposable Verifiers (`:8081` Reacher, `:8082` Truemail, `:8083` Go Email Verifier):** Checks non-catchall SMTP reachability and disposable status when containers are running.
  4. **Layer 6 — BounceBan Cache + Live-Website HTML Attestation (`--check-web`):** Checks `data/cache/bounceban_cache.json` and optionally verifies whether the exact email string appears verbatim on the company's live website. Any unattested catch-all or `Mimecast`/`Proofpoint`/`Barracuda`/`Mailinblack` guess is strictly marked `safe_to_send = False`.
- **Commands:**
  ```bash
  # Verify a single email address with live website attestation
  python pipelines/verification/multi_layer_verifier.py \
    --email "reservations@shelbourne.ie" \
    --website "https://www.theshelbourne.com" \
    --check-web

  # Verify an entire enriched CSV -> outputs to data/verified_batches/
  python pipelines/verification/multi_layer_verifier.py \
    --input-csv data/enriched/enriched_hotels_dublin.csv \
    --check-web
  ```

### 5.4 Copy & Deliverability Gate (`email-marketing-bible` + `humanizer`)
- **Script:** [`pipelines/copy_engine/humanizer_and_bible_linter.py`](pipelines/copy_engine/humanizer_and_bible_linter.py) (`SPEC-06`, `ADR-005`)
- **What it enforces programmatically:**
  - **From `CosmoBlk/email-marketing-bible` (v2.8.4):**
    - Hard-bounce circuit breaker (`>=2.0%` triggers mandatory stop & catch-all audit).
    - Cold email length (`50–125` words for regular steps; `30–95` words for breakup steps).
    - Subject line hygiene (`<=7` words, zero fake `Re:`/`Fwd:` on cold Step 1, zero ALL-CAPS or `!`).
    - Link & attachment rules (`<=2` URLs including opt-out on Step 1; **zero attachments on cold Step 1**).
    - Mandatory opt-out instruction (`unsubscribe` / `opt out`) + Validity Heatwave synthetic-warmup warning.
  - **From `blader/humanizer` (v4.0.0 — 26 Anti-AI Slop Rules):**
    - Blocks AI vocabulary (`delve`, `tapestry`, `seamless`, `game-changer`, `cutting-edge`, `revolutionary`, `leverage`, `streamline`, `pivotal`, `testament`, `underscores`, `foster`, `synergy`, `holistic`, `robust`, `transformative`, `elevate`, `supercharge`, `landscape`, etc.).
    - Blocks chatbot/sycophantic openers (*"I hope this email finds you well"*, *"In today's fast-paced..."*), negative parallelisms (*"It's not just X; it's Y"*), copula avoidance (*"serves as"*), superficial `-ing` tail clauses, `>1` em-dash (`—`), and B2B emojis.
- **Commands:**
  ```bash
  # Run built-in pass/fail verification suite
  python pipelines/copy_engine/humanizer_and_bible_linter.py --self-test

  # Lint a cold Step 1 draft before enrolling or sending
  python pipelines/copy_engine/humanizer_and_bible_linter.py \
    --subject "Missed front-desk calls at The Shelbourne" \
    --body-file draft_step1.txt \
    --step 1 \
    --bounce-rate 0.006
  ```

### 5.5 Apollo Pre-Enrollment Gate & Sequence Auditor
- **Script:** [`pipelines/apollo_sync/sequence_cleaner_and_enroller.py`](pipelines/apollo_sync/sequence_cleaner_and_enroller.py) (`SPEC-04`)
- **What it does:** Combines deduplication, 6-Layer email verification, and Step 1 copy linting into a single pre-enrollment gate, exporting strictly `safe_to_send == True` contacts to `data/verified_batches/apollo_ready_<sequence>_<batch>.csv`.
- **Commands:**
  ```bash
  # Inspect registered Apollo sequences, IDs, and sender workspaces
  python pipelines/apollo_sync/sequence_cleaner_and_enroller.py --status

  # Gate & export a 100%-verified batch for the Dental Clinics sequence
  python pipelines/apollo_sync/sequence_cleaner_and_enroller.py \
    --input-csv data/enriched/enriched_dental_sydney.csv \
    --sequence dental \
    --subject "Missed patient calls at {{company}}" \
    --body-file dental_step1.txt
  ```

### 5.6 Workspace Bootstrap & Health Inspector
- **Script:** [`pipelines/composio_sync/workspace_manager.py`](pipelines/composio_sync/workspace_manager.py) (`SPEC-05`)
- **Commands:**
  ```bash
  # Full idempotent setup on a new machine
  python pipelines/composio_sync/workspace_manager.py --bootstrap --composio-key <TEAM_COMPOSIO_API_KEY>

  # Check MCP config, installed skills/repos, live Docker ports, sequences & Google asset IDs
  python pipelines/composio_sync/workspace_manager.py --status
  ```

---

## 6. Docker Microservices & Knowledge Repos (`services/`)

Managed via [`services/docker-compose.yml`](services/docker-compose.yml) and auto-cloned by `--bootstrap`:

| Service Directory | Upstream Repo | Local Endpoint | Container Name | Purpose |
| :--- | :--- | :--- | :--- | :--- |
| `google-maps-scraper-kit/` | `Mahanaicoach/google-maps-scraper-kit` + `gosom/google-maps-scraper` | `http://localhost:8080` | `ringassist-gmaps-scraper` | Local Web/API Google Maps lead extractor (`-web`, `1 GB` shm, bound to `127.0.0.1`). |
| `openserp/` | `karust/openserp` | `http://localhost:7000` | `ringassist-openserp` | Zero-credit Google/Bing/DuckDuckGo SERP API for decision-maker & buyer discovery. |
| `reacher/` | `reacherhq/check-if-email-exists` | `http://localhost:8081` | `ringassist-reacher` | Rust SMTP reachability, catch-all & disposable mailbox verifier (`--profile verifiers`). |
| `truemail/` | `truemail-rb/truemail` | `http://localhost:8082` | Optional | Ruby DNS/MX/SMTP validation reference repo. |
| `email-verifier/` | `umuterturk/email-verifier` | `http://localhost:8083` | Optional | Go concurrent DNS/MX/catch-all verifier repo. |
| `email-marketing-bible/` | `CosmoBlk/email-marketing-bible` | Local Knowledge Repo | — | Cold-email & deliverability reference (also committed in `.agents/skills/email-marketing-bible/`). |
| `humanizer/` | `blader/humanizer` | Local Knowledge Repo | — | 26-pattern anti-AI writing reference (also committed in `.agents/skills/humanizer/`). |

---

## 7. Connected Mailboxes, Apollo Sequences & Google Workspace Assets

All live external IDs are maintained in [`registries/`](registries/):

### 7.1 Sender Mailboxes & MCP Routing ([`registries/mailboxes.md`](registries/mailboxes.md))
| Mailbox | Owner | Apollo MCP Access | Composio Gmail / Docs IDs | Active Role |
| :--- | :--- | :--- | :--- | :--- |
| `widad@ring-assist.net` | Widad Kamran | Native `apollo` MCP (`mailbox: 6a9394946545a1001850bc02`) | `gmail_mysis-limber` (`widad-ringassist`) + `googledocs_larigo-mother` | `Hotels Reachouts` (`55/day`), `Restaurant` (`55/day`), & Enterprise AI Data Buyers threads |
| `ubaidullah@ring-assist.net` | Ubaidullah Ismail | Composio `apollo` (`apollo_kitter-avives` / `ubaidullah_ringassist`) | `gmail_burgoo-stull` (`ubaidullah_gmail`) | `Dental Clinics` (`6b02b2091046f80020844afa`) & clinic outreach |

> **Deliverability Note:** Never run synthetic warmup pools (e.g., `TrulyInbox`) concurrently on mailboxes actively sending cold sequences—Validity's **Heatwave** model flags synthetic warmup traffic (`SPEC-06`).

### 7.2 Master Google Workspace Assets ([`registries/sheets-and-docs.md`](registries/sheets-and-docs.md))
- **Responses Data Buyers (Live Google Doc):** [`1vDBn4Ohlo2i1htc8wOv9mZw_6lm0jAAfmpA9zMWLKrs`](https://docs.google.com/document/d/1vDBn4Ohlo2i1htc8wOv9mZw_6lm0jAAfmpA9zMWLKrs/edit?usp=sharing) — Canonical tracker of all inbound AI Lab, Foundry & Aggregator replies (`21+` active companies), mirrored verbatim in [`docs/AI_DATA_BUYERS_REPLIES.md`](docs/AI_DATA_BUYERS_REPLIES.md).
- **AI Data Buyers Master Directory (Google Sheet):** [`1EENsjaT5utXOFve55FN4_eNIa3vLGRIj2jrOzD9BH7U`](https://docs.google.com/spreadsheets/d/1EENsjaT5utXOFve55FN4_eNIa3vLGRIj2jrOzD9BH7U/edit?usp=sharing) — `6` tabs (`AI Labs`, `Data Aggregators`, `AI Foundries`, `AI Labs 2`, `Data Aggregators 2`, `AI Foundries 2`).
- **FRAG Games Visual Portfolio & Gameplay Deck (Google Slides):** [`1FGW2cLUngkeb_LSBdn17TiOIS8iSeXe4OGc9RpNoIho`](https://docs.google.com/presentation/d/1FGW2cLUngkeb_LSBdn17TiOIS8iSeXe4OGc9RpNoIho/edit#slide=id.frag_intro_2026).
- **Calendly & Buyer Supplier Portals:** Tracked in [`registries/calendly-and-links.md`](registries/calendly-and-links.md) (`https://calendly.com/widad-ring-assist`, `https://calendly.com/shehriyar`, Handshake AI, Pewter Data, micro1, SourceX, Turing Ironclad MNDA, Datarade, Polyshares).

---

## 8. Curated Datasets & Deal Deliverables (`data/` & `docs/`)

### Committed Verified Datasets (`data/`)
- **[`data/ai_data_buyers/`](data/ai_data_buyers/):** `ai_data_buyers_outreach_ready.csv` (Batch 1), `ai_data_buyers_batch2_150_verified.csv` (Batch 2 — `150` companies, `0` catch-alls), `ai_data_buyers_upgraded_decision_makers.csv`, and wave/followup dispatch logs.
- **[`data/verified_batches/`](data/verified_batches/):** Deduplicated verified & cleaned RingAssist datasets (`Ringassist.xlsx`, `RingAssist_Restaurant_Leads.xlsx`, `Ringassist - Deep Verified Restaurants.csv`, `Ringassist - Validated Restaurants - Programmatic.csv`, `Ringassist - Perfect Restaurant Leads.csv`, `Ringassist - Global Master Restaurant Leads.csv`, `Ringassist - New MENA Oceania Hotel Leads.csv`, Australia & OKC cleaned batches).
- **[`data/daily_batches/`](data/daily_batches/):** Dated verified hotel and restaurant enrollment batches.
- **[`data/clinics/`](data/clinics/), [`data/hotels/`](data/hotels/), [`data/restaurants/`](data/restaurants/):** Clean regional CSVs (`clean_australia.csv`, `clean_mena.csv`, `verified_dental_leads_ready.csv`, `clean_europe_hotels.csv`, `clean_europe_restaurants.csv`), verified Apollo contact sets, and Google Sheets sync batches (`sheets_batches/`). Raw multi-hundred-MB Maps dumps (`*/raw/`) stay gitignored locally.

### Committed Deal Deliverables & Playbooks (`docs/`)
- **[`docs/FRAG_Games_Codebase_Portfolio.pptx`](docs/FRAG_Games_Codebase_Portfolio.pptx)** *(Git LFS — `241.4 MB`)*: Full FRAG Games codebase & visual portfolio presentation.
- **[`docs/FRAG_Games_Unity_Codebase_Overview.md`](docs/FRAG_Games_Unity_Codebase_Overview.md)** & **[`docs/FRAG_Games_Unity_Repository_Metrics.xlsx`](docs/FRAG_Games_Unity_Repository_Metrics.xlsx)**: Technical title-by-title manifest and Bitbucket Git/LFS metrics shared in Step 2 follow-ups and buyer threads.
- **[`docs/AI_DATA_BUYERS_REPLIES.md`](docs/AI_DATA_BUYERS_REPLIES.md)**: Version-controlled verbatim log of every AI Data Buyer email reply, calendar invite, and meeting summary.
- **[`docs/ringassist-hubspot/`](docs/ringassist-hubspot/)** & **[`docs/ringassist-notion/`](docs/ringassist-notion/)**: Complete 6-module CRM workspace maps, database schemas, workflows, AI agent specs, and maintenance SOPs.

---

## 9. Repo-Scoped AI Agent Skills (`.agents/skills/`)

All `11` skills below are committed directly inside [`.agents/skills/`](.agents/skills/) so every teammate's AI agent has identical capabilities out of the box:

| Skill | Path | When to Use |
| :--- | :--- | :--- |
| `email-marketing-bible` | `.agents/skills/email-marketing-bible/SKILL.md` | Cold email copy, sequence architecture, DKIM/SPF/DMARC, warmup rules & `<2%` bounce governance. |
| `humanizer` | `.agents/skills/humanizer/SKILL.md` | Stripping 26 patterns of AI-sounding prose from outbound emails, follow-ups, decks & docs. |
| `google-maps-scraper` | `.agents/skills/google-maps-scraper/SKILL.md` | Scraping local business leads via `http://localhost:8080` into `data/raw_maps/`. |
| `outreach-system-architect` | `.agents/skills/outreach-system-architect/SKILL.md` | Maintaining the 4-Tier spec-driven outreach & memory architecture. |
| `slides` | `.agents/skills/slides/SKILL.md` | Building strategic HTML/Chart.js pitch decks (e.g., RingAssist medical/clinic pitch deck). |
| `brand` | `.agents/skills/brand/SKILL.md` | Enforcing RingAssist brand voice, messaging frameworks & visual consistency. |
| `design-system` | `.agents/skills/design-system/SKILL.md` | Token architecture (primitive -> semantic -> component) & slide layout specs. |
| `design` / `banner-design` / `ui-styling` / `ui-ux-pro-max` | `.agents/skills/*/SKILL.md` | Landing page sections (e.g., `ringassist.io/medical`), marketing banners & UI components. |

---

## 10. Standard Operating Playbooks (Day-to-Day Workflows)

### Playbook A: Launching a New Regional Voice AI Lead Batch
1. **Scrape:** Run `maps_lead_scraper.py` with `--query`, `--city`, `--vertical`, and `--socials` -> outputs to `data/raw_maps/`.
2. **Enrich:** Run `lead_enricher.py --input-csv ... --vertical ...` -> extracts corporate domains, crawls missing site emails, and builds `custom_pain_opener` into `data/enriched/`.
3. **Lint Copy:** Run `humanizer_and_bible_linter.py` on the sequence's Step 1–6 templates until `"passed": true` with `0` issues.
4. **Verify & Gate:** Run `sequence_cleaner_and_enroller.py --input-csv ... --sequence ...` (or `multi_layer_verifier.py --check-web`) -> saves `100%` `safe_to_send == True` leads into `data/verified_batches/`.
5. **Enroll & Log:** Enroll only `safe_to_send == True` contacts into the target Apollo sequence (`Hotels Reachouts`, `Restaurant`, or `Dental Clinics`) and record the batch metrics in [`memory/OUTREACH_LEDGER.md`](memory/OUTREACH_LEDGER.md).

### Playbook B: Auditing & Lowering Sequence Bounce Rates (`<2%` Gate)
Apollo computes cumulative bounce rate as `unique_bounced / (unique_delivered + unique_bounced)`. Whenever auditing sequence health:
1. **Stop Risky Active Contacts Immediately:** Query active contacts in Apollo + recent `mailer-daemon` bounces in Gmail (`widad@ring-assist.net` & `ubaidullah@ring-assist.net`). Stop any contact on an unattested catch-all domain, synthesized `Mimecast`/`Proofpoint` domain, `m365_nonexistent_mailbox` (`IfExistsResult == 1`), dead MX, or prior Gmail bounce (use native Apollo MCP for Widad's workspace; Composio `/emailer_campaigns/remove_or_stop_contact_ids` for Ubaidullah's workspace).
2. **Grow the Clean Denominator:** Top up the sequence exclusively with 6-Layer-verified contacts (`<1%` marginal bounce) so `unique_delivered` grows cleanly.

### Playbook C: Handling Enterprise AI Data Buyer Replies (`ADR-006`)
1. Pull new inbound threads, calendar invites, and meeting notes on `widad@ring-assist.net` via Composio Gmail.
2. Append every new reply **verbatim** (with UTC timestamp, sender email, action links, and `#inbox/<messageId>` link) to **both** [`docs/AI_DATA_BUYERS_REPLIES.md`](docs/AI_DATA_BUYERS_REPLIES.md) and the live [Responses Data Buyers Google Doc](https://docs.google.com/document/d/1vDBn4Ohlo2i1htc8wOv9mZw_6lm0jAAfmpA9zMWLKrs/edit), then verify via `GOOGLEDOCS_GET_DOCUMENT_PLAINTEXT`.
3. Lint outbound buyer responses through `humanizer_and_bible_linter.py`, apply the **FRAG Games vs. RingAssist NDA entity split**, and CC `shehriyar@fraggames.com`, `widad@ring-assist.net`, and `ubaidullah@ring-assist.net`.

---

## 11. Governance Rules & Cross-Session Memory Protocol (`ADR-001`–`ADR-006`)

Every human teammate and AI session operating in this repo follows [`AGENTS.md`](AGENTS.md):

1. **Boot First (`Phase A`):** Always inspect [`memory/CURRENT_STATE.md`](memory/CURRENT_STATE.md), [`memory/DECISIONS.md`](memory/DECISIONS.md), [`memory/OUTREACH_LEDGER.md`](memory/OUTREACH_LEDGER.md), and [`registries/`](registries/) before modifying campaigns or scripts.
2. **Respect Locked ADRs (`Phase B`):**
   - `ADR-001`: Dual-Engine scope (Voice AI SaaS + Enterprise AI Data Licensing).
   - `ADR-002`: 4-Tier directory structure & zero root file sprawl / zero one-off batch scripts.
   - `ADR-003`: Repo-scoped MCP config isolation (`.mcp.json` gitignored, templated in `mcp_config.example.json`).
   - `ADR-004`: Mandatory 6-Layer email verification (`safe_to_send == True`; zero unattested catch-alls).
   - `ADR-005`: Mandatory `email-marketing-bible` + `humanizer` pre-send copy gate.
   - `ADR-006`: Live verbatim sync between `docs/AI_DATA_BUYERS_REPLIES.md` and Google Doc `1vDBn4Ohlo2i1htc8wOv9mZw_6lm0jAAfmpA9zMWLKrs`.
3. **Log Before Shutdown (`Phase C`):** Update `memory/CURRENT_STATE.md`, `memory/OUTREACH_LEDGER.md`, `registries/*.md`, and add a session journal in `memory/sessions/YYYY-MM-DD-session-NNN.md` before committing and pushing so the next teammate starts with 100% up-to-date context.
