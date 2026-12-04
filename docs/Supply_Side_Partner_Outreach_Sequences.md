# Supply-side partner outreach playbook and 4-vertical sequences

**Deliverable CSV:** [`data/verified_batches/supply_side_partners_4verticals_verified.csv`](file:///C:/Users/ubaid/OneDrive/Desktop/ringassist/data/verified_batches/supply_side_partners_4verticals_verified.csv)  
**Copy & Deliverability Gate:** [`pipelines/copy_engine/humanizer_and_bible_linter.py`](file:///C:/Users/ubaid/OneDrive/Desktop/ringassist/pipelines/copy_engine/humanizer_and_bible_linter.py) (`12 / 12` steps passed, `0` issues, `0` warnings, `0` em/en dashes)  
**Verification Gate:** 6-Layer waterfall (`136 / 136` rows `safe_to_send=True`, `0` unattested catch-alls, `0` synthesized security-gateway guesses)

## 1. Verified supply-side batch summary (`136` contacts across `132` companies)

All contacts in [`supply_side_partners_4verticals_verified.csv`](file:///C:/Users/ubaid/OneDrive/Desktop/ringassist/data/verified_batches/supply_side_partners_4verticals_verified.csv) cleared RFC syntax checks, role-trap filtering (blocking `noreply@`, `press@`, `billing@`, `hr@`, `privacy@`, `dpo@`, `legal@`, `careers@`, `support@`, and `ir@`), Google DoH MX resolution, gateway fingerprinting, and either authoritative Microsoft 365 Entra ID mailbox verification (`IfExistsResult == 0` with `ThrottleStatus == 0` and negative-control probe `IfExistsResult == 1`) or literal live-website HTML/`mailto:` attestation (including Cloudflare `data-cfemail` decoding). All `234` already-engaged partner and AI buyer domains (`frag-games.com`, `dekogon.com`, `jinnbyte.com`, `hiderstudios.com`, `ring-assist.net`, and every domain in `data/ai_data_buyers/*`) were excluded.

### Metrics by vertical

| Vertical | Verified contacts | Unique companies | `m365_verified_exists` | `live_website_attested` | Geographic split |
| :--- | :---: | :---: | :---: | :---: | :--- |
| **Games & 3D Studios** | `37` | `35` | `16` | `21` | Poland (`11`), Canada (`7`), UK (`5`), US (`5`), Pakistan (`4`), Sweden (`3`), Australia (`1`), Singapore (`1`) |
| **SaaS & Software Codebases** | `34` | `34` | `7` | `27` | UK (`11`), Pakistan (`9`), Germany (`7`), Poland (`4`), Canada (`3`) |
| **Medical Imaging & Diagnostics** | `31` | `29` | `12` | `19` | Germany (`8`), Australia (`7`), UK (`7`), Canada (`3`), UAE (`3`), Ireland (`2`), Pakistan (`1`) |
| **Legal Case Files & Archives** | `34` | `34` | `3` | `31` | Switzerland (`10`), Pakistan (`7`), UK (`7`), Ireland (`5`), Germany (`4`), Netherlands (`1`) |
| **Total** | **`136`** | **`132`** | **`38` (`27.9%`)** | **`98` (`72.1%`)** | **`13` countries (`100%` `safe_to_send=True`)** |

### Mail gateway distribution

| Mail gateway | Verified count | Share | Verification rule applied |
| :--- | :---: | :---: | :--- |
| `m365` | `103` | `75.7%` | `38` verified via `GetCredentialType` (`IfExistsResult == 0`, negative probe `1`, `ThrottleStatus == 0`); `65` verified verbatim in live website HTML |
| `google_workspace` | `25` | `18.4%` | `100%` verified verbatim in live website HTML (`live_website_attested`) |
| `custom_smtp` | `5` | `3.7%` | `100%` verified verbatim in live website HTML + valid MX |
| `proofpoint` / `mimecast` / `barracuda` | `3` | `2.2%` | `100%` literal published corporate website addresses (`info@contour-software.com`, `info@softwire.com`, `info@howells.law`); zero synthesized `first.last@` guesses |

## 2. Internal partner note: Hider Studios / Haider Studios (`[00:49:43]`)

During the December 1 leadership sync, Shehriyar Kamal (Director at FRAG Games & Sports Vector) referenced two details regarding **Hider Studios** (phonetically transcribed in one Whisper pass at `[00:49:43]` as *Hydro Studios*):

1. **Internal / sister entity relationship:** Earlier on the call, Shehriyar gave `shehryar@hiderstudios.com` (noting `.com` or `.org`) alongside `shehriyar@frag-games.com` as his own CC address for buyer threads, and at `[00:49:43]` flagged Hider Studios as an internal/partner development studio to check for additional game and software development datasets.
2. **Domain, DNS, and public footprint:**
   - `hiderstudios.com` has an active DNS `A` record and Hostinger mail servers (`5 mx1.hostinger.com`, `10 mx2.hostinger.com`), currently serving a parked Hostinger landing page. Public indie game directories (itch.io and Reddit under HJV Ventures) also associate `hiderstudios.com` with interactive simulation/hacking titles (*HackBox*).
   - `hiderstudios.org` and `haiderstudios.com` return `NXDOMAIN` (unregistered/inactive).
3. **Operational action:** Because `hiderstudios.com` is an internal/affiliated studio led by Shehriyar Kamal, it has been added to the cold-outreach exclusion list (`excluded_domains`) and should be onboarded directly through internal repo/asset inventory with Shehriyar, using the same 3-document FRAG Games valuation format being sent to Bilal at Jinnbyte (`bilal@jinnbyte.com`).

## 3. Pre-launch governance and entity rules

1. **Contracting entity split (mandatory):**
   - **Gaming, Unity, Unreal Engine, and 3D assets (`Vertical 1`):** Execute all mutual NDAs and revenue-share agreements under **FRAG Games Private Limited** (`Shehriyar Kamal, Director`, `shehriyar@frag-games.com`, `160 C, Commercial Broadway, D.H.A., Lahore`).
   - **Non-gaming datasets (`Verticals 2, 3, and 4`):** Execute all mutual NDAs and supplier agreements under **RingAssist** (`Widad Kamran`, `widad@ring-assist.net`).
2. **Thread CC & booking governance:**
   - Do not attach files or slide links in cold Step 1.
   - Once a studio, clinic, or law firm replies positively, CC `shehriyar@frag-games.com`, `widad@ring-assist.net`, and `ubaidullah@ring-assist.net`, and share `https://calendly.com/widad-ring-assist/30min` (synced to Shehriyar's open windows).
3. **Jurisdiction & consent compliance (`email-marketing-bible`):**
   - Stage sequences on the dedicated partnerships mailbox after confirming SPF, DKIM, and DMARC alignment. Keep daily volume at `15-25` net-new cold sends per inbox, include one-step opt-out handling, and review local B2B cold outreach basis before activating German, Canadian, or Australian cohorts.

## 4. Tailored 3-step supply outreach sequences (`humanizer` + `email-marketing-bible` validated)

### Vertical 1: Games & 3D Studios (`37` verified contacts)

#### Step 1 (Day 1)
- **Subject:** `licensing {{company_name}} game repos`
- **Body (`105` words):**
```text
Hi {{first_name}},

Most game studios leave six figures sitting idle in shipped or shelved Unity and Unreal repositories. Through FRAG Games and our licensing desk, we aggregate studio codebases and 3D environment libraries for 206 vetted AI labs and data foundries.

We recently packaged 54 internal repos (2.78M lines of C# and 249 GB of 3D scenes) and received non-exclusive buyer offers up to $350k, plus $5k per title upfront with a 50% revenue split. You keep full IP ownership.

Worth sending over the 1-page revenue-share breakdown for {{company_name}}?

Best,
Widad Kamran
Partnerships | FRAG Games & RingAssist
Reply 'unsubscribe' if you prefer to opt out.
```

#### Step 2 (Day 4, on-thread)
- **Subject:** `re: licensing {{company_name}} game repos`
- **Body (`98` words):**
```text
Hi {{first_name}},

One practical detail on how studio onboarding works: buyers never touch raw source files before signing a mutual NDA with FRAG Games Private Limited.

All we need initially is a high-level repo count, engine version, approximate line count, and 3D asset volume, similar to how Dekogon Studios partnered with us across 10,000+ 3D assets on a finder's-fee split. Older or unreleased prototypes qualify as long as {{company_name}} owns the first-party rights.

Open to a 10-minute chat this week, or should I send our sample metrics sheet first?

Best,
Widad Kamran
Reply 'unsubscribe' to opt out.
```

#### Step 3 (Day 9, breakup)
- **Subject:** `closing the loop on {{company_name}} catalog`
- **Body (`75` words):**
```text
Hi {{first_name}},

We are finalizing our Q1 Unity, Unreal, and 3D environment supply slate for four AI lab evaluations next week, so I wanted to check in one last time.

No exclusivity is required. If licensing {{company_name}}'s back-catalog repos or 3D scenes on a revenue-share basis is off the table for now, I will close this out.

Should I send the partner summary before I do?

Best,
Widad Kamran
Reply 'unsubscribe' to opt out.
```

### Vertical 2: SaaS & Software Codebases (`34` verified contacts)

#### Step 1 (Day 1)
- **Subject:** `licensing {{company_name}} internal git repos`
- **Body (`108` words):**
```text
Hi {{first_name}},

AI labs have exhausted public GitHub data and now pay serious licensing fees for private, multi-year production repositories with real commit histories and pull request reviews.

RingAssist aggregates first-party TypeScript, Python, Go, Rust, and Java codebases from established software teams for 206 enterprise AI buyers. Our current multi-repo benchmark sits at $350k non-exclusive, and partner engineering shops keep IP ownership while taking the majority revenue share.

Only internal products, internal frameworks, or studio-owned repos qualify. Client-owned code stays untouched.

Open to seeing the repo metrics template we use to value {{company_name}}'s internal Git history?

Best,
Widad Kamran
RingAssist Data Partnerships
Reply 'unsubscribe' to opt out.
```

#### Step 2 (Day 4, on-thread)
- **Subject:** `re: licensing {{company_name}} internal git repos`
- **Body (`89` words):**
```text
Hi {{first_name}},

To save your engineering team time, we run a local read-only Git stats script that counts lines of code, commits, and merged PRs without uploading a single source file.

We strip secrets and customer strings under a RingAssist mutual NDA before any buyer evaluation happens. Labs pay highest multiples for repositories with 1,000+ commits, test suites, and code review threads.

Want me to send the 5-line repo checklist so you can see if {{company_name}} has qualifying internal repos?

Best,
Widad Kamran
Reply 'unsubscribe' to opt out.
```

#### Step 3 (Day 9, breakup)
- **Subject:** `last check on {{company_name}} codebase licensing`
- **Body (`67` words):**
```text
Hi {{first_name}},

We are locking our next software engineering repository batch for two frontier lab buyers this Friday, so I will make this my last note.

Your code stays private. If monetizing {{company_name}}'s studio-owned Git repositories on a non-exclusive revenue share is worth a look later in the year, reply anytime and I will send our valuation sheet.

Best,
Widad Kamran
Reply 'unsubscribe' to opt out.
```

### Vertical 3: Medical Imaging & Diagnostics (`31` verified contacts)

#### Step 1 (Day 1)
- **Subject:** `de-identified imaging licensing for {{company_name}}`
- **Body (`105` words):**
```text
Hi {{first_name}},

Diagnostic centers sit on years of archived MRI, CT, X-ray, and ultrasound studies that medical AI developers actively license for model training and validation.

RingAssist partners with private imaging groups and hospital diagnostics teams to license fully de-identified DICOM archives paired with radiologist reports across 206 vetted AI labs and healthcare data buyers. Patients stay completely anonymous.

We handle HIPAA and GDPR de-identification workflows under a RingAssist mutual NDA and split licensing revenue directly with {{company_name}} on a non-exclusive basis.

Open to seeing what buyers currently pay per 10,000 de-identified studies?

Best,
Widad Kamran
RingAssist Data Partnerships
Reply 'unsubscribe' to opt out.
```

#### Step 2 (Day 4, on-thread)
- **Subject:** `re: de-identified imaging licensing for {{company_name}}`
- **Body (`85` words):**
```text
Hi {{first_name}},

When healthcare AI buyers evaluate an imaging partner, zero patient files leave your PACS during initial scoping.

Buyers only ask for four summary fields up front: country, approximate study count by modality, archive year range, and confirmation that {{company_name}} holds institutional licensing rights. Once a buyer commits pricing under NDA, DICOM headers and burned-in pixel text are stripped before transfer.

Would a 1-page summary of our revenue-share terms and compliance workflow be useful to review?

Best,
Widad Kamran
Reply 'unsubscribe' to opt out.
```

#### Step 3 (Day 9, breakup)
- **Subject:** `closing out imaging archive note for {{company_name}}`
- **Body (`62` words):**
```text
Hi {{first_name}},

We are finalizing our Q1 diagnostic imaging partner roster for healthcare AI buyers this week, so I will not keep following up.

Clinical operations come first. If generating non-exclusive licensing revenue from {{company_name}}'s historical, de-identified radiology archives becomes a priority later on, reply 'details' and I will share our intake brief.

Best,
Widad Kamran
Reply 'unsubscribe' to opt out.
```

### Vertical 4: Legal Case Files & Archives (`34` verified contacts)

#### Step 1 (Day 1)
- **Subject:** `redacted legal archive licensing with {{company_name}}`
- **Body (`105` words):**
```text
Hi {{first_name}},

Legal AI labs have already trained on public court judgments, so they now pay a premium for redacted commercial pleadings, contract drafts, memoranda, and closed matter archives.

RingAssist connects commercial law firms and chambers with 206 enterprise AI buyers on a non-exclusive revenue-share partnership. Client privilege stays intact.

Every party name, entity identifier, and sensitive figure is scrubbed under a RingAssist mutual NDA before any external review. That turns {{company_name}}'s historical templates and closed files into recurring licensing income.

Worth sending a 1-page note on how redaction and partner payouts work?

Best,
Widad Kamran
RingAssist Data Partnerships
Reply 'unsubscribe' to opt out.
```

#### Step 2 (Day 4, on-thread)
- **Subject:** `re: redacted legal archive licensing with {{company_name}}`
- **Body (`79` words):**
```text
Hi {{first_name}},

Firms never share confidential client files to check valuation with our legal AI buyers.

For initial pricing, buyers only look at jurisdiction, practice area mix, document types (such as commercial contracts, arbitration briefs, or legal opinions), and approximate document count. Many partners start strictly with internal firm precedents, clauses, and anonymized research memos.

Open to reviewing our 4-line scope sheet to see what {{company_name}}'s precedent library could command?

Best,
Widad Kamran
Reply 'unsubscribe' to opt out.
```

#### Step 3 (Day 9, breakup)
- **Subject:** `final note on {{company_name}} precedent licensing`
- **Body (`63` words):**
```text
Hi {{first_name}},

We are closing our current UK, European, and Pakistani commercial law cohort for legal AI evaluations this week, so I will leave this here.

Confidentiality always comes first. If {{company_name}} ever wants to explore non-exclusive revenue share on anonymized firm precedents or redacted commercial archives, reply anytime and I will send the brief.

Best,
Widad Kamran
Reply 'unsubscribe' to opt out.
```

## 5. Programmatic linter audit (`humanizer_and_bible_linter.py`)

| Vertical | Step | Subject words | Body words | Links | Em/en dashes | Hard issues | Warnings | Gate verdict |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Games & 3D Studios** | Step 1 | `4` | `105` | `0` | `0` | `0` | `0` | `PASS` |
| **Games & 3D Studios** | Step 2 | `5` | `98` | `0` | `0` | `0` | `0` | `PASS` |
| **Games & 3D Studios** | Step 3 (Breakup) | `6` | `75` | `0` | `0` | `0` | `0` | `PASS` |
| **SaaS & Software Codebases** | Step 1 | `5` | `108` | `0` | `0` | `0` | `0` | `PASS` |
| **SaaS & Software Codebases** | Step 2 | `6` | `89` | `0` | `0` | `0` | `0` | `PASS` |
| **SaaS & Software Codebases** | Step 3 (Breakup) | `6` | `67` | `0` | `0` | `0` | `0` | `PASS` |
| **Medical Imaging & Diagnostics** | Step 1 | `5` | `105` | `0` | `0` | `0` | `0` | `PASS` |
| **Medical Imaging & Diagnostics** | Step 2 | `6` | `85` | `0` | `0` | `0` | `0` | `PASS` |
| **Medical Imaging & Diagnostics** | Step 3 (Breakup) | `7` | `62` | `0` | `0` | `0` | `0` | `PASS` |
| **Legal Case Files & Archives** | Step 1 | `6` | `105` | `0` | `0` | `0` | `0` | `PASS` |
| **Legal Case Files & Archives** | Step 2 | `7` | `79` | `0` | `0` | `0` | `0` | `PASS` |
| **Legal Case Files & Archives** | Step 3 (Breakup) | `6` | `63` | `0` | `0` | `0` | `0` | `PASS` |
