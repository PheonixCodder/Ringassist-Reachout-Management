# Batch 3 AI data buyers outreach playbook

**Prepared:** December 3, 2026  
**Verified Lead File:** [`data/ai_data_buyers/ai_data_buyers_batch3_verified.csv`](file:///C:/Users/ubaid/OneDrive/Desktop/ringassist/data/ai_data_buyers/ai_data_buyers_batch3_verified.csv)  
**Target Sender Mailboxes:** `partnerships@ring-assist.net` (primary once provisioned) or `widad@ring-assist.net`  
**Copy & Deliverability Gate:** Validated via [`pipelines/copy_engine/humanizer_and_bible_linter.py`](file:///C:/Users/ubaid/OneDrive/Desktop/ringassist/pipelines/copy_engine/humanizer_and_bible_linter.py) (`passed == True`, `issues == []`, `warnings == []`)

## Summary breakdown by category

Batch 3 adds **99 net-new, 6-layer verified contacts across 86 net-new companies** spanning foundation model labs, post-training foundries, and data aggregators. Every row was deduplicated against all 224 company names, 228 domains, and 336 emails from Batch 1, Batch 2, and active responder threads (including explicit exclusions on `turing.com`, `turing.ai`, `scale.com`, `b2brocket.ai`, `unity.com`, and `shutterstock.com`), resulting in **0 overlaps**.

| Tab | Net-New Companies | Verified Contacts | Key Sub-Verticals Covered |
| :--- | :---: | :---: | :--- |
| `AI Labs 3` | 34 | 42 | SWE/coding agent labs (OpenHands, CodeRabbit, Qodo, Greptile, Continue, Supermaven, Emergent, Lovable), 3D/world-model/gaming labs (Odyssey, SpAItial, Tripo AI, Polycam, Avataar.ai, DeepMotion, Kinetix, Anything World), clinical/imaging labs (Aidoc, Rad AI, ArteraAI, Ibex Medical, Aiforia, Quibim, Subtle Medical, Corti, DeepScribe), and legal AI labs (Spellbook, Darrow AI, Norm AI, Ivo AI, Paxton AI, Supio) |
| `AI Foundries 3` | 26 | 28 | RL environments & SWE sandboxes (HUD, E2B, Steel.dev, Antithesis, Haize Labs), RLHF & evaluation foundries (Rapidata, Cleanlab, Confident AI, Vals AI, Braintrust, Galileo AI, HumanSignal, Kolena, Langfuse, Helicone, OpenPipe, Unsloth AI), and 3D/medical synthetic & curation foundries (Rendered.ai, Bifrost AI, Syntho, Betterdata, Cogito Tech, Labellerr) |
| `Data Aggregators 3` | 26 | 29 | AI training data brokers & rights exchanges (DataVendor, Credtent, TollBit, Dappier, Fairly Trained, Spawning, Musical AI, Coresignal, Diffbot, Zyte), 3D & game asset catalogs (Leartes Studios, Cubebrush, Poly Haven, Hum3D, Big Medium Small, Kevuru Games, Pingle Studio, Secret 6), healthcare RWD/imaging exchanges (Lifebit, ConcertAI, OM1, LynxCare, Sano Genetics, BeeKeeperAI, Seqster, Zus Health), and legal corpus aggregators (Free Law Project, Premonition AI, Juristat) |
| **Total** | **86** | **99** | **100.0% `safe_to_send = True` (0 overlap with Batch 1 & Batch 2)** |

## 6-layer verification and gateway statistics

Every email in [`ai_data_buyers_batch3_verified.csv`](file:///C:/Users/ubaid/OneDrive/Desktop/ringassist/data/ai_data_buyers/ai_data_buyers_batch3_verified.csv) cleared RFC syntax checks, role-trap filtering (`press@`, `noreply@`, `privacy@`, `legal@`, `hr@`, `support@`, `careers@`, `billing@`, `security@`, `dpo@`, and `gdpr@` blocked), Google DoH MX resolution, and mailbox-level or live-HTML attestation. Unattested catch-all domains and unattested security gateways (`Mimecast`, `Proofpoint`, `Barracuda`, `Mailinblack`) were rejected.

| Verification Method | Verified Contacts | Share | Protocol Proof |
| :--- | :---: | :---: | :--- |
| `SMTP_250_NON_CATCHALL` | 66 | 66.7% | Live MX server rejected random probe (`550`) and accepted target mailbox (`250 OK`), including 13 dual-confirmed via Microsoft Entra ID SSO (`IfExistsResult == 0`) |
| `LIVE_WEBSITE_ATTESTED` | 24 | 24.2% | Exact `partnerships@`, `licensing@`, `business@`, `enterprise@`, `sales@`, `hello@`, `contact@`, or `info@` address scraped live from official domain HTML with valid live MX |
| `M365_ENTRA_ID_VERIFIED` | 9 | 9.1% | Microsoft 365 `GetCredentialType` returned `IfExistsResult == 0` for the target mailbox and `IfExistsResult == 1` for a random nonexistent probe on Exchange Online MX |
| **Total** | **99** | **100.0%** | **Target hard-bounce ceiling: `<2.0%` (operational target: `0.0%`)** |

| Mail Gateway | Verified Contacts | Share |
| :--- | :---: | :---: |
| `google_workspace` | 86 | 86.9% |
| `m365` | 10 | 10.1% |
| `custom_smtp` | 3 | 3.0% |
| `mimecast` / `proofpoint` / `barracuda` | 0 | 0.0% |

## Operational and governance rules before send

1. **Human send gate:** Do not dispatch or schedule sends until the operator reviews the audience count, sender mailbox (`partnerships@ring-assist.net` or `widad@ring-assist.net`), SPF/DKIM/DMARC alignment, and seed inbox render, then confirms `"send it"`.
2. **Daily volume and pacing:** Cap cold Step 1 dispatches at 20 to 30 emails per day per warmed inbox with randomized human intervals. Pause immediately if hard bounces reach or exceed `2.0%`.
3. **Zero cold attachments and link hygiene:** Step 1 and Step 2 carry **0 links and 0 file attachments** to maximize primary-inbox placement. Share `.xlsx` repository metrics, Unity editor slices, or Google Slides links only after a prospect replies.
4. **NDA entity split and CC protocol:**
   - Execute all Gaming, 3D, and Unity NDAs under **FRAG Games**.
   - Execute all Medical, Legal, and SaaS NDAs under **RingAssist**.
   - Once a buyer replies or books a call, CC **Shehriyar Kamal** (`shehriyar@frag-games.com`), **Widad Kamran** (`widad@ring-assist.net`), and **Ubaidullah** (`ubaidullah@ring-assist.net`).

## Validated 3-step outreach sequence

All templates below follow [`humanizer`](file:///C:/Users/ubaid/OneDrive/Desktop/ringassist/.agents/skills/humanizer/SKILL.md) (all 26 rules, zero em or en dashes, zero `not X, but Y` contrasts, zero forced triads, zero AI buzzwords) and [`email-marketing-bible`](file:///C:/Users/ubaid/OneDrive/Desktop/ringassist/.agents/skills/email-marketing-bible/SKILL.md) (`50 to 125` words for Steps 1 and 2, `35 to 90` words for Step 3 breakup, lowercase `2 to 6` word subjects under `45` characters, bursty sentence cadence with a `3 to 5` word sentence, concrete supply numbers, single soft CTA, and explicit opt-out).

### Step 1A: Code, 3D world-model, SWE sandbox, and gaming buyers (Day 0)

- **Target segments:** Coding/SWE AI labs, 3D/world-model/gaming AI labs, SWE RL environment foundries, 3D synthetic foundries, and 3D/code data aggregators
- **Subject (`37` chars, `6` words):** `first-party unity repos and 3d worlds`
- **Word count:** `101` words | **Links:** `0` | **Attachments:** `0`

```text
Hi {{first_name}},

Scraped GitHub code rarely includes full multi-year build histories or commercial game assets. We license rights-cleared studio repositories and 3D environments for post-training and world models.

Our current supply covers 13 commercial FRAG Games projects totaling 2.78M lines of first-party code across 54 Git repos, 45,778 commits, and 249.55 GB of 3D scenes, plus 10,000+ AAA Unreal environments.

Every repo builds clean.

Are you evaluating external codebases or 3D scene packs at {{company}} this quarter? Reply yes and I will send the plain-text manifest.

Best,
Widad Kamran
Data Partnerships, RingAssist
Reply unsubscribe to opt out.
```

### Step 1B: Medical imaging and clinical RWD buyers (Day 0)

- **Target segments:** Radiology, pathology, and clinical voice AI labs, medical annotation/synthetic foundries, and healthcare RWD/imaging exchanges
- **Subject (`41` chars, `5` words):** `de-identified dicom and clinical datasets`
- **Word count:** `88` words | **Links:** `0` | **Attachments:** `0`

```text
Hi {{first_name}},

Public imaging benchmarks miss scanner diversity and paired longitudinal notes from outpatient centers. We license de-identified clinical datasets directly from partner clinics across MENA, Australia, and Europe.

Current supply includes 100,000+ radiology and diagnostic imaging studies paired with physician reports, alongside multilingual patient-intake voice recordings with structured outcome annotations.

Provenance is documented upfront.

Does {{company}} onboard external imaging cohorts or clinical voice sets right now? Reply yes and I can share the modality breakdown.

Best,
Widad Kamran
Data Partnerships, RingAssist
Reply unsubscribe to opt out.
```

### Step 1C: Legal AI labs and multi-vertical data aggregators (Day 0)

- **Target segments:** Legal contract/litigation AI labs, multi-vertical RLHF/eval foundries, AI data brokers, and legal/enterprise dataset marketplaces
- **Subject (`44` chars, `6` words):** `proprietary code and clinical data licensing`
- **Word count:** `88` words | **Links:** `0` | **Attachments:** `0`

```text
Hi {{first_name}},

Most AI buyers hold off on external datasets when chain-of-title paperwork arrives late. We package first-party studio codebases and de-identified clinical cohorts with direct IP sign-off.

Active supply spans 54 commercial Git repositories (2.78M LOC, 45,778 commits), 10,000+ 3D environment assets, 100,000+ medical imaging studies, and closed common-law case archives.

Non-exclusive terms are ready.

Which modality is highest priority for {{company}} buyers this month? Happy to send a one-page volume summary.

Best,
Widad Kamran
Data Partnerships, RingAssist
Reply unsubscribe to opt out.
```

### Step 2: Stat-driven follow-up (Day +4, reply on-thread)

- **Subject:** `Re: <Step 1 subject>` (sent on-thread as a genuine reply)
- **Word count:** `101` words | **Links:** `0` | **Attachments:** `0`

```text
Hi {{first_name}},

Sharing concrete repository and cohort numbers in case your data team is scoping Q1 intake at {{company}}.

On the gaming and SWE side, FRAG Games holds full licensing authority across 13 commercial Unity and multi-stack titles (2.78M first-party LOC, 45,778 commits, 249.55 GB of rigged 3D meshes and scenes), paired with 100+ UE5 environments. On healthcare, our partner network holds 100,000+ de-identified DICOM studies with clinical findings.

Samples open in editor.

Should I send our mutual NDA so your engineers can inspect a repo slice or schema?

Best,
Widad Kamran
Reply unsubscribe to opt out.
```

### Step 3: Clean breakup note (Day +9, reply on-thread)

- **Subject:** `Re: <Step 1 subject>` (sent on-thread as a genuine reply)
- **Word count:** `58` words (`--breakup` mode) | **Links:** `0` | **Attachments:** `0`

```text
Hi {{first_name}},

I will close the loop here so I do not crowd your inbox.

Timing may be off.

If {{company}} opens a new licensing window for buildable Unity codebases or de-identified clinical imaging cohorts later on, reply here or point me to the right person on your partnerships team.

Best,
Widad Kamran
Reply unsubscribe to opt out.
```

## Programmatic linter audit log

Every template was tested through [`pipelines/copy_engine/humanizer_and_bible_linter.py`](file:///C:/Users/ubaid/OneDrive/Desktop/ringassist/pipelines/copy_engine/humanizer_and_bible_linter.py):

| Template | Step | Word Count | Links | Em/En Dashes | `passed` | `issues` | `warnings` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Step 1A (Code, 3D & Gaming) | 1 | 101 | 0 | 0 | `True` | `[]` | `[]` |
| Step 1B (Medical & Clinical RWD) | 1 | 88 | 0 | 0 | `True` | `[]` | `[]` |
| Step 1C (Legal & Multi-Vertical) | 1 | 88 | 0 | 0 | `True` | `[]` | `[]` |
| Step 2 (Stat Follow-Up) | 2 | 101 | 0 | 0 | `True` | `[]` | `[]` |
| Step 3 (Breakup) | 3 | 58 | 0 | 0 | `True` | `[]` | `[]` |
