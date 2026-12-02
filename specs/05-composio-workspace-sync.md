# Spec 05 — Composio Workspace Sync (Gmail, Google Sheets, Google Docs & Calendly)

> **Spec ID:** `SPEC-05`
> **Implementation Script:** [`pipelines/composio_sync/workspace_manager.py`](file:///C:/Users/ubaid/OneDrive/Desktop/ringassist/pipelines/composio_sync/workspace_manager.py)
> **Registries:** [`registries/mailboxes.md`](file:///C:/Users/ubaid/OneDrive/Desktop/ringassist/registries/mailboxes.md), [`registries/sheets-and-docs.md`](file:///C:/Users/ubaid/OneDrive/Desktop/ringassist/registries/sheets-and-docs.md), [`registries/calendly-and-links.md`](file:///C:/Users/ubaid/OneDrive/Desktop/ringassist/registries/calendly-and-links.md)

## 1. Connected Composio Accounts
- **Gmail (`widad@ring-assist.net`):** `gmail_mysis-limber` (alias `widad-ringassist`) — AI Data Buyers direct outreach, Hotels & Restaurant replies/bounces.
- **Gmail (`ubaidullah@ring-assist.net`):** `gmail_burgoo-stull` (alias `ubaidullah_gmail`) — Dental & Medical Clinics replies/bounces.
- **Google Docs (`widad@ring-assist.net`):** `googledocs_larigo-mother` — Syncs [Responses Data Buyers Google Doc](https://docs.google.com/document/d/1vDBn4Ohlo2i1htc8wOv9mZw_6lm0jAAfmpA9zMWLKrs/edit) with [`docs/AI_DATA_BUYERS_REPLIES.md`](file:///C:/Users/ubaid/OneDrive/Desktop/ringassist/docs/AI_DATA_BUYERS_REPLIES.md).
- **Apollo (`ubaidullah@ring-assist.net`):** `apollo_kitter-avives` (alias `ubaidullah_ringassist`) — Bulk stop endpoint `/emailer_campaigns/remove_or_stop_contact_ids`.

## 2. Mandatory Sync Rules
- Whenever new AI Data Buyer replies arrive in `widad@ring-assist.net`, update **both** [`docs/AI_DATA_BUYERS_REPLIES.md`](file:///C:/Users/ubaid/OneDrive/Desktop/ringassist/docs/AI_DATA_BUYERS_REPLIES.md) and Google Doc `1vDBn4Ohlo2i1htc8wOv9mZw_6lm0jAAfmpA9zMWLKrs` (`GOOGLEDOCS_UPDATE_DOCUMENT_MARKDOWN`), then verify with `GOOGLEDOCS_GET_DOCUMENT_PLAINTEXT`.
- Cross-check Gmail `mailer-daemon` bounces against active Apollo contacts twice weekly so contacts that bounced in Gmail never receive Step 2–6 follow-ups.
