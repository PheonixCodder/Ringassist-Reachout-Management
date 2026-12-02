# RingAssist HubSpot Data Workflows

How data flows through the operating system, from first lead to case study, mapped onto HubSpot objects. Mirrors `docs/ringassist-notion/03-workflows.md`.

## End-to-end flow

```
Company ──qualify──▶ Deal ──demo──▶ Meeting ──win──▶ Testimonial (Note)
   │                    │                │
   │                    └──▶ Task/Call   └──▶ Ticket (post-sale)
   ▼
Task / Call / Email ◀── Sequences + Messaging Library (copy) ◀── description ICP (targeting)
```

## Workflow 1 — Lead intake

**Goal:** Every prospect is a Company record with correct ICP / tier / status in its `description`.

1. Create a **Company** (name, domain, description). 1,075 already exist (893 migrated).
2. Set ICP and tier in the `description` string (`ICP: ICP 4a - Restaurant Independent | Priority Tier: ❄️ Cold | Status: New | Source: Existing Database`).
3. Link existing **Contact(s)** to the company by HubSpot company ID (`num_associated_contacts` already non-zero on most).
4. Agents: never guess ICP — read the company `description` or the migrated map (`migrated_map_final.json`) if unsure.

## Workflow 2 — Outreach

**Goal:** Execute the restaurant cadence and log every touch.

1. Select targets from **Company** by `description` tier/ICP — currently 632 ❄️ Cold, 176 🌤️ Warm, 85 🔥 Hot.
2. Pull copy from the Notion Messaging Library (or HubSpot Sequences when configured) for the right ICP + touch (1–6).
3. Fire the touch (email / LinkedIn / call), then log a **Task** or **Call / Email** activity linked to the company/contact, with the outcome in notes (Sent / Opened / Replied / No Response / Booked).
4. On a positive signal (reply / meeting request), move the company to a **Deal** and create the opportunity.
5. Track reply rate per sequence version; promote winners (keep old versions, never delete tested copy).

Full cadence details in `04-outreach-playbook.md`.

## Workflow 3 — Deal management

**Goal:** Every qualified opportunity tracked through to a decision.

1. Create a **Deal** when a lead qualifies: `dealname`, `amount`, `dealstage`, notes. Currently 0 deals exist — the pipeline starts here.
2. Book demos → log a **Meeting** activity (associate the company/contact, set the date).
3. After the meeting, record the decision in a task note: Moving Forward / Needs Follow-up / Not a Fit / TBD.
4. Update `dealstage` and notes after every interaction.
5. On close: mark won/lost. For lost deals, record the lost reason and feed learnings into the Objection Library / Reference Library notes (see `01-workspace-map.md`).

## Workflow 4 — Customer success & support

**Goal:** Post-sale support is captured and product gaps reach the roadmap.

1. Customer asks for help → create a **Ticket** (subject, content, priority, stage).
2. Resolve → set the resolution stage + add notes.
3. Recurring issues or feature wishes → create a ticket/note tagged as feedback, or collect in the Notion Feedback & Feature Requests database.
4. Weekly: use the Feature Brainstorm prompt (AI Prompt Library / Reference Library) to cluster feedback into Roadmap candidates; link related feedback.

## Workflow 5 — Proof & content

**Goal:** Convert happy customers into testimonials and content.

1. From closed deals, request a testimonial → create a **Note** on the company (`Status = Requested`).
2. Fill Problem / Before / After / ROI with the customer in the note body.
3. Get approval → mark the note Published (or move to a Published list).
4. Repurpose into content ideas (Notion Content Engine); track performance (views, shares, leads).

## Workflow 6 — Weekly & monthly review

**Goal:** Metrics and objectives reviewed on a rhythm (see `06-sop-and-maintenance.md`).

1. Pull HubSpot numbers for the week: companies/contacts added, activities logged, deals created, tickets opened/closed.
2. Run the weekly review: leads, outreach results, pipeline, support, experiments.
3. Update OKR progress + status (Notion), cross-checking against HubSpot activity.
4. Monthly: run the monthly review, refresh competitor notes, revisit roadmap priorities, and archive junk records (see `06-sop-and-maintenance.md: pending cleanup`).