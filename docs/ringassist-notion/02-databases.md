# RingAssist Databases — Schemas, Purpose & Ingest Rules

18 databases across 6 hubs. Each entry lists the exact property names/types (case-sensitive — agents must match these exactly) and how to add data.

## Growth hub

### Leads & CRM
**Purpose:** Master list of every prospect. 883 rows exist (399 pre-existing + 484 ingested from the existing database on 2026-08-14, all `Status = New`; 12 source-import duplicates were archived on 2026-08-14).
- Ingest: add a row per prospect. Set `ICP` to one of `ICP 4a - Restaurant Independent`, `ICP 4b - Restaurant Small Group`, `ICP 4c - Restaurant Multi-Unit/Chain`, `ICP 5 - Hotels`, or other ICP values. Use `Status` to track `New → Contacted → Qualified → Closed`.

### Outreach Tracker
**Purpose:** Log every outreach touch (email/LinkedIn/call) per lead. Empty — populate as outreach runs.
- Key fields: `Lead` (relation → Leads & CRM), `Notes`, `Outcome` (select: Sent/Opened/Replied/No Response/Booked/…).
- Ingest rule: one row per touch; link `Lead` to the correct lead row.

### Content Engine
**Purpose:** Idea → publish pipeline for social/LinkedIn/blog content.
- Key fields: `Idea` (title), `Status` (Idea/Drafting/Ready/Scheduled/Published/Repurposed), `Topic`, `Category`, `Platform` (multi-select), `Author`, `Publish Date`, `Views`/`Comments`/`Shares`/`Leads Generated` (numbers).
- Note: two empty junk rows were archived during setup (2026-08-14).

### Messaging Library
**Purpose:** Curated, tested outreach copy. Contains complete 6-touch sequences for ICP 4a/4b/4c (Email 1–4, LinkedIn Connect, LinkedIn DM, Call Script, Voicemail). 24 populated rows.
- Key fields: `Name` (title), `Type` (Cold Email / LinkedIn Connect Note / LinkedIn DM / Call Script / Voicemail Script / Breakup Message), `ICP / Industry` (select), `Sequence Step` (Touch 1–6), `Body`, `Subject Line`, `CTA`, `Pain Point Addressed`, `Version`, `Winning` (checkbox), `Open Rate %`, `Reply Rate %`, `Positive Replies`.
- Ingest rule: when a new version wins, mark it `Winning`; never delete tested copy — add a new version instead.

### ICP Database
**Purpose:** Definitive profiles of who we sell to. 6 rows, all detailed.
- Rows: Restaurants Independent / Small Group / Multi-Unit-Chain (all `ICP 4 - Restaurants`), Medical Clinics (`ICP 2 - Secondary`), Real Estate (`ICP 3 - Secondary`), Small Businesses (`ICP 1 - Primary`).
- Key fields: `ICP Name` (title), `Priority` (select), `Pain`, `Goals`, `Current Solution`, `Objections`, `Where They Hang Out`, `Budget Range`, `Core Messaging`, `Decision Maker Title`.

## Customers hub

### Deal Pipeline
**Purpose:** Active sales opportunities. Empty — populate as leads qualify.
- Key fields: `Company` (relation → Leads & CRM), `Stage` (Lead/Qualified/…), `Value`, `Owner`, `Next Step`, `Lost Reason`, `Notes`.
- Ingest rule: a lead becomes a deal row when it qualifies; keep `Next Step` current.

### Meetings
**Purpose:** Demos and discovery calls. Empty — populate from outreach.
- Key fields: `Lead` (relation → Leads & CRM), `Date`, `Decision` (Moving Forward / Needs Follow-up / Not a Fit / TBD), `Budget`, `Timeline`, `Notes`.
- Ingest rule: create a row per meeting; link the lead; record outcome right after.

### Testimonials & Case Studies
**Purpose:** Proof assets for sales and marketing. Empty — populate from happy customers.
- Key fields: `Quote`, `Problem`, `Before`, `After / Results`, `ROI / Metrics`, `Implementation`, `Status` (Requested/Collected/Published).
- Ingest rule: only mark `Published` after customer approval.

### Support (new)
**Purpose:** Track customer support tickets and product complaints.
- Fields: `Ticket` (title), `Lead` (relation → Leads & CRM), `Type` (select), `Status` (select), `Priority` (select), `Created` (date), `Resolved` (date), `Owner` (people), `Notes` (rich_text).
- Starter row: "Customer asks if RingAssist can answer in Spanish" (`3bc920b9-bab0-81b0-ae45-cc8fcbf3d593`).
- Ingest rule: create a row per inbound support request; fill `Created`; set `Resolved` when closed.

## Product hub

### Feedback & Feature Requests
**Purpose:** Every piece of product feedback from customers/sales. Empty — populate as it arrives.
- Key fields: `Status` (Under Review/…), `Priority` (Critical/High/Medium/Low), `Customer`, `Votes`, `Revenue Impact`.
- Ingest rule: one row per request; link related feedback to Roadmap items.

### Roadmap (new)
**Purpose:** Prioritized product features.
- Fields: `Feature` (title), `Status` (select), `Priority` (select), `Quarter` (select), `Owner` (people), `Votes` (number), `Linked Feedback` (relation → Feedback & Feature Requests), `Notes` (rich_text).
- Starter row: "Multi-language call answering (Spanish support)" (`3bc920b9-bab0-8163-b939-f898c384e1b8`).
- Ingest rule: promote recurring feedback into a Roadmap row; set Quarter + Priority.

## Resources hub

### Objection Library
**Purpose:** Rehearsed responses to sales objections. 5 rows:
- "We already have a receptionist." (Strong) — `3b5920b9-bab0-8197-95e5-cec6c22e811f`
- "AI sounds risky." (Needs Work) — `3b5920b9-bab0-81b3-9d80-fb2c3f08f77a`
- "It's too expensive." (Needs Work) — `3b5920b9-bab0-81f9-b175-e17afe102267`
- "We're not ready yet / maybe next quarter" (Untested) — `3bc920b9-bab0-817a-9f85-d31a1cd81179`
- "Can I hear what it sounds like first?" (Untested) — `3bc920b9-bab0-81f3-a703-fdebef4e56dd`
- Key fields: `Objection` (title), `Response` (rich_text), `Category` (Price/Trust in AI/Already Have Solution/Timing/Competitor/Technical/Compliance), `Used In` (multi-select: Call/Email/LinkedIn/Demo), `Effectiveness` (Strong/Needs Work/Untested).
- Ingest rule: after real calls, update `Effectiveness` based on how often the response works.

### SOP Library
**Purpose:** Step-by-step standard operating procedures. 4 pages (see workspace map).
- Key fields: `SOP Name` (title), `Category` (Sales/Marketing/Onboarding/Support/Content), `Steps`, `Owner`, `Last Updated`.

### Competitor Database
**Purpose:** Competitive intel. 5 rows (all seeded 2026-08-14):
- Smith.ai, Ruby Receptionist, Goodcall, Slang.ai, AnswerConnect.
- Key fields: `Competitor` (title), `Website` (url), `Pricing`, `Positioning`, `Strengths`, `Weaknesses`, `Notes / Updates`.
- Ingest rule: update `Notes / Updates` monthly and after any competitor pricing/news.

### AI Prompt Library
**Purpose:** Reusable prompts for AI content/sales/support work. 7 rows:
- Cold Email — Restaurant Outreach; LinkedIn — Connect Request Note; Sales — Demo Script; Content — Social Post; SEO — Landing Page Hero; Customer Support — FAQ Reply; Feature Brainstorm — From Support Trends.
- Key fields: `Prompt Name` (title), `Prompt` (rich_text), `Category` (Cold Email/LinkedIn/Sales/Customer Support/Content/SEO/Landing Page/Feature Brainstorm), `Notes`.

## Operations hub

### Experiment Database
**Purpose:** Track growth experiments (next action: Keep/Scale/Iterate/Kill). Empty.
- Key fields: `Status`, `Next Action` (Keep/Scale/Iterate/Kill/TBD), `Started`/`Ended` (date), `Results`, `Lessons`.

### Weekly KPI Dashboard
**Purpose:** Weekly metrics snapshot (leads added, emails sent, meetings booked, reply rate, customers, website visitors, LinkedIn followers, referrals). Empty — fill each week from review.

### OKRs (new)
**Purpose:** Objectives & Key Results per quarter.
- Fields: `Objective` (title), `Type` (select), `Quarter` (select), `Owner` (people), `Status` (select), `Progress %` (number), `Notes` (rich_text).
- Starter row: "Ship 10 new restaurant accounts in Q3 2026" (40%) — `3bc920b9-bab0-8160-b093-d6d51d6fb117`.
- Ingest rule: update `Progress %` and `Status` during the weekly review.

## General ingest rules

1. Match property **names and types exactly** (case-sensitive) — e.g. `Ticket` is the title in Support, not "Title".
2. Use `select` for dropdowns (even if named "Status"); `multi_select` for multi-value fields.
3. Link related rows via relation properties using page UUIDs (e.g. `Lead` → a Leads & CRM row ID).
4. Never delete tested copy (Messaging Library) or historical wins — add new versions.
5. Archive (don't hard-delete) junk rows.