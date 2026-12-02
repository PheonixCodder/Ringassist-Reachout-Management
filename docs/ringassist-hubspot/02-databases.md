# RingAssist HubSpot Objects — Schemas, Purpose & Data Conventions

HubSpot's CRM replaces the Notion databases. This document maps each Notion database to its HubSpot object and documents the data conventions used in this portal. Property names are HubSpot standard internal names (case-sensitive).

## Growth hub → HubSpot mapping

### Leads & CRM → **Company** (+ Contact)
**Purpose:** Master list of every prospect. 1,075 companies; 893 migrated (883 via map + 10 flagged duplicates pending archive); 180 have no description; 182 lack the migration tag.
- Company standard fields: `name`, `domain`, `description`, `createdate`.
- RingAssist data (ICP, Priority Tier, Status, Source) lives **in the `description` string** (see format below) — not in typed fields. This is deliberate: the schema fields were not populated during migration.
- Custom properties exist but are **unpopulated**:
  - `icp` (enum): `ICP 4a - Restaurant Independent` · `ICP 4b - Restaurant Small Group` · `ICP 4c - Restaurant Multi-Unit/Chain` · `ICP 5 - Hotels` (verified present in schema, 0 records have a value).
  - `source` (enum): `Existing Database` (only option).
  - `priority_tier` (enum): options mislabeled `New / Contacted / Qualified / Closed` — do not trust the option labels; tier lives in description text.
  - There is **no `status` property** on companies.
- **Description format (standardized):**
  ```
  Migrated from RingAssist Leads & CRM. ICP: ICP 4a - Restaurant Independent | Priority Tier: ❄️ Cold | Status: New | Source: Existing Database
  ```
- **Legacy description format** (used by ~140 records, e.g. "Raising Cane's"):
  ```
  Migrated from RingAssist Leads & CRM. ICP: ICP 4 - Restaurants | Priority Tier: ❄️ Cold | Status:  | Source: Existing Database
  ```
  Generic `ICP: ICP 4 - Restaurants` label, empty `Status`.
- Contact fields: `email`, `firstname`, `lastname`, `phone`, `jobtitle`, `company` (company name string), `website`, `address`, `notes_last_contacted`, `createdate`.
- Lead status on contacts: `hs_lead_status` enum — `NEW / OPEN / IN_PROGRESS / OPEN_DEAL / UNQUALIFIED / ATTEMPTED_TO_CONTACT / CONNECTED / BAD_TIMING`.

### Outreach Tracker → **Task** / **Call** / **Email** activity
**Purpose:** Log every outreach touch (email/LinkedIn/call) per company/contact. Populate as outreach runs.
- Use **Task** (`title`, `notes`, `due_at`, `priority`, `status`) or log calls/emails as **Call** / **Email** objects associated with the contact.
- Ingest rule: one activity record per touch, linked to the correct contact/company.

### Messaging Library → **Sequences** + email templates
**Purpose:** Curated, tested outreach copy. The Notion Messaging Library (6-touch sequences for ICP 4a/4b/4c) is the copy source; recreate as HubSpot **Sequences** when outreach starts.
- Store winning copy in Sequence templates; track reply rate via sequence analytics.
- Ingest rule: when a new version wins, promote it; never delete tested copy — keep versions.

### ICP Database → **Company** description `ICP:` segment (+ the 5 Notion ICP profiles as reference)
**Purpose:** Definitive profiles of who we sell to. ICP assignment lives in each company's description `ICP:` segment.
- Primary: ICP 4 (restaurants): 4a Independent / 4b Small Group / 4c Multi-Unit-Chain; ICP 5 Hotels (Brighton/UK). Secondary per Notion: ICP 1 Small Businesses, ICP 2 Medical Clinics, ICP 3 Real Estate.

## Customers hub → HubSpot mapping

### Deal Pipeline → **Deal**
**Purpose:** Active sales opportunities. Currently 0 deals (no pipeline configured).
- Fields: `dealname`, `amount`, `dealstage`, `pipeline`, `hubspot_owner_id`, `description` (notes).
- Ingest rule: a company becomes a deal when it qualifies; keep `dealstage`/notes current.

### Meetings → **Meeting** activity + **Task**
**Purpose:** Demos and discovery calls. Log as **MEETING_EVENT** activity associated with the company/contact, and create a **Task** for any follow-up.
- Ingest rule: one meeting record per call; record outcome (Moving Forward / Needs Follow-up / Not a Fit / TBD) in the task note.

### Testimonials & Case Studies → **Company** description / **Note**
**Purpose:** Proof assets. Capture as **NOTE** objects on the company, or in a dedicated custom field/list when the program starts.
- Ingest rule: only publish/share after customer approval.

### Support → **Ticket**
**Purpose:** Customer support requests and product complaints.
- Fields: `subject`, `content`, `hs_pipeline`, `hs_pipeline_stage`, `hs_priority`, `createdate`, `hs_resolution`.
- Ingest rule: one ticket per inbound request; resolve → set the resolution stage.

## Product hub → HubSpot mapping

### Feedback & Feature Requests → **Ticket** (category) or **Note** / custom object
**Purpose:** Every piece of product feedback from customers/sales. Collect as tickets/notes until volume justifies a custom object.
- Ingest rule: one record per request; link related feedback when it becomes a roadmap item.

### Roadmap → **Note** / custom object
**Purpose:** Prioritized product features. Not yet modeled; seed a HubSpot custom object or use notes when the first features are scheduled.

## Resources hub → HubSpot mapping

### Objection Library / SOP Library / Competitor Database / AI Prompt Library
**Purpose:** Reference content. Migrated as the **RingAssist — Reference Library** company (`340394944215`) with a description summarizing planned content (7 ICP + 5 competitor + 5 objection + 7 AI prompt + 4 SOP notes = 28). The 28 individual notes were **not** written (source `reference_extract.json` was lost in a sandbox reset on 2026-08-15).
- Keep reference content as **NOTE** objects on the Reference Library company, or in Notion (`docs/ringassist-notion/`) as the canonical source.

## Operations hub → HubSpot mapping

### Experiment Database / Weekly KPI Dashboard / OKRs
**Purpose:** Growth experiments, weekly metrics snapshot, quarterly OKRs.
- Notion is the canonical home for these (dashboards, reviews). HubSpot **Dashboard** widgets can mirror them later; `06-sop-and-maintenance.md` keeps the review rhythm.

## General ingest rules

1. Read the company `description` to get ICP / tier / status / source — **the typed custom fields are not populated**.
2. Company `name` must match the migrated map name exactly (do not rename migrated companies).
3. Link contacts to companies by HubSpot company ID (from the migrated map).
4. Associate activity objects (Call/Email/Meeting/Task/Note) to the correct company/contact.
5. Archive (don't hard-delete) duplicate or junk records.