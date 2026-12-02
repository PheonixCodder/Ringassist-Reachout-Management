# Spec 06 — Copy & Deliverability Gates (`email-marketing-bible` + `humanizer`)

> **Spec ID:** `SPEC-06`
> **Implementation Script:** [`pipelines/copy_engine/humanizer_and_bible_linter.py`](file:///C:/Users/ubaid/OneDrive/Desktop/ringassist/pipelines/copy_engine/humanizer_and_bible_linter.py)
> **Skills & Repos:** [`services/email-marketing-bible/SKILL.md`](file:///C:/Users/ubaid/OneDrive/Desktop/ringassist/services/email-marketing-bible/SKILL.md) & [`services/humanizer/SKILL.md`](file:///C:/Users/ubaid/OneDrive/Desktop/ringassist/services/humanizer/SKILL.md)

## 1. Cold Email Deliverability & Structure Gate (`email-marketing-bible` v2.8.4)
Every cold sequence touch and outbound template must pass:
1. **Word Count:** `50–125` words for cold Step 1–4 touches (`35–90` words for breakup touches). Hard warning above `140` words.
2. **Subject Line:** `2–6` words (`<=45` characters), specific & conversational, **never** deceptive `Re:` / `Fwd:` on cold Step 1, zero ALL-CAPS words, zero exclamation marks.
3. **Link & Attachment Hygiene:**
   - Cold Step 1: Plain text or minimal HTML (`0–1` clean domain link + opt-out; **zero file attachments on cold Step 1**).
   - Step 2 / Warm Reply Thread: Attachments (`FRAG_Games_Unity_Codebase_Overview.md`, `.xlsx`, deck link) allowed only on-thread or after prospect engagement.
4. **Single Low-Friction CTA:** Interest-based CTA (*"Worth a quick look?"* / *"Reply 'yes' and I'll send a 60-second sample call"*) or one clean calendar link—never multiple competing asks.
5. **Opt-Out Compliance:** Clear, one-step unsubscribe instruction or `mailto:` opt-out on every cold touch.
6. **Synthetic Warmup / Heatwave Alert:** Pause or isolate synthetic warmup tools (`TrulyInbox`) on mailboxes actively sending cold campaigns to avoid Validity's **Heatwave blocklist**.

## 2. Anti-AI Slop Gate (`humanizer` v4.0.0 — 26 Patterns)
Every outbound template and manual reply is scanned against `humanizer`'s 6 categories:
- **Banned AI Vocabulary:** `delve`, `tapestry`, `seamless`, `seamlessly`, `game-changer`, `cutting-edge`, `revolutionary`, `leverage`, `streamline`, `pivotal`, `testament`, `underscores`, `fostering`, `landscape`, `realm`, `synergy`, `holistic`, `robust`, `transformative`, `elevate`, `unlock`, `supercharge`, `moreover`, `furthermore`, `additionally`.
- **Banned Sycophantic / Chatbot Filler:** `"I hope this email finds you well"`, `"I hope you're having a great week"`, `"Just checking in"`, `" touching base"`, `"In today's fast-paced"`, `"It's not just X, it's Y"`.
- **Punctuation & Rhythm Checks:** Max `1` em-dash (`—`) per cold email; varied sentence lengths; concrete numbers and operational facts over vague adjectives.
