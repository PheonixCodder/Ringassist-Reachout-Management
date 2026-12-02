# RingAssist HubSpot Portal — README

Everything you need to use the RingAssist Operating System in HubSpot: where things live, what each object is for, how data flows, and how AI agents should work with it. This is the HubSpot mirror of the Notion workspace (`docs/ringassist-notion/`).

## What is RingAssist?

RingAssist is an AI phone-answering assistant for small businesses — primarily restaurants — that answers every call 24/7, books reservations, takes takeout orders, and handles FAQs so staff can focus on guests. This HubSpot portal is the operating system that runs the business: leads, outreach, deals, customers, product, and operations.

## Portal facts

| Item | Value |
|---|---|
| Portal ID | `246976016` |
| Account type | STANDARD |
| Time zone | US/Eastern |
| Currency | USD |
| App domain | `app-na2.hubspot.com` |
| Owner | Muhammad Abdulahad (`sparksuccessdayly@gmail.com`, ownerId `96772212`) |
| Migration date | 2026-08-15 |

## Quick start

1. **Get oriented** — read `01-workspace-map.md` for the object/record layout.
2. **Understand the data model** — read `02-databases.md` for object schemas and the description-string convention (ICP / Priority Tier / Status / Source live in the company `description`).
3. **Start outreach** — read `03-workflows.md` and `04-outreach-playbook.md` for the lead → outreach → deal flow and the restaurant cadence.
4. **Delegate to an AI agent** — read `05-ai-agents.md` for which HubSpot MCP tools to use and the rules agents must follow.
5. **Keep it running** — read `06-sop-and-maintenance.md` for the weekly/monthly rhythm.

## Document index

| File | Contents |
|---|---|
| `README.md` | This file — overview + quick start |
| `01-workspace-map.md` | Portal layout: objects, key records, migration artifacts |
| `02-databases.md` | Every object: schema, purpose, the description-string convention |
| `03-workflows.md` | End-to-end data flows (lead → customer → testimonial) |
| `04-outreach-playbook.md` | Cadence, channels, messaging sequences, tools |
| `05-ai-agents.md` | How AI agents use the portal (MCP tools, do/don't) |
| `06-sop-and-maintenance.md` | Weekly/monthly review rhythm + housekeeping |

## Current state (2026-08-15)

- **Companies: 1,075** = 1 pre-existing ("HubSpot", created 2026-08-06) + 1,074 created during migration. 893 carry the `Migrated from RingAssist` description (883 via the name→id map + 10 flagged duplicates); 895 have any description; 180 have none; 182 lack the migration tag.
- **Priority tiers (in description text):** 632 ❄️ Cold / 176 🌤️ Warm / 85 🔥 Hot (= 893). ICP split: see `02-databases.md` (≈755 records carry specific ICP labels; ~140 still carry a legacy generic label).
- **Contacts: 722.** **Deals: 0** (no deal pipeline exists yet).
- **Reference Library** company created (`340394944215`, "RingAssist — Reference Library") with its description set; the 28 planned reference-library notes were **not** written (source file `reference_extract.json` was lost in a sandbox reset — see `06-sop-and-maintenance.md`).

## Manual steps needed

1. **Archive 10 duplicate companies** (the 10 flagged duplicates from migration — do **not** delete, archive them). Listed in `01-workspace-map.md`.
2. **Review near-miss name variants** flagged during the dedup review (Raven, Hatch, Raising Cane's, Braum's, Sidecar, Bricktown Brewery, Jimmy's Egg) — see `01-workspace-map.md`; decide whether any are true duplicates or legitimate same-brand locations.
3. **Backfill custom properties** (optional): `icp`, `source`, `priority_tier` exist as custom enum properties but are unpopulated — all values currently live only in the company `description`. Populate them when convenient, then point tooling at the real fields.