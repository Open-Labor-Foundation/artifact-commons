# Gig Worker Cooperative — CA Pack

A commons-board configuration pack for platform-based gig worker delivery cooperatives.

## What this pack installs

**Artifact types** added to your board:

| Type | Purpose |
|---|---|
| `service_catalog` | What the cooperative offers, delivery terms, fee structure |
| `member_interaction_protocol` | Order flow, member capabilities, communication channels |
| `earnings_distribution_model` | Revenue waterfall, earnings floor, income smoothing |
| `dispute_resolution_protocol` | Dispute categories, escalation paths, adjudication authority |
| `onboarding_track` | Step-by-step onboarding for delivery workers and business members |
| `professional_review_manifest` | Required professional sign-offs and go-live gate |

**Navigation** added under "Cooperative":
- Service Catalog
- How We Operate
- Earnings Model
- Disputes
- Member Onboarding

## Reference implementation

The `seeds/` directory contains seed scripts for the Common Ground Delivery Cooperative (CGDC) — a Portland, OR gig worker delivery cooperative. Run these against a live CB instance to see a fully populated example.

```bash
python3 seeds/seed_base.py
python3 seeds/seed_ext.py
```

## Advisory

All artifact outputs are advisory. Dollar amounts in the earnings model (floor, smoothing caps, reserve rate) are proposed values and must go through a member vote before adoption. Professional review is required before any cooperative goes live — see `professional_review_manifest` for the required categories.

## Compatibility

- commons-board: `>=1.0.0`
- Author: Open Labor Foundation
