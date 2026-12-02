# RingAssist HubSpot SOP & Maintenance

The weekly and monthly rhythm that keeps the operating system current. Mirrors `docs/ringassist-notion/06-sop-and-maintenance.md`.

## Weekly rhythm

**Cadence:** Every Monday morning, ~30 minutes.

1. **KPIs** — Pull HubSpot numbers for the week: companies/contacts added, activity (Calls/Emails/Tasks) logged, deals created, tickets opened/closed. Cross-check against the Notion Weekly KPI Dashboard.
2. **Pipeline** — Walk **Deals**: advance `dealstage`, update notes; flag stale deals (>2 weeks no contact).
3. **Outreach** — Confirm every touch is logged in HubSpot (Task / Call / Email). Compare reply rate per sequence version; promote winners (keep old versions — never delete tested copy).
4. **Support** — Review new **Tickets**; resolve and set the resolution stage.
5. **Experiments** — Update the Notion Experiment Database: Next Action (Keep/Scale/Iterate/Kill), Results, Lessons.
6. **OKRs** — Update `Progress %` and `Status` on current-quarter OKRs (Notion), referencing HubSpot activity.
7. **Roadmap** — Confirm priorities with latest feedback; bump priorities in the Notion Roadmap.

## Monthly rhythm

**Cadence:** First working day of the month, ~1 hour.

1. **Full funnel review** — Leads added → contacted → qualified → demos → closed (win rate, cycle time) from HubSpot.
2. **Revenue** — Closed revenue vs. OKRs; pipeline coverage for the next 2 quarters (from Deals).
3. **Product** — Cluster Feedback & Feature Requests (Tickets/notes or Notion) into Roadmap candidates via the Feature Brainstorm prompt. Re-prioritize P0/P1/P2.
4. **Competitive** — Refresh Competitor Database notes (Notion); revisit ICP assignments when market shifts.
5. **Content** — Review Content Engine: publish what's Ready, archive stale ideas, repurpose top performers.
6. **Testimonials** — Request new ones from recently closed customers; mark approved ones Published.
7. **Housekeeping** — Archive junk records; validate ICP assignments; update these docs (`docs/ringassist-hubspot/`); backfill the typed custom fields if desired.

## Housekeeping rules

- Archive empty/junk records instead of hard-deleting — duplicates, test records, and no-description strays (`340379406066`, `340365008580`).
- Keep sequence/email versions; never delete tested copy.
- Keep **Company** as the single source of truth for prospects; link Contacts and activity objects (Call/Email/Task/Meeting/Note/Ticket) to the right company.
- The `description` string is the current source of truth for ICP / tier / status / source — keep it in the standard format when editing. Optionally backfill `icp` / `source` / `priority_tier` custom fields over time so tooling can filter on typed fields.
- Update `02-databases.md` whenever a schema convention changes.
- Record all learnings (win/loss reasons, objection effectiveness) in the Objection Library / Reference Library notes.

## Pending cleanup items

1. **Archive 10 duplicate companies** — listed in `01-workspace-map.md` (`340363122375`, `34033947283`, ...). The user must archive these — agent cannot hard-delete, and archiving is fastest in the HubSpot UI.
2. **Review near-miss name variants** — Raven, Hatch, Raising Cane's, Braum's, Sidecar, Bricktown Brewery, Jimmy's Egg. Some are legitimate same-brand locations; some may be duplicates. See `01-workspace-map.md`.
3. **Reference Library notes** — 28 planned notes on company `340394944215` were **not** written (source file `/mnt/files/reference_extract.json` lost in a 2026-08-15 sandbox reset). Decide: reconstruct from `docs/ringassist-notion/` reference content vs. skip.
4. **(Optional) Backfill custom fields** — populate `icp`, `source`, `priority_tier` on companies from `description` text so reports/filters can use typed fields. (~140 records still carry the legacy generic `ICP: ICP 4 - Restaurants` label.)

## Ownership

| Area | Owner | Cadence |
|---|---|---|
| Outreach + activity logging | Sales | Daily/Weekly |
| Deals + Meetings | Sales | Weekly |
| Tickets (Support) + Feedback | CS/Founder | Weekly |
| Roadmap + Experiments | Product/Founder | Weekly |
| KPIs + OKRs + Reviews | Founder | Weekly/Monthly |

## Manual steps (not API-able)

- Archiving duplicate/junk companies in the HubSpot UI is fastest done in-app (bulk archive).
- Custom-property backfill is scriptable via the API but must be user-confirmed first (`hubspot_manage_crm_objects` enforces confirmation).
- HubSpot Dashboard widgets to mirror Notion KPIs must be built in the UI.
- Renaming Home Dashboard linked views (if any) must be done in the UI.