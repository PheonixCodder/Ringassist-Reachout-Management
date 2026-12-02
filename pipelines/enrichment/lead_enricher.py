"""Zero-Credit Website Domain, Decision-Maker & Vertical Pain-Opener Enricher."""
import argparse
import csv
import json
import re
import sys
import urllib.parse
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from pipelines.config.settings import ENRICHED_DIR

EMAIL_RE = re.compile(r"[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+")


def extract_root_domain(url: str) -> str:
    if not url:
        return ""
    u = url.strip()
    if not u.startswith("http"):
        u = "https://" + u
    host = urllib.parse.urlparse(u).netloc.lower()
    return host[4:] if host.startswith("www.") else host


def crawl_emails_from_site(url: str) -> list:
    if not url:
        return []
    base = url.strip()
    if not base.startswith("http"):
        base = "https://" + base
    base = base.rstrip("/")
    found = set()
    for path in ("", "/contact", "/contact-us", "/about", "/about-us"):
        try:
            req = urllib.request.Request(base + path, headers={"User-Agent": "Mozilla/5.0"})
            with urllib.request.urlopen(req, timeout=5) as r:
                html = r.read(200_000).decode("utf-8", errors="ignore")
            for em in EMAIL_RE.findall(html):
                el = em.lower().rstrip(".")
                if not any(el.endswith(ext) for ext in (".png", ".jpg", ".jpeg", ".svg", ".webp", ".css", ".js")):
                    found.add(el)
        except Exception:
            continue
    return sorted(found)


def build_opener(vertical: str, business_name: str) -> str:
    if vertical == "hotels":
        return f"When the front desk at {business_name} is busy checking guests in or running lean overnight, reservation calls can slip to voicemail and push direct callers onto OTAs."
    if vertical == "restaurants":
        return f"During peak dinner service at {business_name}, reservation and group-booking calls often ring while the floor team is seating tables."
    if vertical == "dental":
        return f"When reception at {business_name} is checking in chairside patients or on another line, new-patient and emergency dental calls often hit voicemail."
    return f"Saw {business_name}'s operations and wanted to share a quick way to capture every inbound call automatically."


def main():
    parser = argparse.ArgumentParser(description="Enrich raw Google Maps CSV into data/enriched/.")
    parser.add_argument("--input-csv", required=True)
    parser.add_argument("--vertical", required=True, choices=["hotels", "restaurants", "dental"])
    args = parser.parse_args()

    in_path = Path(args.input_csv)
    rows = list(csv.DictReader(in_path.open("r", encoding="utf-8-sig")))
    ENRICHED_DIR.mkdir(parents=True, exist_ok=True)
    out_path = ENRICHED_DIR / f"enriched_{args.vertical}_{in_path.name}"

    enriched = []
    for r in rows:
        name = r.get("title") or r.get("name") or r.get("organization_name") or "your venue"
        web = r.get("website") or ""
        dom = extract_root_domain(web)
        emails = [e.strip().lower() for e in (r.get("emails") or "").split(",") if "@" in e]
        if not emails and web:
            emails = crawl_emails_from_site(web)
        best_email = next((e for e in emails if dom and e.endswith("@" + dom)), emails[0] if emails else "")
        r["corporate_domain"] = dom
        r["email"] = best_email
        r["website_attested"] = str(bool(best_email))
        r["custom_pain_opener"] = build_opener(args.vertical, name)
        enriched.append(r)

    if enriched:
        with out_path.open("w", encoding="utf-8", newline="") as f:
            w = csv.DictWriter(f, fieldnames=list(enriched[0].keys()))
            w.writeheader()
            w.writerows(enriched)
    print(json.dumps({"processed": len(enriched), "with_email": sum(1 for x in enriched if x.get("email")), "output": str(out_path)}, indent=2))


if __name__ == "__main__":
    main()
