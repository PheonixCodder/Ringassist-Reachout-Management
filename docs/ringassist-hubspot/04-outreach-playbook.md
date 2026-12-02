# RingAssist Outreach Playbook (HubSpot)

The repeatable cadence for turning restaurant leads into demos. Copy source is the Notion Messaging Library; the Restaurant Outreach SOP lives in the Reference Library. Mirrors `docs/ringassist-notion/04-outreach-playbook.md`.

## Targets

| ICP | Leads (HubSpot, desc-derived 2026-08-15) | Priority |
|---|---|---|
| 4a — Restaurant Independent | ≈544 + ~140 legacy-labeled | Highest volume |
| 4b — Restaurant Small Group (2–5) | ≈60 | High |
| 4c — Restaurant Multi-Unit/Chain (6+) | ≈53 | High value |
| 5 — Hotels | ≈98 | New segment (Brighton/UK) |

> Note: 632 ❄️ Cold / 176 🌤️ Warm / 85 🔥 Hot (total 893 migrated). The specific-ICP split above is derived from standardized `description` labels; ~140 records still carry the legacy generic `ICP: ICP 4 - Restaurants` label and should be re-labeled when the typed `icp` field is backfilled.

## 6-touch sequence (per ICP)

Messaging Library contains complete sequences for 4a, 4b, 4c. Steps:

| Touch | Channel | Type | Timing |
|---|---|---|---|
| Touch 1 | LinkedIn | Connect Note | Day 0 |
| Touch 1 | Email | Cold Email 1 (Intro) | Day 1 |
| Touch 2 | Phone | Call Script | Day 3 |
| Touch 2 | Phone | Voicemail Script | Day 3 (if no answer) |
| Touch 3 | Email | Cold Email 2 (Value/Proof) | Day 7 |
| Touch 4 | LinkedIn | LinkedIn DM | Day 10 |
| Touch 5 | Email | Cold Email 3 (Objection Handling) | Day 14 |
| Touch 6 | Email | Breakup Message | Day 21 |

## Copy rules

- **Personalize** every message: restaurant name + a specific detail when known. Sequences use `{{Company}}` and `{{FirstName}}` placeholders.
- **Pick the right objection handling:** Email 3 in each sequence addresses that ICP's top concern (4a = "who answers the phone during rush?", 4b/4c = consistency across locations, rollout/integration).
- **Never send a touch without a CTA** — every message ends with a soft next step (reply, 5-min call, demo).
- Track which version wins: update Winning / Reply Rate in the Messaging Library (Notion) or sequence analytics.

## Objection playbook (from Objection Library / Reference Library)

| Objection | Category | Response strategy |
|---|---|---|
| We already have a receptionist | Already Have Solution | Safety net, not replacement; covers breaks/rush/off-hours |
| AI sounds risky | Trust in AI | Trained on their business; recordings; free trial; tune anytime |
| It's too expensive | Price | Cost per missed call vs monthly price; vs. $30k receptionist |
| We're not ready yet | Timing | 5-min setup, no hardware, cancel anytime, missed calls keep costing |
| Can I hear it first? | Trust in AI | Live demo on their number, sample recordings, free trial |

## Channels & tools

- **Email** — Cold Email sequences + subject lines from Messaging Library; send via linked HubSpot/SendGrid mailbox, and log each send as an **Email** activity.
- **LinkedIn** — Connect notes (Touch 1) then DMs (Touch 4); connect notes never pitch. Log sends as **Task**/notes.
- **Phone** — Call script + voicemail script for Touch 2; log each attempt as a **Call** activity (outcome: connect / voicemail / no-answer).
- **Tracking** — log every touch in HubSpot as Task / Call / Email (Outcome: Sent / Opened / Replied / No Response / Booked).

## CTA best practices

- Book a 5-minute demo → log a **Meeting** activity (and create a **Deal** if it qualifies).
- Positive reply → qualify the company → create a **Deal**.
- Silence after 3 touches → try the break-up message, then archive/close.

## Weekly targets (recommended start)

- 40–60 outreach touches/week across 4a + 4b.
- Log 100% of touches in HubSpot (Task / Call / Email).
- Review reply rate per sequence version; promote winners.
- 1–2 demos booked/week → log **Meeting** + **Deal**.