# RingAssist Notion Workspace — README

Everything you need to use the RingAssist Operating System in Notion: where things live, what each database is for, how data flows, and how AI agents should work with it.

## What is RingAssist?

RingAssist is an AI phone-answering assistant for small businesses — primarily restaurants — that answers every call 24/7, books reservations, takes takeout orders, and handles FAQs so staff can focus on guests. This Notion workspace is the operating system that runs the business: leads, outreach, deals, customers, product, and operations.

## Quick start

1. **Get oriented** — read `01-workspace-map.md` for the full page/database hierarchy.
2. **Ingest new data** — read `02-databases.md` for each database's schema and exactly how to add rows.
3. **Start outreach** — read `03-workflows.md` and `04-outreach-playbook.md` for the lead → outreach → deal flow and the restaurant cadence.
4. **Delegate to an AI agent** — read `05-ai-agents.md` for which Notion tools to use and the rules agents must follow.
5. **Keep it running** — read `06-sop-and-maintenance.md` for the weekly/monthly rhythm.

## Document index

| File | Contents |
|---|---|
| `README.md` | This file — overview + quick start |
| `01-workspace-map.md` | Full workspace hierarchy: hubs, pages, databases, IDs |
| `02-databases.md` | Every database: schema, purpose, ingest rules |
| `03-workflows.md` | End-to-end data flows (lead → customer → testimonial) |
| `04-outreach-playbook.md` | Cadence, channels, messaging sequences, tools |
| `05-ai-agents.md` | How AI agents use the workspace (MCP tools, do/don't) |
| `06-sop-and-maintenance.md` | Weekly/monthly review rhythm + housekeeping |

## Current state (2026-08-14)

- 6 hubs, 18 databases, 6 new pages/databases added during setup.
- 883 leads in Leads & CRM (399 pre-existing + 484 ingested from the existing database on 2026-08-14; all `New`; 12 source-import duplicates archived):
  - ICP 4a — Restaurant Independent: **671**
  - ICP 4b — Restaurant Small Group: **61**
  - ICP 4c — Restaurant Multi-Unit/Chain: **53**
  - ICP 5 — Hotels: **98**
- Messaging Library has complete 6-touch sequences for 4a, 4b, and 4c (Email 1–4, LinkedIn Connect, LinkedIn DM, Call Script, Voicemail).
- Reference data seeded: ICP Database (6 profiles), Objection Library (5 objections with responses), AI Prompt Library (7 prompts), Competitor Database (5 competitors), Support/Roadmap/OKRs (starter rows).

## One manual step needed

The 4 linked views on the Home Dashboard are still titled "Untitled". The Notion API cannot rename linked (child database) view titles, so rename them manually in the UI:

| View | Rename to |
|---|---|
| Untitled (Leads & CRM) | **View of Leads & CRM** |
| Untitled (Deal Pipeline) | **View of Deal Pipeline** |
| Untitled (Content Engine) | **View of Content Engine** |
| Untitled (Weekly KPI) | **View of Weekly KPI Dashboard** |

To rename: click the view title above the table → rename → press Enter.