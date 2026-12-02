# ARCHITECTURE.md — RingAssist Outreach, Verification, Copy & Memory System Blueprint

> **Master Architectural Reference:** End-to-end technical blueprint for **RingAssist** (`C:\Users\ubaid\OneDrive\Desktop\ringassist`), integrating the **4-Tier `outreach-system-architect` Topology**, the **6-Layer Zero-Bounce Email Verification Waterfall**, **`CosmoBlk/email-marketing-bible` Deliverability Governance**, and **`blader/humanizer` Anti-AI Copy Engine**.

---

## 1. Complete System Data Flow

```mermaid
flowchart TD
    Boot["1. Session Boot: Read AGENTS.md, memory/CURRENT_STATE.md, DECISIONS.md & registries/"] --> Discover["2. Discovery: services/google-maps-scraper-kit (:8080) + services/openserp (:7000)"]
    Discover --> Enrich["3. Zero-Credit Enrichment: pipelines/enrichment/lead_enricher.py"]
    Enrich --> Verify["4. 6-Layer Verification Gate: pipelines/verification/multi_layer_verifier.py"]
    Verify -->|safe_to_send == False| Hold["Quarantine / Hold (Never Enrolled)"]
    Verify -->|safe_to_send == True| CopyGate["5. Copy & Deliverability Gate: pipelines/copy_engine/humanizer_and_bible_linter.py"]
    CopyGate -->|Checks services/email-marketing-bible + services/humanizer| Enroll["6. Apollo Sequence / Gmail Thread Dispatch"]
    Enroll --> Monitor["7. Deliverability & Reply Loop: Audit Bounces (<2% Hard Stop) + Sync Google Docs/Sheets"]
    Monitor --> Shutdown["8. Session Shutdown: Update CURRENT_STATE.md, OUTREACH_LEDGER.md & sessions/"]
```

---

## 2. Deep-Dive: 6-Layer Zero-Bounce Verification & Sequence Cleanup Stack

Implemented in [`pipelines/verification/multi_layer_verifier.py`](file:///C:/Users/ubaid/OneDrive/Desktop/ringassist/pipelines/verification/multi_layer_verifier.py) and [`pipelines/apollo_sync/sequence_cleaner_and_enroller.py`](file:///C:/Users/ubaid/OneDrive/Desktop/ringassist/pipelines/apollo_sync/sequence_cleaner_and_enroller.py):

1. **Layer 1 — RFC Syntax, Role-Trap Filter, Google DoH MX/SPF/DMARC & Gateway Fingerprinting:**
   - Rejects malformed syntax, vendor/trap prefixes (`noreply@`, `postmaster@`, `privacy@`, `dpo@`, `billing@`, `hr@`, `accounts@`), and domains with null/missing MX records via `https://dns.google/resolve`.
   - Fingerprints receiving gateways: **Microsoft 365** (`*.mail.protection.outlook.com`), **Google Workspace**, **Mimecast**, **Proofpoint**, **Barracuda**, **Mailinblack**, **Zoho**, or **Custom SMTP**.
2. **Layer 2 — Microsoft 365 Passive Tenant & Mailbox Enumeration (`GetCredentialType`):**
   - Queries `https://login.microsoftonline.com/common/GetCredentialType` without sending an email:
     - `IfExistsResult == 0`: **Mailbox definitively exists** in Entra ID (`m365_verified_exists` — rescues valid M365 contacts even when Apollo flags the domain as catch-all!).
     - `IfExistsResult == 1` (`ThrottleStatus == 0`): **Mailbox does NOT exist** (`550 5.1.10` guaranteed hard bounce — immediately blocked/stopped!).
3. **Layer 3 — Reacher (`services/reacher` at `http://localhost:8081`):** Rust SMTP reachability, catch-all, and disposable check.
4. **Layer 4 — Truemail (`services/truemail` at `http://localhost:8082`):** Ruby regex, MX, MX-blacklist, and SMTP validator.
5. **Layer 5 — Go Email Verifier (`services/email-verifier` at `http://localhost:8083`):** Go concurrent DNS/MX/catch-all/SMTP verifier.
6. **Layer 6 — BounceBan Waterfall API + Live-Website Attestation Free-Mode Fallback:**
   - Uses permanent disk cache [`data/cache/bounceban_cache.json`](file:///C:/Users/ubaid/OneDrive/Desktop/ringassist/data/cache/bounceban_cache.json).
   - **Critical Anti-Bounce Rule (`ADR-004`):** Apollo frequently stamps `"email_status": "verified"` on `email_domain_catchall == True` corporate domains (`@accor.com`, `@hilton.com`, `@fourseasons.com`, `@rotana.com`, clinic `.com.au`/`.ae` catch-alls) and synthesized `first.last@` addresses behind `Mimecast`/`Proofpoint` (`@hyatt.com`, `@ihg.com`). **Any catch-all or enterprise-gateway synthesized contact lacking BounceBan `deliverable`, M365 `IfExistsResult == 0`, or verbatim live-website attestation is strictly marked `safe_to_send = False`.**

---

## 3. Deep-Dive: Integrated `email-marketing-bible` + `humanizer` Copy & Deliverability Engine

Cloned into [`services/email-marketing-bible`](file:///C:/Users/ubaid/OneDrive/Desktop/ringassist/services/email-marketing-bible) and [`services/humanizer`](file:///C:/Users/ubaid/OneDrive/Desktop/ringassist/services/humanizer), exposed as repo skills under [`.agents/skills/`](file:///C:/Users/ubaid/OneDrive/Desktop/ringassist/.agents/skills/), and enforced programmatically in [`pipelines/copy_engine/humanizer_and_bible_linter.py`](file:///C:/Users/ubaid/OneDrive/Desktop/ringassist/pipelines/copy_engine/humanizer_and_bible_linter.py):

### 3.1 Rules Enforced from `email-marketing-bible` (`v2.8.4`)
- **Hard Bounce Circuit Breaker (`references/thresholds.md`):** Target `<0.5%`–`1.0%` bounce rate; **`>=2.0%` hard bounce rate triggers mandatory sequence audit & catch-all purge** before adding new volume.
- **Cold Email Architecture (`references/cold-email.md`):**
  - Body length strictly **`50–125` words** (`3–5` short sentences, reading grade `5–7`).
  - Subject line **`2–6` words** (`<=45` chars), conversational, zero fake `Re:`/`Fwd:` on Step 1, zero ALL-CAPS or spam punctuation.
  - **Single low-friction CTA** (interest-based reply or single clean booking link; never multiple competing CTAs or heavy attachments on cold Step 1).
  - Mandatory working opt-out instruction on every cold touch.
  - **Synthetic Warmup / Validity Heatwave Guard:** Flags active synthetic warming pools (`TrulyInbox` / automated warmup threads) running concurrently on live cold outreach mailboxes so reputation isn't penalized by Validity's Heatwave blocklist.

### 3.2 Rules Enforced from `humanizer` (`v4.0.0` — 26 Anti-AI Slop Patterns)
- **Category A (Content):** Bans inflated significance (*"pivotal moment"*, *"testament to"*, *"evolving landscape"*), superficial `-ing` tail clauses (*"...highlighting/underscoring/ensuring..."*), promotional puffery (*"seamless"*, *"cutting-edge"*, *"game-changer"*, *"revolutionary"*), and vague attributions.
- **Category B (Language & Grammar):** Strips AI vocabulary (*"delve"*, *"tapestry"*, *"leverage"*, *"streamline"*, *"foster"*, *"pivotal"*, *"showcase"*, *"additionally"*), copula avoidance (*"serves as"* -> *"is"*), negative parallelisms (*"It's not just X; it's Y"*), mechanical rule-of-three lists, and false ranges (*"from X to Y"*).
- **Category C (Style):** Prevents em-dash overuse (`>1` em-dash per short email), mechanical boldface/title-case headers in cold emails, and decorative emojis.
- **Category D & E (Communication & Filler):** Eliminates sycophantic/chatbot openers (*"I hope this email finds you well"*, *"Great question!"*, *"Certainly!"*), filler phrases (*"In order to"*, *"At this point in time"*), stacked hedging, and generic upbeat conclusions (*"Looking forward to an exciting partnership"*).
