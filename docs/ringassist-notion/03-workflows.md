# RingAssist Data Workflows

How data flows through the operating system, from first lead to case study.

## End-to-end flow

```
Leads & CRM ──qualify──▶ Deal Pipeline ──demo──▶ Meetings ──win──▶ Testimonials & Case Studies
      │                      │                      │
      │                      └──▶ Outreach Tracker   └──▶ Support (post-sale)
      ▼
   Outreach Tracker ◀── Messaging Library (copy) ◀── ICP Database (targeting)
```

## Workflow 1 — Lead intake

**Goal:** Every new prospect is in Leads & CRM with correct ICP and status.

1. Add a row in **Leads & CRM** (name/company, contact info).
2. Set `ICP` from **ICP Database** values (4a/4b/4c restaurants are primary).
3. Keep `Status = New` until first touch; set to `Contacted` when outreach starts.
4. Agents: never guess ICP — read the ICP Database if unsure.

## Workflow 2 — Outreach

**Goal:** Execute the restaurant cadence and log every touch.

1. Select leads (currently 883, all `New`; 671 are 4a, 98 are ICP 5 hotels).
2. Pull copy from **Messaging Library** for the right ICP + sequence step (Touch 1–6).
3. Fire the touch (email / LinkedIn / call) and log one row in **Outreach Tracker** linking the `Lead`, `Outcome`, and notes.
4. On positive signal (reply / meeting request), move the lead to `Qualified` and create a **Deal Pipeline** row.
5. Mark winning copy in **Messaging Library** as `Winning` and record `Reply Rate %`.

Full cadence details in `04-outreach-playbook.md`.

## Workflow 3 — Deal management

**Goal:** Every qualified opportunity tracked through to a decision.

1. Create a **Deal Pipeline** row when a lead qualifies: `Stage`, `Value`, `Owner`, `Next Step`.
2. Book demos → create a **Meetings** row (link `Lead`, set `Date`).
3. After the meeting, set `Decision` (Moving Forward / Needs Follow-up / Not a Fit / TBD).
4. Update pipeline `Stage` and `Next Step` after every interaction.
5. On close: mark won/lost. For lost deals, record `Lost Reason` and feed learnings back into the **Objection Library**.

## Workflow 4 — Customer success & support

**Goal:** Post-sale support is captured and product gaps reach the roadmap.

1. Customer asks for help → create a **Support** row (Type, Status, Priority, Created).
2. Resolve → set `Resolved` + update Notes.
3. Recurring issues or feature wishes → create a **Feedback & Feature Requests** row.
4. Weekly: use the **Feature Brainstorm** prompt (AI Prompt Library) to cluster feedback into **Roadmap** candidates; link feedback rows via `Linked Feedback`.

## Workflow 5 — Proof & content

**Goal:** Convert happy customers into testimonials and content.

1. From closed deals, request a testimonial → create a **Testimonials & Case Studies** row (`Status = Requested`).
2. Fill `Problem`, `Before`, `After`, `ROI / Metrics` with the customer.
3. Get approval → `Status = Published`.
4. Repurpose into **Content Engine** ideas; track performance (`Views`, `Shares`, `Leads Generated`).

## Workflow 6 — Weekly & monthly review

**Goal:** Metrics and objectives are reviewed on a rhythm (see `06-sop-and-maintenance.md`).

1. Fill **Weekly KPI Dashboard** with the week's numbers.
2. Open the **Weekly Review** template; go through leads, outreach results, pipeline, support, experiments.
3. Update **OKRs** progress + status.
4. Monthly: run the **Monthly Review** template, refresh **Competitor Database** notes, revisit **Roadmap** priorities.