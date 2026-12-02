"""
Executable Copy & Deliverability Gate integrating:
1. services/email-marketing-bible (CosmoBlk/email-marketing-bible v2.8.4)
2. services/humanizer (blader/humanizer v4.0.0 — 26 anti-AI writing rules)

Usage:
  python pipelines/copy_engine/humanizer_and_bible_linter.py --subject "Missed calls at Grand Hotel" --body-file sample.txt --step 1
  python pipelines/copy_engine/humanizer_and_bible_linter.py --self-test
"""
import argparse
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from pipelines.config.settings import DELIVERABILITY_THRESHOLDS, EMAIL_MARKETING_BIBLE_DIR, HUMANIZER_DIR

# Category A & B: High-frequency AI slop vocabulary from services/humanizer/SKILL.md
AI_SLOP_WORDS = {
    "delve": "explore / look into",
    "tapestry": "mix / combination",
    "seamless": "smooth / automatic",
    "seamlessly": "automatically / smoothly",
    "game-changer": "practical upgrade",
    "cutting-edge": "modern",
    "revolutionary": "new",
    "leverage": "use",
    "leveraging": "using",
    "streamline": "simplify",
    "streamlining": "simplifying",
    "pivotal": "important",
    "testament": "proof",
    "underscores": "shows",
    "underscoring": "showing",
    "foster": "build",
    "fostering": "building",
    "realm": "area",
    "synergy": "fit",
    "synergies": "fit",
    "holistic": "complete",
    "robust": "reliable",
    "transformative": "useful",
    "elevate": "improve",
    "supercharge": "speed up",
    "moreover": "also",
    "furthermore": "also",
    "additionally": "also",
    " vibrant ": " busy ",
    "landscape": "market",
}

# Category D & E: Sycophantic openers, filler phrases & chatbot artifacts
BANNED_PHRASES = [
    (r"\bi hope this (email|message|note) finds you well\b", "Chatbot/cold-email cliché opener (delete and lead with operational context)"),
    (r"\bi hope you('re| are) having a great (week|day)\b", "Generic filler opener"),
    (r"\bin today'?s fast-paced\b", "Inflated AI throat-clearing"),
    (r"\bit'?s not just [^.,;]+[,;]\s*it'?s\b", "Negative parallelism ('It's not just X, it's Y' — Humanizer Rule #10)"),
    (r"\bserves as a\b|\bstands as a\b", "Copula avoidance ('serves as' -> 'is' — Humanizer Rule #9)"),
    (r"\bin order to\b", "Filler phrase ('in order to' -> 'to' — Humanizer Rule #22)"),
    (r"\bat this point in time\b", "Filler phrase ('now' — Humanizer Rule #22)"),
    (r"\bdue to the fact that\b", "Filler phrase ('because' — Humanizer Rule #22)"),
    (r",\s*(highlighting|underscoring|emphasizing|showcasing|ensuring|fostering)\b", "Superficial '-ing' tail clause (Humanizer Rule #3)"),
    (r"\bgreat question!\b|\bcertainly!\b|\babsolutely!\b", "Chatbot sycophancy artifact (Humanizer Rule #19)"),
]


def lint_email(subject: str, body: str, step: int = 1, is_breakup: bool = False, bounce_rate: float = 0.0, has_attachments: bool = False, synthetic_warmup_active: bool = False) -> dict:
    issues = []
    warnings = []
    suggestions = []

    # 1. Verify cloned skill installations exist
    if not (EMAIL_MARKETING_BIBLE_DIR / "SKILL.md").exists():
        warnings.append("Missing services/email-marketing-bible/SKILL.md")
    if not (HUMANIZER_DIR / "SKILL.md").exists():
        warnings.append("Missing services/humanizer/SKILL.md")

    # 2. Deliverability Circuit Breaker (email-marketing-bible/references/thresholds.md)
    if bounce_rate >= DELIVERABILITY_THRESHOLDS["hard_bounce_stop_gate"]:
        issues.append(
            f"STOP GATE TRIGGERED: Hard bounce rate {bounce_rate:.2%} >= 2.00% ceiling (email-marketing-bible). Clean sequence catch-alls before sending."
        )
    if synthetic_warmup_active:
        warnings.append(
            "Validity Heatwave Risk (email-marketing-bible/references/cold-email.md): Synthetic warmup (e.g. TrulyInbox) detected on active cold mailbox."
        )

    # 3. Subject Line Checks (email-marketing-bible/references/cold-email.md)
    subj_clean = (subject or "").strip()
    subj_words = [w for w in subj_clean.split() if w]
    if step == 1 and re.match(r"^(re:|fwd:)", subj_clean, flags=re.I):
        issues.append("Deceptive 'Re:' or 'Fwd:' prefix on cold Step 1 subject is banned by email-marketing-bible.")
    if len(subj_words) > DELIVERABILITY_THRESHOLDS["subject_max_words"]:
        warnings.append(f"Subject has {len(subj_words)} words (target <= {DELIVERABILITY_THRESHOLDS['subject_max_words']} words for mobile inbox preview).")
    if "!" in subj_clean:
        warnings.append("Exclamation mark in cold subject line lowers executive credibility.")
    upper_words = [w for w in subj_words if len(w) > 3 and w.isupper()]
    if upper_words:
        warnings.append(f"ALL-CAPS word(s) in subject {upper_words} trigger spam filters.")

    # 4. Body Word Count, Links, Attachments & Opt-Out (email-marketing-bible)
    # Strip merge tags lightly when counting words
    words = re.findall(r"\b[\w'-]+\b", body or "")
    word_count = len(words)
    min_w = DELIVERABILITY_THRESHOLDS["breakup_min_words"] if is_breakup else DELIVERABILITY_THRESHOLDS["cold_email_min_words"]
    max_w = DELIVERABILITY_THRESHOLDS["breakup_max_words"] if is_breakup else DELIVERABILITY_THRESHOLDS["cold_email_max_words"]
    if word_count < min_w:
        warnings.append(f"Body is {word_count} words (below {min_w}-word cold email sweet spot).")
    elif word_count > max_w + 15:
        issues.append(f"Body is {word_count} words (exceeds {max_w}-word email-marketing-bible cold limit; trim fluff).")
    elif word_count > max_w:
        warnings.append(f"Body is {word_count} words (slightly above {max_w}-word ideal cold range).")

    links = re.findall(r"https?://[^\s)>\"']+", body or "")
    if step == 1 and len(links) > 2:
        issues.append(f"Cold Step 1 contains {len(links)} URLs (max 1-2 links including opt-out to protect inbox placement).")
    if step == 1 and has_attachments:
        issues.append("Cold Step 1 has file attachments — strictly reserve attachments for Step 2 on-thread or post-reply.")

    if not re.search(r"\b(unsubscribe|opt out|opt-out|stop receiving|not relevant)\b", body or "", flags=re.I):
        warnings.append("No clear opt-out phrase ('unsubscribe' / 'opt out') detected in body.")

    # 5. Humanizer 26-Rule Scan (services/humanizer/SKILL.md)
    lower_body = f" {(body or '').lower()} "
    for word, repl in AI_SLOP_WORDS.items():
        pat = rf"\b{re.escape(word.strip())}\b"
        if re.search(pat, lower_body):
            issues.append(f"Humanizer AI-vocabulary flag: '{word.strip()}' -> replace with '{repl}'.")
            suggestions.append(f"Replace '{word.strip()}' with '{repl}'")

    for regex, explanation in BANNED_PHRASES:
        m = re.search(regex, body or "", flags=re.I)
        if m:
            issues.append(f"Humanizer pattern flag ('{m.group(0)}'): {explanation}")

    em_dashes = (body or "").count("—") + (body or "").count("--")
    if em_dashes > 1:
        warnings.append(f"Humanizer Rule #13 (Em-dash overuse): found {em_dashes} em-dashes; use at most 1 per short email.")

    emojis = re.findall(r"[\U0001F300-\U0001FAFF\u2600-\u27BF]", body or "")
    if emojis:
        warnings.append(f"Humanizer Rule #16 (Emojis in B2B copy): found {emojis}; remove decorative emojis.")

    passed = len(issues) == 0
    return {
        "passed": passed,
        "word_count": word_count,
        "link_count": len(links),
        "em_dash_count": em_dashes,
        "issues": issues,
        "warnings": warnings,
        "suggestions": suggestions,
    }


def run_self_test() -> int:
    bad = lint_email(
        subject="Re: REVOLUTIONARY AI Game-Changer for Your Hotel!",
        body=(
            "Hi John,\n\nI hope this email finds you well! In today's fast-paced hospitality landscape, "
            "RingAssist serves as a seamless, cutting-edge AI receptionist — delving into every guest call — "
            "underscoring our commitment to excellence. It's not just an answering service; it's a holistic "
            "transformation! Leverage our robust platform in order to elevate your bookings."
        ),
        step=1,
        bounce_rate=0.045,
        has_attachments=True,
        synthetic_warmup_active=True,
    )
    good = lint_email(
        subject="Missed front-desk calls at The Shelbourne",
        body=(
            "Hi Martin,\n\n"
            "When the front desk at The Shelbourne is busy checking guests in at 3pm or running a single night "
            "auditor overnight, reservation calls often ring out to voicemail, pushing direct callers straight "
            "onto Booking.com.\n\n"
            "RingAssist answers overflow and after-hours hotel calls in under a second, handles room availability "
            "and concierge questions in natural voice, and books commission-free stays directly.\n\n"
            "Open to hearing a 60-second live sample call for your property? Just reply 'yes' and I'll send it over.\n\n"
            "Best,\nWidad Kamran\nIf not relevant, reply 'unsubscribe' to opt out."
        ),
        step=1,
        bounce_rate=0.004,
    )
    print("=== SELF-TEST: SLOPPY AI / HIGH-BOUNCE EMAIL (MUST FAIL) ===")
    print(json.dumps(bad, indent=2))
    print("\n=== SELF-TEST: CLEAN HUMANIZED + BIBLE-COMPLIANT EMAIL (MUST PASS) ===")
    print(json.dumps(good, indent=2))
    assert not bad["passed"], "Expected bad sample to fail!"
    assert good["passed"], f"Expected clean sample to pass, got issues: {good['issues']}"
    print("\n[OK] Both services/email-marketing-bible and services/humanizer gates verified successfully!")
    return 0


def main():
    parser = argparse.ArgumentParser(description="Lint outbound copy against email-marketing-bible + humanizer.")
    parser.add_argument("--subject", default="", help="Email subject line")
    parser.add_argument("--body", default="", help="Email body string")
    parser.add_argument("--body-file", default="", help="Path to file containing email body")
    parser.add_argument("--step", type=int, default=1, help="Sequence step number (default: 1)")
    parser.add_argument("--breakup", action="store_true", help="Use breakup step word-count bounds")
    parser.add_argument("--bounce-rate", type=float, default=0.0, help="Current sequence bounce rate (0.0-1.0)")
    parser.add_argument("--self-test", action="store_true", help="Run built-in verification self-test")
    args = parser.parse_args()

    if args.self_test:
        sys.exit(run_self_test())

    body = args.body
    if args.body_file:
        body = Path(args.body_file).read_text(encoding="utf-8")
    res = lint_email(args.subject, body, step=args.step, is_breakup=args.breakup, bounce_rate=args.bounce_rate)
    print(json.dumps(res, indent=2))
    sys.exit(0 if res["passed"] else 1)


if __name__ == "__main__":
    main()
