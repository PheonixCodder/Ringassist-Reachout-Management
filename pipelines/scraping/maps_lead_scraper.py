"""Parameterized Multi-Vertical Google Maps Lead Scraper Orchestrator."""
import argparse
import subprocess
import sys
from datetime import datetime
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from pipelines.config.settings import GMAPS_KIT_DIR, RAW_MAPS_DIR


VERTICAL_CHOICES = ["hotels", "restaurants", "dental", "dermatology", "cosmetology", "clinics", "general"]


def main():
    parser = argparse.ArgumentParser(description="Scrape Hotels, Restaurants, or Clinics into data/raw_maps/.")
    parser.add_argument("--query", required=True, help="Search query, e.g. 'boutique hotels in Dublin'")
    parser.add_argument("--city", required=True, help="City/Region for geocoding, e.g. 'Dublin, Ireland'")
    parser.add_argument("--vertical", default="general", choices=VERTICAL_CHOICES)
    parser.add_argument("--depth", type=int, default=5)
    parser.add_argument("--socials", action="store_true")
    args = parser.parse_args()

    RAW_MAPS_DIR.mkdir(parents=True, exist_ok=True)
    slug = "".join(c if c.isalnum() else "_" for c in f"{args.vertical}_{args.city}".lower()).strip("_")
    ts = datetime.now().strftime("%Y%m%d_%H%M%S")
    out_file = RAW_MAPS_DIR / f"{slug}_{ts}.csv"

    runner = GMAPS_KIT_DIR / "scripts" / "scrape.py"
    cmd = [sys.executable, str(runner), args.query, "--city", args.city, "--depth", str(args.depth), "--out", str(out_file)]
    if args.socials:
        cmd.append("--socials")
    print("Running:", " ".join(cmd))
    sys.exit(subprocess.call(cmd))


if __name__ == "__main__":
    main()
