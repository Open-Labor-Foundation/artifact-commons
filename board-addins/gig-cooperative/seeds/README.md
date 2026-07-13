# CGDC Seed — Common Ground Delivery Cooperative

Reference seed for a gig worker delivery platform cooperative (Portland, OR).

## What it seeds

**seed_cgdc.py** — base cooperative configuration
- Settings + business profile
- 7 board chairs (ops, finance, legal, hr, strategy, rnd, ops/dispatch)
- 35 worker agents (5 per chair)
- 8 active worker tasks
- Treasury income ($43,200)
- 3 business member billing customers
- 4 pending member governance votes

**seed_cgdc_ext.py** — cooperative-specific artifact set
- `service_catalog` — 3 service verticals, delivery terms, fee structure
- `member_interaction_protocol` — 8-stage order flow, member capabilities, communication channels
- `earnings_distribution_model` — 6-step distribution waterfall, $28/hr earnings floor (proposed), income smoothing fund
- `dispute_resolution_protocol` — 6 dispute categories, 3-level adjudication chain, bias monitoring
- `onboarding_track` — delivery worker track + business member track, all stages and steps
- `professional_review_manifest` — 8 required professional reviews, go-live gate

## Usage

Run against a live commons-board API. Adjust `API` and `WS` at the top of each script.

```bash
python3 seed_cgdc.py
python3 seed_cgdc_ext.py
```

## Notes

- Dollar amounts in the earnings model (floor, smoothing caps, reserve rate) are proposed values for illustration. They are member decisions and must go through a member vote before adoption.
- The professional_review_manifest lists 8 required professional reviews. The cooperative may not go live until the minimum required categories (legal, labor, financial, insurance, food_safety, regulatory) are approved.
- All artifact outputs carry advisory notices — outputs from AI workers do not constitute legal, financial, or professional advice.
