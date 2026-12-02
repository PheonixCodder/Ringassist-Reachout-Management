---
name: google-maps-scraper
description: Scrape Google Maps business listings (business name, address, phone number, email, website, ratings, review counts, categories, and optional socials) using the local google-maps-scraper service. Use whenever the user asks for local business leads, Google Maps scraping, business directory queries, or contact enrichment for places.
---

# Google Maps Scraper Skill for RingAssist

This skill runs and controls the local Google Maps Scraper engine (`http://localhost:8080`) to extract structured business leads into `data/raw_maps/`. All paths below are relative to the repository root so they work on any team member's machine.

## Service Endpoints & Paths
- **Local Service URL:** `http://localhost:8080`
- **OpenAPI / Swagger Docs:** `http://localhost:8080/api/docs`
- **RingAssist Pipeline Wrapper (Recommended):** `pipelines/scraping/maps_lead_scraper.py`
- **Upstream Kit Location:** `services/google-maps-scraper-kit/` (auto-cloned by `python pipelines/composio_sync/workspace_manager.py --bootstrap`)
- **Direct Runner Script:** `services/google-maps-scraper-kit/scripts/scrape.py`

---

## 1. Verifying & Starting the Service

Before initiating a scrape, verify if the local container service is running:

```bash
curl -s http://localhost:8080/api/v1/jobs
```

If the connection is refused:
1. Ensure `services/google-maps-scraper-kit` is cloned:
   ```bash
   python pipelines/composio_sync/workspace_manager.py --bootstrap
   ```
2. Ensure Docker Desktop / Docker Engine is running (`docker ps`), then bring up the scraper container from the repository root:
   ```bash
   docker compose -f services/docker-compose.yml up -d google-maps-scraper
   ```
3. Wait 5–10 seconds and test `http://localhost:8080/api/v1/jobs` again.

---

## 2. Scraping Leads (Recommended Methods)

### A. RingAssist Parameterized Pipeline Wrapper (Saves directly to `data/raw_maps/`)
```bash
python pipelines/scraping/maps_lead_scraper.py --query "boutique hotels in Dublin" --city "Dublin, Ireland" --vertical hotels --depth 5 --socials
```

### B. Automatic Geocoding via Direct Runner (`--city`)
```bash
python services/google-maps-scraper-kit/scripts/scrape.py "cosmetic clinics in Sydney" --city "Sydney, Australia" --depth 5 --output data/raw_maps/sydney_clinics.csv
```

### C. Explicit Coordinates
```bash
python services/google-maps-scraper-kit/scripts/scrape.py "restaurants in Austin TX" 30.2672 -97.7431 --depth 5 --output data/raw_maps/austin_restaurants.csv
```

### D. Batch Keywords File
```bash
python services/google-maps-scraper-kit/scripts/scrape.py --keywords-file services/google-maps-scraper-kit/examples/queries.example.txt --city "Toronto, Canada" --output data/raw_maps/toronto_batch.csv
```

---

## 3. Direct REST API Workflow

### Step 1: Create Job (`POST http://localhost:8080/api/v1/jobs`)
Required JSON fields: `keywords` (array), `lat` (string), `lon` (string), `max_time` (integer seconds).
```json
{
  "name": "lead_job",
  "keywords": ["dental clinics in Melbourne"],
  "lat": "-37.8136",
  "lon": "144.9631",
  "max_time": 300,
  "depth": 5,
  "email": true,
  "fast_mode": false,
  "zoom": 15,
  "radius": 10000,
  "lang": "en"
}
```

### Step 2: Poll Job Status (`GET http://localhost:8080/api/v1/jobs/<job_id>`)
Poll `Status` until it transitions from `"working"` to `"ok"` (or `"failed"`).

### Step 3: Download CSV (`GET http://localhost:8080/api/v1/jobs/<job_id>/download`)
Save downloaded CSVs under `data/raw_maps/`.

---

## 4. Output Data Standards

### Primary Lead Columns:
- `title`: Business name
- `phone`: Phone number
- `emails`: Extracted email addresses
- `website`: Official website
- `category`: Business category/niche
- `address`: Formatted physical address
- `review_rating`: Google rating (`1.0` to `5.0`)
- `review_count`: Total reviews count
- `socials` (if `--socials` enabled): Instagram, Facebook, LinkedIn

### Fields to Suppress by Default:
Coordinates (`lat`/`lon`), `place_id`, `data_id`, `cid`, `thumbnail`, `images`, `open_hours`, `popular_times`, `reviews_link`, `user_reviews`.

---

## 5. Rate Limits, Proxies & Deliverability Handoff
- **Depth:** Start with `--depth 5` (~20–40 listings per query).
- **Concurrency:** Run one job at a time per local IP unless proxies are configured.
- **Mandatory Next Step (`ADR-004`):** Never enroll raw scraped emails directly into Apollo or Gmail. Always run `pipelines/enrichment/lead_enricher.py` followed by `pipelines/verification/multi_layer_verifier.py` (`safe_to_send == True`).
