# RingAssist HubSpot AI Agents Guide

How AI agents (this environment) should work with the HubSpot portal via the HubSpot MCP server. Mirrors `docs/ringassist-notion/05-ai-agents.md`.

## Tools available

| Tool | Use for |
|---|---|
| `hubspot_get_user_details` | Identity, permissions, tool/object availability, teams/roles |
| `hubspot_get_organization_details` | Org-wide teams, seats, account info (timezone/currency) |
| `hubspot_discover_hubspot_schema` | Discover/confirm object types (COMPANY, CONTACT, DEAL, ...) |
| `hubspot_search_properties` / `hubspot_get_properties` | Find/read property definitions + enum options |
| `hubspot_search_crm_objects` | Query records (filters, sorts, associations, free-text) |
| `hubspot_get_crm_objects` | Fetch records by ID (understand the data model first) |
| `hubspot_query_crm_data` | SQL-style queries over CRM data (read Tool Guidance first via `hubspot_tool_guidance`) |
| `hubspot_search_owners` | Find owner IDs for assignment |
| `hubspot_manage_crm_objects` | Create/update objects + associations (always confirm first) |
| `hubspot_manage_landing_page` / `hubspot_manage_marketing_email` | Marketing assets (landing pages, emails) |
| `hubspot_get_content_analytics_report` / `hubspot_get_marketing_email_analytics` | Content/email analytics |
| `hubspot_search_conversations` | Inbox/conversation threads; ticket/reply context |
| `hubspot_get_campaign_attribution_reports` / `hubspot_read_campaign_data` | Campaign attribution + analytics |
| `hubspot_manage_campaign_objects` | Campaigns + asset associations |
| `hubspot_tool_guidance` | Required usage instructions for guidance-gated tools |
| `hubspot_manage_onboarding` | Portal onboarding setup (only if `onboarded: false`) |

**Connection:** HubSpot MCP active on portal `246976016` (owner `96772212`).

## Rules (do / don't)

### Do
- **Call `hubspot_get_user_details` first** to confirm identity + read/write availability before operating.
- **Fetch the schema / properties before writing** — property names must match HubSpot internal names exactly (e.g. `name`, `domain`, `description`, `email`, `firstname`, `hs_lead_status`).
- **Read ICP / tier / status / source from the company `description` string** — the typed custom fields (`icp`, `source`, `priority_tier`) are defined but unpopulated, and there is no `status` property.
- **Use the migrated map** (`migrated_map_final.json`) for company IDs/names; never guess IDs.
- **Batch independent writes** where possible, but confirm all creates/updates with the user first — `hubspot_manage_crm_objects` enforces confirmation.
- **Read docs first** (`docs/ringassist-hubspot/*.md`) when asked to operate the portal.

### Don't
- **Don't invent property names or object types.** Verify via `hubspot_discover_hubspot_schema` / `hubspot_search_properties` first.
- **Don't rename migrated companies** — the map name is authoritative.
- **Don't auto-merge near-miss duplicates** (Raven, Hatch, Raising Cane's, Braum's, Sidecar, Bricktown Brewery, Jimmy's Egg) — flag for user review.
- **Don't hard-delete records** — archive instead (e.g. the 10 flagged duplicates in `01-workspace-map.md`).
- **Don't set owner fields** without a valid ownerId from `hubspot_search_owners`.
- **Don't fabricate IDs, emails, or phone numbers** — only report values returned by tools.
- **Don't enrich contacts/alter the 883 leads** beyond a status/ICP audit unless the user explicitly asks.

## Typical agent tasks

### "Add a new lead"
1. Confirm via `hubspot_manage_crm_objects` (create Company; add Contact if known).
2. Set `description` per the standard format (`ICP: ... | Priority Tier: ... | Status: New | Source: ...`).
3. Link the Contact to the Company by ID.

### "Log an outreach touch"
1. Find the Company (and its associated Contact) via `hubspot_search_crm_objects`.
2. Create a Task (or Call/Email activity) associated with the contact/company; record the outcome in `notes`.

### "Draft emails for 4a"
1. Pull copy from the Notion Messaging Library (or Reference Library notes on company `340394944215`).
2. Return copy with `{{Company}}` / `{{FirstName}}` placeholders intact.

### "Review pipeline / KPIs"
1. Query Deals (`hubspot_query_crm_data` or `search_crm_objects`), tasks, tickets.
2. Summarize totals (companies/contacts, deals 0 currently, activity) and compare to Notion KPIs.

### "Find our 4a restaurants"
1. `hubspot_search_crm_objects` on COMPANY with query/description filter `ICP 4a` (parse `description` since the typed `icp` field is empty).
2. Return record IDs + names + domains.

## Error handling

- Unknown property/type error → re-check schema via `hubspot_discover_hubspot_schema` / `hubspot_search_properties`.
- Confirmation-required tool without user approval → present the change table and wait for `CONFIRMED` or `CONFIRMATION_WAIVED_FOR_SESSION`.
- `hubspot_query_crm_data` failures → call `hubspot_tool_guidance` for that tool first (required before first query).
- Large result sets → paginate with `offset`/`page`; process file-backed output rather than re-querying blindly.
- Portal not onboarded / tooling unavailable → call `hubspot_manage_onboarding` to set a goal and surface the start-guide tasks.

## Reference Library notes (blocked)

The 28 planned reference notes (ICP Database 7 · Competitor Database 5 · Objection Library 5 · AI Prompt Library 7 · SOP Library 4) live conceptually on company `340394944215` ("RingAssist — Reference Library") but were **not** written — the source file `/mnt/files/reference_extract.json` was lost in a Composio sandbox reset on 2026-08-15. If/when the content is re-extracted (or reconstructed from `docs/ringassist-notion/`), write each as a HubSpot **Note** associated with the Reference Library company.