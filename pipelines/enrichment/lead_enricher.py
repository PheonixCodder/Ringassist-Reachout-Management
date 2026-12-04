"""Zero-Credit Website Domain, Decision-Maker, +92 WhatsApp & Vertical Pain-Opener Enricher."""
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
PK_PHONE_SPLIT_RE = re.compile(r"[,;/|\n]+|\b(?:or|ext\.?|extension)\b", re.IGNORECASE)
VERTICAL_CHOICES = ["hotels", "restaurants", "dental", "dermatology", "cosmetology", "clinics", "general"]


def normalize_pk_phone(raw_phone: str) -> dict:
    """Normalize Pakistani phone strings into E.164 (+92...) and classify Mobile/WhatsApp vs Landline.

    Examples:
      '0300-8451234'       -> {'normalized_phone': '+923008451234', 'whatsapp_mobile': '+923008451234', 'phone_type': 'Mobile / WhatsApp'}
      '+92 321 4567890'    -> {'normalized_phone': '+923214567890', 'whatsapp_mobile': '+923214567890', 'phone_type': 'Mobile / WhatsApp'}
      '(042) 3575-1234'    -> {'normalized_phone': '+924235751234', 'whatsapp_mobile': '', 'phone_type': 'Landline'}
      '+92 21 35831234'    -> {'normalized_phone': '+922135831234', 'whatsapp_mobile': '', 'phone_type': 'Landline'}
      '051-8441234'        -> {'normalized_phone': '+92518441234',  'whatsapp_mobile': '', 'phone_type': 'Landline'}
    """
    if not raw_phone or not str(raw_phone).strip():
        return {"normalized_phone": "", "whatsapp_mobile": "", "phone_type": ""}

    mobiles = []
    landlines = []
    others = []

    for chunk in PK_PHONE_SPLIT_RE.split(str(raw_phone)):
        chunk = chunk.strip()
        if not chunk:
            continue
        digits = re.sub(r"\D", "", chunk)
        if not digits:
            continue

        # Strip international exit prefix 0092 -> 92
        if digits.startswith("0092"):
            digits = digits[2:]

        # Handle +92 (0) 3xx... or +92 (0) 42... -> 92...
        if digits.startswith("920") and len(digits) >= 12:
            nat = digits[3:]
        elif digits.startswith("92") and len(digits) >= 11:
            nat = digits[2:]
        elif digits.startswith("0") and len(digits) >= 9:
            nat = digits[1:]
        elif len(digits) == 10 and digits.startswith("3"):
            nat = digits
        else:
            if chunk.startswith("+"):
                others.append("+" + digits)
            continue

        # Mobile / WhatsApp in Pakistan: 3xx + 7 digits = 10 national digits
        if nat.startswith("3") and len(nat) == 10:
            e164 = f"+92{nat}"
            if e164 not in mobiles:
                mobiles.append(e164)
        # Landline / UAN in Pakistan: area code (21, 42, 51, 41, 52, 55, 61, 71, 81, 91, etc.) + 7-9 digits, or 800 toll-free
        elif (nat[0] in "2456789" and 8 <= len(nat) <= 11) or nat.startswith("111"):
            e164 = f"+92{nat}"
            if e164 not in landlines:
                landlines.append(e164)

    if mobiles:
        return {
            "normalized_phone": mobiles[0],
            "whatsapp_mobile": mobiles[0],
            "phone_type": "Mobile / WhatsApp",
        }
    if landlines:
        return {
            "normalized_phone": landlines[0],
            "whatsapp_mobile": "",
            "phone_type": "Landline",
        }
    if others:
        return {
            "normalized_phone": others[0],
            "whatsapp_mobile": "",
            "phone_type": "International / Other",
        }
    return {"normalized_phone": "", "whatsapp_mobile": "", "phone_type": ""}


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
    if vertical in ("dermatology", "cosmetology"):
        return f"When the front desk at {business_name} is assisting in-clinic patients, WhatsApp booking inquiries and consultation calls can pile up unanswered."
    if vertical == "clinics":
        return f"During busy OPDs at {business_name}, patient appointment calls and WhatsApp voice notes often wait while reception handles walk-ins."
    return f"Saw {business_name}'s operations and wanted to share a quick way to capture every inbound call automatically."


def main():
    parser = argparse.ArgumentParser(description="Enrich raw Google Maps CSV into data/enriched/.")
    parser.add_argument("--input-csv", required=True)
    parser.add_argument("--vertical", required=True, choices=VERTICAL_CHOICES)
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
        phone_info = normalize_pk_phone(r.get("phone") or r.get("Phone") or "")
        r["corporate_domain"] = dom
        r["email"] = best_email
        r["normalized_phone"] = phone_info["normalized_phone"]
        r["whatsapp_mobile"] = phone_info["whatsapp_mobile"]
        r["phone_type"] = phone_info["phone_type"]
        r["website_attested"] = str(bool(best_email))
        r["custom_pain_opener"] = build_opener(args.vertical, name)
        enriched.append(r)

    if enriched:
        with out_path.open("w", encoding="utf-8", newline="") as f:
            w = csv.DictWriter(f, fieldnames=list(enriched[0].keys()))
            w.writeheader()
            w.writerows(enriched)
    print(json.dumps({
        "processed": len(enriched),
        "with_email": sum(1 for x in enriched if x.get("email")),
        "with_whatsapp_mobile": sum(1 for x in enriched if x.get("whatsapp_mobile")),
        "output": str(out_path),
    }, indent=2))


if __name__ == "__main__":
    main()
