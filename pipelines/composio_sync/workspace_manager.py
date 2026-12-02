"""Repo-Scoped Composio, Service Bootstrap & Workspace Health Manager."""
import argparse
import json
import os
import shutil
import subprocess
import sys
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from pipelines.config.settings import (
    AI_BUYERS_DATA_DIR,
    CACHE_DIR,
    EMAIL_MARKETING_BIBLE_DIR,
    ENRICHED_DIR,
    GMAPS_KIT_DIR,
    GOOGLE_ASSETS,
    HUMANIZER_DIR,
    MCP_CONFIG_PATH,
    PLUGIN_MCP_CONFIG_PATH,
    PLUGIN_MCP_EXAMPLE_PATH,
    RAW_MAPS_DIR,
    REPO_ROOT,
    SEQUENCES,
    SERVICES_DIR,
    SERVICE_ENDPOINTS,
    UPSTREAM_SERVICE_REPOS,
    VERIFIED_BATCHES_DIR,
    load_mcp_config,
)


def ping(url: str) -> bool:
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=2):
            return True
    except Exception:
        return False


def bootstrap_workspace(composio_key: str = "", skip_clone: bool = False) -> dict:
    actions = []

    # 1. Ensure local working directories exist
    for folder in (CACHE_DIR, RAW_MAPS_DIR, ENRICHED_DIR, VERIFIED_BATCHES_DIR, AI_BUYERS_DATA_DIR, SERVICES_DIR):
        if not folder.exists():
            folder.mkdir(parents=True, exist_ok=True)
            actions.append(f"Created directory: {folder.relative_to(REPO_ROOT)}")

    # 2. Scaffold local gitignored MCP configs from committed example template
    api_key = (composio_key or os.environ.get("COMPOSIO_API_KEY") or "").strip()
    if PLUGIN_MCP_EXAMPLE_PATH.exists():
        template_text = PLUGIN_MCP_EXAMPLE_PATH.read_text(encoding="utf-8")
        if api_key:
            template_text = template_text.replace("<YOUR_COMPOSIO_API_KEY>", api_key)

        for target in (MCP_CONFIG_PATH, PLUGIN_MCP_CONFIG_PATH):
            if not target.exists():
                target.parent.mkdir(parents=True, exist_ok=True)
                target.write_text(template_text, encoding="utf-8")
                actions.append(f"Created {target.relative_to(REPO_ROOT)} from mcp_config.example.json")
            elif api_key:
                cur = target.read_text(encoding="utf-8")
                if "<YOUR_COMPOSIO_API_KEY>" in cur:
                    target.write_text(cur.replace("<YOUR_COMPOSIO_API_KEY>", api_key), encoding="utf-8")
                    actions.append(f"Injected Composio API key into {target.relative_to(REPO_ROOT)}")

    # 3. Clone any missing upstream repositories in services/
    cloned = {}
    if not skip_clone and shutil.which("git"):
        for name, repo_url in UPSTREAM_SERVICE_REPOS.items():
            dest = SERVICES_DIR / name
            if dest.exists() and any(dest.iterdir()):
                cloned[name] = "already_present"
                continue
            print(f"[bootstrap] Cloning {name} from {repo_url} ...", flush=True)
            rc = subprocess.call(["git", "clone", "--depth", "1", repo_url, str(dest)])
            cloned[name] = "cloned_ok" if rc == 0 else f"clone_failed_rc_{rc}"
            actions.append(f"Service {name}: {cloned[name]}")

    # 4. Pull Git LFS objects if git-lfs is installed
    if shutil.which("git-lfs"):
        subprocess.call(["git", "lfs", "install", "--local"], cwd=str(REPO_ROOT))
        actions.append("Configured local Git LFS hooks")

    return {"bootstrap_actions": actions, "services_repo_state": cloned}


def build_status_report() -> dict:
    mcp = load_mcp_config()
    composio_hdrs = ((mcp.get("mcpServers") or {}).get("composio") or {}).get("headers") or {}
    key_val = composio_hdrs.get("x-consumer-api-key", "")
    key_ready = bool(key_val and "<YOUR_COMPOSIO_API_KEY>" not in key_val)

    return {
        "mcp_servers_configured": list((mcp.get("mcpServers") or {}).keys()),
        "composio_api_key_populated": key_ready,
        "skills_and_services_installed": {
            "email_marketing_bible": (EMAIL_MARKETING_BIBLE_DIR / "SKILL.md").exists(),
            "humanizer": (HUMANIZER_DIR / "SKILL.md").exists(),
            "google_maps_scraper_kit": (GMAPS_KIT_DIR / "scripts" / "scrape.py").exists(),
            "openserp_repo": (SERVICES_DIR / "openserp" / "Dockerfile").exists(),
            "reacher_repo": (SERVICES_DIR / "reacher").exists(),
        },
        "docker_endpoints_reachable": {k: ping(v) for k, v in SERVICE_ENDPOINTS.items()},
        "registered_sequences": SEQUENCES,
        "google_workspace_assets": GOOGLE_ASSETS,
    }


def main():
    parser = argparse.ArgumentParser(description="Bootstrap or inspect RingAssist MCP, skill repos, and Docker service health.")
    parser.add_argument("--status", action="store_true", help="Show complete system status")
    parser.add_argument("--bootstrap", action="store_true", help="Clone missing services/* repos and scaffold local .mcp.json")
    parser.add_argument("--composio-key", default="", help="Optional Composio API key to inject into .mcp.json during --bootstrap")
    parser.add_argument("--skip-clone", action="store_true", help="Skip cloning upstream services/* repos during --bootstrap")
    args = parser.parse_args()

    output = {}
    if args.bootstrap:
        output["bootstrap"] = bootstrap_workspace(composio_key=args.composio_key, skip_clone=args.skip_clone)

    output["status"] = build_status_report()
    print(json.dumps(output if args.bootstrap else output["status"], indent=2))


if __name__ == "__main__":
    main()
