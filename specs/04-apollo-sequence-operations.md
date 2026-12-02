# Spec 04 — Apollo Sequence Operations & Bounce Governance

> **Spec ID:** `SPEC-04`
> **Implementation Script:** [`pipelines/apollo_sync/sequence_cleaner_and_enroller.py`](file:///C:/Users/ubaid/OneDrive/Desktop/ringassist/pipelines/apollo_sync/sequence_cleaner_and_enroller.py)
> **Registries:** [`registries/mailboxes.md`](file:///C:/Users/ubaid/OneDrive/Desktop/ringassist/registries/mailboxes.md), [`registries/apollo-sequences.md`](file:///C:/Users/ubaid/OneDrive/Desktop/ringassist/registries/apollo-sequences.md)

## 1. Active Sequences Managed Across Two Apollo Workspaces
1. **Widad's Apollo Workspace (Native `apollo` MCP — Sender `widad@ring-assist.net`):**
   - `Hotels Reachouts` (`6ac9acca1195280010a15452` — 6 auto-email steps, `55/day` cap)
   - `Restaurant` (`6a9397d6fcf12f001e786dda` — 6 auto-email steps, `55/day` cap)
2. **Ubaidullah's Apollo Workspace (Composio `apollo` toolkit `apollo_kitter-avives` — Sender `ubaidullah@ring-assist.net`):**
   - `Dental Clinics` (`6b02b2091046f80020844afa` — 5 auto-email steps)

## 2. Pre-Enrollment 5-Gate Checklist
1. `safe_to_send == True` from [`pipelines/verification/multi_layer_verifier.py`](file:///C:/Users/ubaid/OneDrive/Desktop/ringassist/pipelines/verification/multi_layer_verifier.py).
2. Sequence copy passes [`pipelines/copy_engine/humanizer_and_bible_linter.py`](file:///C:/Users/ubaid/OneDrive/Desktop/ringassist/pipelines/copy_engine/humanizer_and_bible_linter.py).
3. Company Account linked with clean root domain.
4. Existing contact deduplicated across all sequences & suppression lists.
5. Enrolled contacts never exceed `email_domain_catchall == True` without M365 `IfExistsResult == 0` or BounceBan `deliverable`.

## 3. Cumulative Bounce Rate Reduction Formula
Because Apollo calculates `bounce_rate = unique_bounced / (unique_delivered + unique_bounced)`:
1. **Halt New Bounces Immediately:** Audit active contacts and stop unverified catch-alls, enterprise security-gateway guesses (`Mimecast`/`Proofpoint`), dead MX, M365 `IfExistsResult == 1`, and Gmail `mailer-daemon` bounces.
2. **Grow the Clean Delivered Denominator:** Enroll strictly 100% 6-Layer-verified leads (`0%`–`<1%` marginal bounce rate) so `unique_delivered` climbs steadily and pulls historical cumulative `bounce_rate` down.
