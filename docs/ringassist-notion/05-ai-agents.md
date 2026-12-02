# RingAssist AI Agents Guide

How AI agents (this environment) should work with the Notion workspace via the Composio Notion MCP.

## Tools available

| Tool | Use for |
|---|---|
| `NOTION_SEARCH_NOTION_PAGE` | Find pages/databases by name |
| `NOTION_FETCH_DATA` | Fetch database schemas + rows |
| `NOTION_QUERY_DATABASE` | Query/paginate database rows (filters, sorts) |
| `NOTION_INSERT_ROW_DATABASE` | Create a new row in a database |
| `NOTION_UPDATE_ROW_DATABASE` | Update an existing row (incl. `delete_row: true` to archive) |
| `NOTION_UPDATE_SCHEMA_DATABASE` | Rename/remove/retitle properties (cannot add select options) |
| `NOTION_CREATE_DATABASE` | Create a new database under a parent page |
| `NOTION_CREATE_NOTION_PAGE` | Create a standalone page |
| `NOTION_FETCH_BLOCK_METADATA` | Read a page's content blocks |
| `COMPOSIO_*` | Meta tools: get schemas, run tools in parallel, manage connection |

**Connection:** Notion integration active via Composio (workspace "Muhammad Abdulahad's"). Pass `session_id` on every meta tool call.

## Rules (do / don't)

### Do
- **Fetch the schema first** (`NOTION_FETCH_DATA` on the database) before writing — property names and types must match **exactly** (case-sensitive).
- **Match ICP exactly** from ICP Database values (`ICP 4a - Restaurant Independent`, etc.). There are 883 leads; never guess.
- **Log outreach:** one Outreach Tracker row per touch, linked to the `Lead` row.
- **Pull copy from Messaging Library** by ICP + Sequence Step rather than writing freeform.
- **Batch independent writes** with `COMPOSIO_MULTI_EXECUTE_TOOL` for speed.
- **Read docs first** (`docs/ringassist-notion/*.md`) when asked to operate the workspace.

### Don't
- **Don't invent property names or types.** A typo like `Ticket` vs `Title` causes 400 errors.
- **Don't rename databases** thinking it renames Home Dashboard views — linked views can't be renamed via API (manual UI step).
- **Don't delete winning copy** in Messaging Library — add a new version and mark it `Winning`.
- **Don't enrich/alter the 883 leads** beyond status/ICP audit unless the user explicitly asks.
- **Don't set `Owner` (people) fields** without a valid user UUID from `NOTION_LIST_USERS`.
- **Don't use `status` type for dropdowns** — use `select` even if the property is named "Status".

## Typical agent tasks

### "Add a new lead"
1. Fetch Leads & CRM schema.
2. `NOTION_INSERT_ROW_DATABASE` with name, contact, `ICP` (select), `Status` = `New`.

### "Log an outreach touch"
1. Fetch Outreach Tracker schema + find the lead row ID.
2. Insert row with `Lead` (relation), `Outcome` (select), `Notes`, date.

### "Draft emails for 4a"
1. Read Messaging Library rows where ICP = 4a, grab Body/Subject/CTA for the touch.
2. Return copy with `{{Company}}`/`{{FirstName}}` placeholders intact.

### "Review weekly KPIs"
1. Read Weekly KPI Dashboard rows and Open Review template.
2. Compute totals from Leads & CRM / Outreach Tracker / Deal Pipeline; summarize.

### "Cluster feedback into roadmap"
1. Fetch Feedback & Feature Requests rows.
2. Use the "Feature Brainstorm" prompt from AI Prompt Library.
3. Insert resulting features into Roadmap with Quarter/Priority/Status.

## Error handling

- `400 "X is not a property"` → wrong property name; re-fetch schema.
- `400 "expected to be Y"` → wrong type; use the type shown in schema.
- `404` → database not shared with integration.
- Large outputs get truncated + saved to a file — process the file, don't re-query blindly.