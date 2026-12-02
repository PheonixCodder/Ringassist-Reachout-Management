"""
Apollo Pre-Enrollment Gate & Sequence Cleanup Auditor.
Enforces:
  1. Gate 1: 6-Layer Email Verification (safe_to_send == True)
  2. Gate 2: Copy & Deliverability Gate (services/email-marketing-bible + services/humanizer)
  3. Gate 3: Deduplication & Catch-All Rejection
"""
import argparse
import csv
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from pipelines.config.settings import SEQUENCES, VERIFIED_BATCHES_DIR, BOUNCEBAN_CACHE_PATH, MX_CACHE_PATH
from pipelines.verification.multi_layer_verifier import verify_single_email, load_json_cache, save_json_cache
from pipelines.copy_engine.humanizer_and_bible_linter import lint_email


def main():
    parser = argparse.ArgumentParser(description="Prepare 100% verified Apollo batch or inspect sequence registry.")
    parser.add_argument("--status", action="store_true", help="Print registered Apollo sequences")
    parser.add_argument("--input-csv", help="Enriched CSV to filter down to 100% safe_to_send leads")
    parser.add_argument("--sequence", choices=["hotels", "restaurant", "dental"], default="hotels")
    parser.add_argument("--subject", default="", help="Optional sequence Step 1 subject to lint before batch export")
    parser.add_argument("--body-file", default="", help="Optional sequence Step 1 body file to lint before batch export")
    args = parser.parse_args()

    if args.status:
        print(json.dumps(SEQUENCES, indent=2))
        return

    if args.subject or args.body_file:
        body = Path(args.body_file).read_text(encoding="utf-8") if args.body_file else ""
        copy_report = lint_email(args.subject, body, step=1)
        if not copy_report["passed"]:
            print("BLOCKED BY COPY GATE (humanizer + email-marketing-bible):")
            print(json.dumps(copy_report, indent=2))
            sys.exit(1)

    if args.input_csv:
        in_path = Path(args.input_csv)
        rows = list(csv.DictReader(in_path.open("r", encoding="utf-8-sig")))
        mx_cache = load_json_cache(MX_CACHE_PATH)
        bb_cache = {k.lower().strip(): v for k, v in load_json_cache(BOUNCEBAN_CACHE_PATH).items()}
        seen = set()
        clean = []
        rejected = 0
        for r in rows:
            em = (r.get("email") or "").strip().lower()
            if not em or em in seen:
                rejected += 1
                continue
            seen.add(em)
            v = verify_single_email(em, website=r.get("website", ""), mx_cache=mx_cache, bb_cache=bb_cache)
            if v["safe_to_send"]:
                r["safe_to_send"] = "True"
                r["verification_verdict"] = v["verdict"]
                clean.append(r)
            else:
                rejected += 1
        save_json_cache(MX_CACHE_PATH, mx_cache)
        VERIFIED_BATCHES_DIR.mkdir(parents=True, exist_ok=True)
        out_path = VERIFIED_BATCHES_DIR / f"apollo_ready_{args.sequence}_{in_path.name}"
        if clean:
            with out_path.open("w", encoding="utf-8", newline="") as f:
                w = csv.DictWriter(f, fieldnames=list(clean[0].keys()))
                w.writeheader()
                w.writerows(clean)
        print(json.dumps({"sequence": SEQUENCES[args.sequence], "safe_to_enroll": len(clean), "rejected": rejected, "output": str(out_path)}, indent=2))


if __name__ == "__main__":
    main()
