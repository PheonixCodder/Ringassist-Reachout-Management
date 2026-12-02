# Spec 01 — Multi-Region Google Maps & SERP Lead Discovery

> **Spec ID:** `SPEC-01`
> **Implementation Script:** [`pipelines/scraping/maps_lead_scraper.py`](file:///C:/Users/ubaid/OneDrive/Desktop/ringassist/pipelines/scraping/maps_lead_scraper.py)
> **Services:** [`services/google-maps-scraper-kit`](file:///C:/Users/ubaid/OneDrive/Desktop/ringassist/services/google-maps-scraper-kit) (`:8080`) & [`services/openserp`](file:///C:/Users/ubaid/OneDrive/Desktop/ringassist/services/openserp) (`:7000`)

## 1. Purpose
Discover verified local businesses (Hotels, Restaurants, Dental & Medical Clinics) via the local Dockerized Google Maps Scraper (`http://localhost:8080`) and enterprise AI Data Buyers (AI Labs, Data Aggregators, AI Foundries) via OpenSERP (`http://localhost:7000`) and web search.

## 2. Mandatory Output Schema & Storage
- All raw Google Maps exports **must** be saved under [`data/raw_maps/`](file:///C:/Users/ubaid/OneDrive/Desktop/ringassist/data/raw_maps/) (never at workspace root).
- Required fields: `title`, `website`, `phone`, `emails`, `category`, `address`, `review_rating`, `review_count`, and optional `--socials`.
- Suppress noisy internal Maps columns (`cid`, `data_id`, `thumbnail`, `popular_times`, `user_reviews`) unless explicitly needed.
