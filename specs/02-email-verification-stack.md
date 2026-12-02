# Spec 02 — 6-Layer Zero-Bounce Email Verification Stack

> **Spec ID:** `SPEC-02`
> **Implementation Script:** [`pipelines/verification/multi_layer_verifier.py`](file:///C:/Users/ubaid/OneDrive/Desktop/ringassist/pipelines/verification/multi_layer_verifier.py)
> **Services:** `Reacher` (`:8081`), `Truemail` (`:8082`), `Go Email Verifier` (`:8083`), Google DoH, M365 Enumeration, BounceBan Cache

## 1. Hard Deliverability Rule (`<2.0%` Bounce Ceiling, Target `0.0%`)
Per [`services/email-marketing-bible/references/thresholds.md`](file:///C:/Users/ubaid/OneDrive/Desktop/ringassist/services/email-marketing-bible/references/thresholds.md), hard bounces must stay `<0.5%`–`1.0%` (`2.0%` is the absolute emergency stop threshold). No email may be marked `safe_to_send = True` unless it clears:

1. **Layer 1 (Syntax, Role-Trap Blocklist & Google DoH MX/SPF/DMARC):** Rejects invalid RFC syntax, role traps (`noreply@`, `postmaster@`, `abuse@`, `privacy@`, `dpo@`, `billing@`, `hr@`, `accounts@`), vendor domains (`wixpress.com`, `sentry.io`), and null/missing MX records. Fingerprints `m365`, `google_workspace`, `mimecast`, `proofpoint`, `barracuda`, `mailinblack`, `zoho`, or `custom_smtp`.
2. **Layer 2 (Microsoft 365 `GetCredentialType` Enumeration):** Passively checks `https://login.microsoftonline.com/common/GetCredentialType`:
   - `IfExistsResult == 0`: Mailbox definitively exists (`m365_verified_exists` -> `safe_to_send = True`).
   - `IfExistsResult == 1` (`ThrottleStatus == 0`): Mailbox does NOT exist (`m365_nonexistent` -> immediately rejected!).
3. **Layer 3–5 (Local Docker Verifiers `:8081`–`:8083`):** Reacher, Truemail, and Go Email Verifier check non-catchall SMTP reachability and disposable status.
4. **Layer 6 (BounceBan Cache/API + Live-Website Attestation Free Mode):**
   - Checks [`data/cache/bounceban_cache.json`](file:///C:/Users/ubaid/OneDrive/Desktop/ringassist/data/cache/bounceban_cache.json) first.
   - **Strict Catch-All & Security Gateway Rule:** Unattested `email_domain_catchall == True` emails and synthesized `first.last@` guesses behind `Mimecast` / `Proofpoint` / `Mailinblack` (`@accor.com`, `@hilton.com`, `@hyatt.com`, `@ihg.com`, `@fourseasons.com`, `@rotana.com`, catch-all `.com.au`/`.ae` clinics) are **strictly rejected** unless proven via BounceBan `deliverable`, M365 `IfExistsResult == 0`, or literal HTML/`mailto:` attestation on the business's live website.
