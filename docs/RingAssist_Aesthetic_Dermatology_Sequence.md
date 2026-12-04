# RingAssist — Aesthetic, Cosmetology & Dermatology Clinics Sequence & Verified Lead Batch

**Prepared:** `2026-12-03`  
**Status:** `STAGED FOR APPROVAL` (Zero live sends or auto-enrollments executed; ready for instant Apollo sequence creation & enrollment upon approval)  
**Verified Dataset:** [`data/verified_batches/dermatology_aesthetic_clinics_verified.csv`](file:///C:/Users/ubaid/OneDrive/Desktop/ringassist/data/verified_batches/dermatology_aesthetic_clinics_verified.csv) (`383` contacts, `100%` `safe_to_send=True`)  
**Product Vertical URL:** `https://ringassist.io/medical`  
**Verified Booking Link:** `https://calendly.com/widad-ring-assist/30min` *(synced with `calendly.com/shehriyar/30min`; legacy 404 URL `calendly.com/ringassist/30min` permanently excluded)*

---

## 1. Vertical Thesis & Clinic Unit Economics

High-ticket **Dermatology, Cosmetic Injectables, Laser Skin, Cosmetology, Hair Transplant, and Medical Spa (MedSpa)** clinics lose **$500 to $5,000+ in treatment plan LTV** whenever a prospective patient call rolls to voicemail:
- **In-Clinic Bottleneck:** Front-desk coordinators check out in-clinic patients, take clinical intake forms, collect treatment deposits, and explain post-laser skincare while incoming phone lines ring out.
- **Ad-Spend Leakage (`Lunch & 6 PM – 9 PM` Spikes):** Over `40%` of cosmetic, laser, and hair restoration enquiries arrive during lunch breaks or evening hours right after prospective patients browse Instagram, Meta Ads, and Google Maps reviews.
- **Repetitive Front-Desk Load:** Reception teams spend hours repeating pre-treatment prep instructions, downtime timelines, consultation deposits, and appointment reschedules.
- **4-Ring Conditional Overflow:** Clinics keep their existing phone numbers and receptionists first in line, forwarding calls to RingAssist only after four unanswered rings or after hours, with strict clinical guardrails transferring urgent post-procedure medical questions directly to clinical staff.

---

## 2. Verified Lead Batch Breakdown (`383` Contacts — `100%` `safe_to_send=True`)

All `383` contacts were discovered from live Google Maps clinic listings across `21` metropolitan hubs, enriched via live clinic website crawling, deduplicated against all **`2,289` existing emails** and **`2,074` corporate domains** in `data/verified_batches/*` and `data/clinics/*` (`0` overlap with `Dental Clinics`, `Hotels Reachouts`, or `Restaurant`), and verified through our **6-Layer Zero-Bounce Waterfall**.

### 2.1 Geographic Distribution (`Australia + Canada = 62.1%`)

| Region | Country | Verified Contacts (`safe_to_send=True`) | Share of Batch | Primary Metro Hubs Covered |
| :--- | :--- | ---: | ---: | :--- |
| **Oceania** | **Australia** | `119` | `31.1%` | Sydney, Melbourne, Brisbane, Perth, Adelaide, Gold Coast |
| **North America** | **Canada** | `119` | `31.1%` | Toronto, Vancouver, Calgary, Ottawa, Montreal, Mississauga, Edmonton |
| **Europe** | **United Kingdom** | `58` | `15.1%` | London (Harley Street, Mayfair, Kensington, City), Manchester |
| **MENA** | **United Arab Emirates** | `41` | `10.7%` | Dubai (Jumeirah, DIFC, DHCC, Marina, Downtown), Abu Dhabi |
| **North America** | **United States** | `33` | `8.6%` | Beverly Hills, Los Angeles, Santa Monica, Miami, Coral Gables |
| **MENA** | **Qatar** | `8` | `2.1%` | Doha (West Bay, Lusail, Al Waab) |
| **MENA** | **Saudi Arabia** | `5` | `1.3%` | Riyadh (Olaya, Al Malqa, Diplomatic Quarter) |
| **TOTAL** | **7 Countries (`AU + CA = 238`)** | **`383`** | **`100.0%`** | **`62.1%` Australia + Canada Priority Achieved** |

### 2.2 Verification Method & Mail Gateway Breakdown (`0%` Unattested Catch-Alls)

| Verification Method | Count | Share | Verification Assurance |
| :--- | ---: | ---: | :--- |
| `live_website_attested` | `280` | `73.1%` | Scraped verbatim from clinic's live website (`mailto:`, HTML, or decoded Cloudflare `data-cfemail`) + verified live Google DoH MX + role-trap/hospital filter |
| `m365_verified_exists + live_website_attested` | `86` | `22.5%` | Published on clinic's live website **AND** directory-confirmed active (`IfExistsResult == 0`) via Microsoft 365 `GetCredentialType` |
| `m365_verified_exists` | `17` | `4.4%` | Direct personal inbox of named Principal Dermatologist / Founder confirmed `IfExistsResult == 0` on canary-tested non-catchall Microsoft 365 tenant |
| **Unattested Catch-All / Guessed Emails** | **`0`** | **`0.0%`** | **Strictly rejected (`<2%` bounce ceiling, target `0%`)** |

- **Decision-Maker & Role Mix:** `234` Named Principal Dermatologists, Cosmetic Physicians, Medical Directors & Clinic Founders (`61.1%`) + `149` Live Website-Attested Clinic Front-Desk & Booking Inboxes (`38.9%`, addressed cleanly as `Hi Team,`).
- **Specialty Mix:** `233` Aesthetic & Cosmetology Clinics · `83` Specialist Dermatology Clinics · `28` Cosmetic Injectables Clinics · `22` Medical Spas (MedSpas) · `16` Laser & Skin Clinics · `1` Cosmetic & Plastic Surgery Clinic.
- **Mail Gateways:** `155` Google Workspace · `109` Microsoft 365 · `102` Custom Clinic SMTP · `8` Zoho · `6` Proofpoint (100% live-website attested) · `2` Barracuda (100% live-website attested) · `1` Mimecast (100% live-website attested).

---

## 3. 6-Step `Aesthetic & Dermatology Clinics` Apollo Sequence

Every step below was authored strictly under [`humanizer`](file:///C:/Users/ubaid/OneDrive/Desktop/ringassist/.agents/skills/humanizer/SKILL.md) (all 26 anti-AI rules: zero em/en dashes, zero `not X, but Y` contrasts, zero forced triads, zero AI buzzwords, §26 direct on-thread replies without re-explaining prior context) and [`email-marketing-bible`](file:///C:/Users/ubaid/OneDrive/Desktop/ringassist/.agents/skills/email-marketing-bible/SKILL.md) (`copy.md` + `cold-email.md`: `50-125` words for Steps 1-5, `35-90` words for Step 6 breakup, lowercase casual subjects `<=45` chars, bursty rhythm with short `4-6` word sentences, single low-friction CTA, plain-text/minimal link hygiene, and explicit opt-out line).

> **Sender Note:** Sign-off defaults to `Widad Kamran` (`widad@ring-assist.net`). If launched on `ubaidullah@ring-assist.net` alongside `Dental Clinics`, swap the sign-off line to `Ubaidullah Ismail` (or the newly provisioned partnerships/medical mailbox). For contacts where `First Name == "Team"`, Apollo renders `Hi Team,` naturally.

### Sequence Cadence Summary

| Step | Wait Time | Thread Mode | Subject Line (`<=45` chars) | Primary Angle & Asset | Word Count | Links |
| :---: | :--- | :--- | :--- | :--- | :---: | :---: |
| **1** | Day 0 (`+30m`) | `new_thread` | `consult calls at {{account.name}}` | Front-desk checkout/intake bottleneck vs. `$1,500` laser/injectables voicemail drop-off | `94` | `0` |
| **2** | `+3 days` | `reply_to_thread` | *(blank — threads onto Step 1)* | `40%+` lunch & `6 PM - 9 PM` Instagram/Google Ads call spikes + 1-package ROI math | `92` | `0` |
| **3** | `+4 days` | `new_thread` | `after-hours bookings at {{account.name}}` | Pre-laser prep FAQs, deposits & reschedules + `https://ringassist.io/medical` | `83` | `1` |
| **4** | `+4 days` | `reply_to_thread` | *(blank — threads onto Step 3)* | 10-minute 4-ring forwarding + clinical escalation guardrails + `https://calendly.com/widad-ring-assist/30min` | `77` | `1` |
| **5** | `+5 days` | `new_thread` | `patient call tone at {{account.name}}` | Objection handler: natural clinic voice for `$500-$5,000` consults + private demo number (`"test"`) | `83` | `0` |
| **6** | `+5 days` | `reply_to_thread` | *(blank — threads onto Step 5)* | Polite breakup / referral check for Practice Manager or Medical Director | `60` | `0` |

---

### Step 1 — Day 0 (`+30 min`, `new_thread`)
- **Subject:** `consult calls at {{account.name}}`
- **Preview Text:** `Catching overflow cosmetic and skin consult calls when reception is with patients`

```text
Hi {{contact.first_name}},

When front-desk coordinators at {{account.name}} are checking out in-clinic patients or walking someone through pre-treatment forms, incoming injectables and laser consult calls roll to voicemail. Prospective patients comparing clinics for a $1,500 treatment plan rarely leave a message. Most dial the next clinic on Google Maps.

RingAssist picks up unanswered clinic calls on the fourth ring to answer fee and prep questions, then books consultations 24/7.

Open to hearing a 45-second cosmetic consult call tailored to {{account.name}}?

Widad Kamran
If not relevant, reply "unsubscribe" to opt out.
```

---

### Step 2 — Day 3 (`+3 days`, `reply_to_thread`)
- **Subject:** *(leave blank in Apollo so it replies on-thread to Step 1)*

```text
Hi {{contact.first_name}},

Over 40% of cosmetic and dermatology phone enquiries arrive during lunch breaks or between 6 PM and 9 PM right after prospective patients browse Instagram and Google Ads. Capturing one $1,200 laser package or hair restoration consult covers months of 24/7 phone coverage.

Your reception desk still takes every call first when free. RingAssist only steps in on busy lines and after hours.

Want me to send a 45-second sample call built around {{account.name}}'s treatments?

Widad Kamran
If not relevant, reply "unsubscribe" to opt out.
```

---

### Step 3 — Day 7 (`+4 days`, `new_thread`)
- **Subject:** `after-hours bookings at {{account.name}}`
- **Preview Text:** `Handling prep-instruction FAQs, reschedules, and new consults 24/7`

```text
Hi {{contact.first_name}},

Reception teams at busy skin clinics spend hours every week repeating pre-laser prep instructions, downtime timelines, consultation deposits, and appointment reschedules on the phone. Your existing clinic phone number stays the same.

See how dermatology and aesthetic practices route overflow and after-hours calls to RingAssist to book new patient consults automatically: https://ringassist.io/medical

Reply here if you would like complimentary 7-day overflow pilot minutes configured for {{account.name}}.

Widad Kamran
If not relevant, reply "unsubscribe" to opt out.
```

---

### Step 4 — Day 11 (`+4 days`, `reply_to_thread`)
- **Subject:** *(leave blank in Apollo so it replies on-thread to Step 3)*

```text
Hi {{contact.first_name}},

Clinics running RingAssist keep their receptionists first in line and forward calls only after four unanswered rings. Setup takes 10 minutes on your existing phone line. Urgent post-procedure calls transfer straight to your clinical team.

If you want to hear a live call built for {{account.name}} and enable a free 7-day overflow test, grab a 15-minute slot here: https://calendly.com/widad-ring-assist/30min

Widad Kamran
If not relevant, reply "unsubscribe" to opt out.
```

---

### Step 5 — Day 16 (`+5 days`, `new_thread`)
- **Subject:** `patient call tone at {{account.name}}`
- **Preview Text:** `Test a private clinic demo number before turning anything live`

```text
Hi {{contact.first_name}},

Practice owners often worry an automated receptionist will sound robotic to patients booking $500 to $5,000 cosmetic or dermatology procedures. Test it yourself first.

We configure RingAssist around {{account.name}}'s exact consultation fees and pre-visit prep instructions, with strict guardrails so medical questions go directly to your practitioners.

Reply "test" and I will send a private demo number built for {{account.name}} so you can call it yourself.

Widad Kamran
If not relevant, reply "unsubscribe" to opt out.
```

---

### Step 6 — Day 21 (`+5 days`, `reply_to_thread` — Breakup)
- **Subject:** *(leave blank in Apollo so it replies on-thread to Step 5)*

```text
Hi {{contact.first_name}},

Last note from me so I do not crowd your inbox. Should I speak with another Practice Manager or Medical Director overseeing patient bookings at {{account.name}}, or is reception phone overflow already covered for the quarter?

Either way, wishing your clinic team a strong month ahead.

Widad Kamran
If not relevant, reply "unsubscribe" to opt out.
```

---

## 4. Programmatic Copy & Deliverability Linter Verification Report

Validated via [`pipelines/copy_engine/humanizer_and_bible_linter.py`](file:///C:/Users/ubaid/OneDrive/Desktop/ringassist/pipelines/copy_engine/humanizer_and_bible_linter.py):

| Step | Mode | `passed` | Word Count | Link Count | Em/En Dashes (`—`/`–`/`--`) | `issues` | `warnings` |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **1** | Cold (`50-125w`) | `True` | `94` | `0` | `0` | `[]` | `[]` |
| **2** | Cold (`50-125w`) | `True` | `92` | `0` | `0` | `[]` | `[]` |
| **3** | Cold (`50-125w`) | `True` | `83` | `1` (`ringassist.io/medical`) | `0` | `[]` | `[]` |
| **4** | Cold (`50-125w`) | `True` | `77` | `1` (`calendly.com/widad-ring-assist/30min`) | `0` | `[]` | `[]` |
| **5** | Cold (`50-125w`) | `True` | `83` | `0` | `0` | `[]` | `[]` |
| **6** | Breakup (`35-90w`) | `True` | `60` | `0` | `0` | `[]` | `[]` |

---

## 5. Pre-Launch Approval Packet (`email-marketing-bible` §0 & §4 Gate)

1. **Sequence Creation:** Create `Aesthetic & Dermatology Clinics` in Apollo (`max_emails_per_day: 45-55`, `mark_finished_if_reply: true`, `mark_finished_if_interested: true`, `mark_paused_if_ooo: true`, Normal Business Hours local to recipient timezone where supported).
2. **Sender Mailbox Check:** Ensure Google Workspace billing alert + SPF/DKIM/DMARC alignment on `ring-assist.net` are green and synthetic warmup (`TrulyInbox`) is paused before activating sends.
3. **Enrollment Command:** Once approved by the user (`"send it"` / `"enroll"`), create accounts & contacts from [`data/verified_batches/dermatology_aesthetic_clinics_verified.csv`](file:///C:/Users/ubaid/OneDrive/Desktop/ringassist/data/verified_batches/dermatology_aesthetic_clinics_verified.csv) (`Australia` + `Canada` Wave 1 first: `238` contacts, followed by `UK`, `US`, and `MENA`: `145` contacts).
