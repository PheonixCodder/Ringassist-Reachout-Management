# RingAssist External Services & Cloned Knowledge Repositories (`services/`)

| Directory | Upstream Source | Port / Type | Role in RingAssist Architecture |
| :--- | :--- | :--- | :--- |
| `google-maps-scraper-kit/` | Local Dockerized Scraper + `scripts/scrape.py` | `http://localhost:8080` | Scrapes Hotels, Restaurants, and Dental/Medical Clinics with websites, emails, phones, reviews & socials into `data/raw_maps/`. |
| `openserp/` | `karust/openserp` | `http://localhost:7000` | Multi-engine Google/Bing/DuckDuckGo SERP API for zero-credit LinkedIn decision-maker discovery. |
| `reacher/` | `reacherhq/check-if-email-exists` | `http://localhost:8081` | Layer 3 Rust SMTP, catch-all, disposable & role-account email verifier. |
| `truemail/` | `truemail-rb/truemail` | `http://localhost:8082` | Layer 4 Ruby regex, MX, MX-blacklist & SMTP validator. |
| `email-verifier/` | `umuterturk/email-verifier` | `http://localhost:8083` | Layer 5 Go high-concurrency DNS/MX/catch-all/SMTP verifier. |
| `email-marketing-bible/` | `CosmoBlk/email-marketing-bible` (v2.8.4) | Knowledge Skill + Copy Gate | Deliverability & cold-email playbook (`<2%` bounce stop gate, `50–125` word cold copy, Heatwave warmup rules) wired into `.agents/skills/email-marketing-bible/` and `pipelines/copy_engine/humanizer_and_bible_linter.py`. |
| `humanizer/` | `blader/humanizer` (v4.0.0) | Knowledge Skill + Copy Gate | 26-rule anti-AI writing engine wired into `.agents/skills/humanizer/` and `pipelines/copy_engine/humanizer_and_bible_linter.py`. |
| `opengtm/` | `debpalash/OpenGTM` (v4.0+ Go runtime) | `http://localhost:3000` + Built-in MCP Server | Self-hosted open-source Clay/GTM workspace (Go API + Worker + Scheduler + PostgreSQL + Redis + Chromium + MCP server) for cost-ordered enrichment waterfalls, cited company/person research, intent monitoring, suppression normalization & multi-channel outreach. |

## Quick Commands (Run from Repository Root)
```bash
# 1. Fresh-clone bootstrap (clones all 7 service repos + scaffolds local .mcp.json)
python pipelines/composio_sync/workspace_manager.py --bootstrap

# 2. Start Dockerized scraping & SERP microservices (:8080 & :7000)
docker compose -f services/docker-compose.yml up -d google-maps-scraper openserp

# 3. (Optional) Start full stack including Reacher SMTP verifier (:8081)
docker compose -f services/docker-compose.yml --profile verifiers up -d

# 4. Run Copy & Deliverability Gate self-test (email-marketing-bible + humanizer)
python pipelines/copy_engine/humanizer_and_bible_linter.py --self-test

# 5. Check workspace, MCP, skill & service health
python pipelines/composio_sync/workspace_manager.py --status
```
