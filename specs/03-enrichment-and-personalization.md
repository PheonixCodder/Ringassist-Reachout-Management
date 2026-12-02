# Spec 03 — Zero-Credit Decision-Maker Enrichment & Personalization

> **Spec ID:** `SPEC-03`
> **Implementation Script:** [`pipelines/enrichment/lead_enricher.py`](file:///C:/Users/ubaid/OneDrive/Desktop/ringassist/pipelines/enrichment/lead_enricher.py)

## 1. Zero-Credit Enrichment Rules
- **Do Not Burn Apollo Credits Unapproved:** Always crawl the prospect's official website (`/`, `/about`, `/team`, `/our-team`, `/doctors`, `/dentists`, `/contact`, `/impressum`) and OpenSERP (`:7000`) before considering paid enrichment.
- **Zero Domain Fabrication:** Extract the exact root corporate domain from the official website URL. Never guess `<first-word>.com`.
- **Vertical Decision-Maker Hierarchy:**
  - *Hotels:* General Manager, Hotel Manager, Operations Director, Rooms Division Manager, Reservations Manager, Owner.
  - *Restaurants:* Owner, Co-Owner, Founder, Managing Director, General Manager.
  - *Dental & Medical Clinics:* Principal Dentist, Clinic Owner, Practice Principal, Medical Director, Practice Manager.
  - *AI Data Buyers:* Head of Data Partnerships / Acquisitions, Chief Content/Data Officer, VP AI/Research, Founder/CEO/CTO.
- **Output Storage:** Enriched CSVs are written strictly to [`data/enriched/`](file:///C:/Users/ubaid/OneDrive/Desktop/ringassist/data/enriched/).
