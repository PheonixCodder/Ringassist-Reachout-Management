# RingAssist SOP & Maintenance

The weekly and monthly rhythm that keeps the operating system current.

## Weekly rhythm (use the Weekly Review template)

**Cadence:** Every Monday morning, ~30 minutes.

1. **KPIs** — Fill the Weekly KPI Dashboard:
   - New Leads Added, Emails Sent, Reply Rate %, Meetings Booked
   - New Customers, Website Visitors, LinkedIn Followers, Referrals
2. **Pipeline** — Walk Deal Pipeline: advance `Stage`, update `Next Step` on every deal; flag stale deals (>2 weeks no contact).
3. **Outreach** — In Outreach Tracker, confirm every touch was logged. Compare reply rates per Messaging Library version; promote winners (`Winning` = true).
4. **Support** — Review new Support rows; clear resolved tickets (set `Resolved`).
5. **Experiments** — Update Experiment Database: `Next Action` (Keep/Scale/Iterate/Kill), `Results`, `Lessons`.
6. **OKRs** — Update `Progress %` and `Status` on current-quarter OKRs.
7. **Roadmap** — Confirm priorities with latest feedback; adjust Quarter/Priority.

## Monthly rhythm (use the Monthly Review template)

**Cadence:** First working day of the month, ~1 hour.

1. **Full funnel review** — Leads added → contacted → qualified → demos → closed (win rate, cycle time).
2. **Revenue** — Closed revenue vs. OKRs; pipeline coverage for next 2 quarters.
3. **Product** — Feedback & Feature Requests clustering into Roadmap (use the Feature Brainstorm prompt). Re-prioritize P0/P1/P2.
4. **Competitive** — Refresh Competitor Database `Notes / Updates` (pricing/news). Revisit positioning in ICP Database if needed.
5. **Content** — Review Content Engine: publish what's `Ready`, archive stale ideas, repurpose top performers.
6. **Testimonials** — Request new ones from recently closed customers; move approved ones to `Published`.
7. **Housekeeping** — Archive junk rows; validate lead ICP assignments; update the docs in `docs/ringassist-notion/`.

## Housekeeping rules

- Archive empty/junk rows instead of hard-deleting.
- Keep Messaging Library versions; never delete tested copy.
- Keep Leads & CRM as the single source of truth for prospects — other DBs link to it via relations.
- Update `02-databases.md` whenever a database schema changes.
- Record all learnings (win/loss reasons, objection effectiveness) back into Objection Library.

## Ownership

| Area | Owner | Cadence |
|---|---|---|
| Outreach + Outreach Tracker | Sales | Daily/Weekly |
| Deal Pipeline + Meetings | Sales | Weekly |
| Support + Feedback | CS/Founder | Weekly |
| Roadmap + Experiments | Product/Founder | Weekly |
| KPIs + OKRs + Reviews | Founder | Weekly/Monthly |

## Manual steps (not API-able)

- Renaming linked views on Home Dashboard (rename "Untitled" → proper names in UI).
- Adding select-option colors/previews in the UI if desired (options auto-create on row insert).