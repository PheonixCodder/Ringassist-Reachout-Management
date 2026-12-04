"""Central configuration and registry constants for RingAssist 4-Tier Pipelines."""
from pathlib import Path
import json

REPO_ROOT = Path(__file__).resolve().parents[2]
SERVICES_DIR = REPO_ROOT / "services"
SKILLS_DIR = REPO_ROOT / ".agents" / "skills"
DATA_DIR = REPO_ROOT / "data"
CACHE_DIR = DATA_DIR / "cache"
RAW_MAPS_DIR = DATA_DIR / "raw_maps"
ENRICHED_DIR = DATA_DIR / "enriched"
VERIFIED_BATCHES_DIR = DATA_DIR / "verified_batches"
AI_BUYERS_DATA_DIR = DATA_DIR / "ai_data_buyers"
DOCS_DIR = REPO_ROOT / "docs"
REGISTRIES_DIR = REPO_ROOT / "registries"
MEMORY_DIR = REPO_ROOT / "memory"

# Resolve skill directories from services/ if cloned, falling back to committed .agents/skills/
EMAIL_MARKETING_BIBLE_DIR = (
    SERVICES_DIR / "email-marketing-bible"
    if (SERVICES_DIR / "email-marketing-bible" / "SKILL.md").exists()
    else SKILLS_DIR / "email-marketing-bible"
)
HUMANIZER_DIR = (
    SERVICES_DIR / "humanizer"
    if (SERVICES_DIR / "humanizer" / "SKILL.md").exists()
    else SKILLS_DIR / "humanizer"
)
GMAPS_KIT_DIR = SERVICES_DIR / "google-maps-scraper-kit"

UPSTREAM_SERVICE_REPOS = {
    "google-maps-scraper-kit": "https://github.com/Mahanaicoach/google-maps-scraper-kit.git",
    "openserp": "https://github.com/karust/openserp.git",
    "reacher": "https://github.com/reacherhq/check-if-email-exists.git",
    "truemail": "https://github.com/truemail-rb/truemail.git",
    "email-verifier": "https://github.com/umuterturk/email-verifier.git",
    "email-marketing-bible": "https://github.com/CosmoBlk/email-marketing-bible.git",
    "humanizer": "https://github.com/blader/humanizer.git",
    "opengtm": "https://github.com/debpalash/OpenGTM.git",
}

BOUNCEBAN_CACHE_PATH = CACHE_DIR / "bounceban_cache.json"
MX_CACHE_PATH = CACHE_DIR / "mx_cache.json"
MCP_CONFIG_PATH = REPO_ROOT / ".mcp.json"
PLUGIN_MCP_CONFIG_PATH = REPO_ROOT / ".agents" / "plugins" / "ringassist-mcp" / "mcp_config.json"
PLUGIN_MCP_EXAMPLE_PATH = REPO_ROOT / ".agents" / "plugins" / "ringassist-mcp" / "mcp_config.example.json"

SERVICE_ENDPOINTS = {
    "google_maps_scraper": "http://localhost:8080",
    "openserp": "http://localhost:7000",
    "reacher": "http://localhost:8081",
    "truemail": "http://localhost:8082",
    "email_verifier": "http://localhost:8083",
}

SEQUENCES = {
    "hotels": {
        "id": "6ac9acca1195280010a15452",
        "name": "Hotels Reachouts",
        "sender": "widad@ring-assist.net",
        "workspace": "widad_apollo",
    },
    "restaurant": {
        "id": "6a9397d6fcf12f001e786dda",
        "name": "Restaurant",
        "sender": "widad@ring-assist.net",
        "workspace": "widad_apollo",
    },
    "dental": {
        "id": "6b02b2091046f80020844afa",
        "name": "Dental Clinics",
        "sender": "ubaidullah@ring-assist.net",
        "workspace": "ubaidullah_apollo",
    },
}

GOOGLE_ASSETS = {
    "ai_buyers_responses_doc_id": "1vDBn4Ohlo2i1htc8wOv9mZw_6lm0jAAfmpA9zMWLKrs",
    "ai_buyers_directory_sheet_id": "1EENsjaT5utXOFve55FN4_eNIa3vLGRIj2jrOzD9BH7U",
    "frag_games_slides_deck_id": "1FGW2cLUngkeb_LSBdn17TiOIS8iSeXe4OGc9RpNoIho",
}

DELIVERABILITY_THRESHOLDS = {
    "hard_bounce_target_max": 0.01,
    "hard_bounce_stop_gate": 0.02,
    "cold_email_min_words": 50,
    "cold_email_max_words": 125,
    "breakup_min_words": 30,
    "breakup_max_words": 95,
    "subject_max_words": 7,
    "subject_max_chars": 50,
}


def load_mcp_config() -> dict:
    for candidate in (MCP_CONFIG_PATH, PLUGIN_MCP_CONFIG_PATH):
        if candidate.exists():
            try:
                return json.loads(candidate.read_text(encoding="utf-8"))
            except Exception:
                continue
    return {}
