# RingAssist HubSpot Workspace Map

The layout of the HubSpot portal. Object IDs are included so AI agents and integrations can address records directly.

## Portal structure

- **Portal:** `246976016` (app-na2.hubspot.com)
- **Owner:** Muhammad Abdulahad — ownerId `96772212`
- **Object types available (read/write):** COMPANY, CONTACT, DEAL, TICKET, TASK, CALL, EMAIL, NOTE, MEETING_EVENT

## Core objects

| Object | Purpose | Count (2026-08-15) |
|---|---|---|
| **Company** | A prospect/account (restaurant, hotel, group). Migration source of truth. | 1,075 |
| **Contact** | A person at a company (owner, GM, manager). | 722 |
| **Deal** | An active sales opportunity. | 0 |
| **Ticket** | Customer support request (post-sale). | 0 |
| **Task** | An outreach action item (call, email, LinkedIn). | 0 |
| **Call / Email / Meeting** | Activity log entries. | 0 |

## Key companies

| Company | Record ID | Notes |
|---|---|---|
| **RingAssist — Reference Library** | `340394944215` | Migrated reference libraries: ICP Database (7), Competitor Database (5), Objection Library (5), AI Prompt Library (7), SOP Library (4) = 28 planned notes. Description set; notes not yet written (source file lost). |
| "HubSpot" | `338541082328` | Pre-existing test/placeholder company created 2026-08-06, before migration. Keep or archive. |

## Migration artifacts

- **883-name→id map** (`migrated_map_final.json`, local temp): authoritative company-name → HubSpot ID for the 883 migrated companies.
- **10 flagged duplicates** — same business, second record created during migration. **Archive (don't delete):**
  - `340363122375`, `340394947283`, `340394947282`, `340410653409`, `340394947280`, `340366747347`, `340315920090`, `340377527006`, `340315920093`, `340366747348`

## Near-miss name variants (review for duplicates)

Same-brand records found with different names. Some are legitimate same-brand locations; some may be true duplicates. Review in the UI, do not auto-merge:

| Brand | Records (ID — name) | Note |
|---|---|---|
| Raven | `340314084051` Raven Restaurant LLC · `340396746461` Raven · `340379406066` Raven (no description) | 3 records; `340379406066` has no description |
| Hatch | `340357737178` Hatch · `340400187094` Hatch Early Mood Food | Same 4c / Hot data |
| Raising Cane's | `340416530122` Raising Cane's Chicken Fingers · `340407050969` Raising Cane's | 2 records; different ICP/tier data |
| Braum's | `340416530114` Braum's · `340315924198` Braums Ice Cream & Dairy Strs | 2 records; same 4b / Hot data |
| Sidecar | `340359495407` Sidecar · `340377532102` Sidecar Barley & Wine Bar | 2 records; same 4c / Hot data |
| Bricktown Brewery | `340380938964` Bricktown Brewery · `340363126514` Bricktown Brewery Restaurant · `340365008580` Bricktown Brewery (no description) | 3 records; `340365008580` has no description |
| Jimmy's Egg | `340410657519` Jimmy's Egg Restaurant · `340410657507` Jimmy's Egg Classen Cir · `340394951407` Jimmy's Egg · `340359495370` Jimmy's Egg Restauarant (sic) · `340359495368` Jimmy's Egg - Quail Springs | 5 records; likely multiple real locations + variants |

## Description-string convention (important)

Migrated companies carry their RingAssist data in the `description` **string**, not in typed fields:

```
Migrated from RingAssist Leads & CRM. ICP: <ICP> | Priority Tier: <tier> | Status: <status> | Source: Existing Database
```

Most records use the standardized form (`ICP: ICP 4a - Restaurant Independent`, `Status: New` or `N/A`). ~140 records still carry a legacy generic form (`ICP: ICP 4 - Restaurants`, empty status). Always parse `description` for ICP / tier / status / source; the typed custom fields are not yet populated (see `02-databases.md`).