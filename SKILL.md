---
name: carvana-car-evaluator
description: Evaluate and compare Carvana or other US used-car listings with a VIN-first, evidence-backed 100-point rubric. Use when Codex needs to inspect a listing, decode a VIN, review title/accident/odometer/ownership history, check recalls and reliability, assess tires/brakes/fluids/keys and other commonly missed costs, estimate market value and ownership risk, create a pre-purchase inspection plan, or recommend buy, negotiate, reserve pending inspection, or walk away.
---

# Carvana Car Evaluator

Produce a skeptical, source-backed assessment. Treat the listing as a lead, not proof of condition. Never represent a score as a substitute for an independent pre-purchase inspection (PPI).

## Workflow

1. Capture the listing URL, asking price, shipping charge, year/make/model/trim, mileage, location, drivetrain, powertrain, options, imperfections, prior use, keys, and VIN. Use the browser only when authorized.
2. Validate the 17-character VIN. Cross-check decoded year/make/model/engine/plant against the listing. Stop and flag any mismatch.
3. Perform the VIN-first checks in [references/vin-and-sources.md](references/vin-and-sources.md). Distinguish vehicle-specific facts from model-level patterns.
4. Inspect photos and disclosures using [references/condition-and-consumables.md](references/condition-and-consumables.md). Mark anything not shown or unreadable as unknown—not satisfactory.
5. Research model/year/powertrain reliability, recalls, technical service bulletins when accessible, crash ratings, theft/insurance exposure, and region-specific rust/flood risks.
6. Compare the out-the-door acquisition cost against same-generation, same-powertrain, similar-trim and similar-mileage listings. Adjust for history, condition, remaining warranty, shipping, tires, brakes, keys, and near-term maintenance.
7. Score every category using [references/rubric.md](references/rubric.md). Apply hard-stop and score-cap rules before the final verdict.
8. For repeatable arithmetic, populate the JSON format described in the rubric and run `python3 scripts/score_vehicle.py input.json`.
9. Return the report in [references/report-template.md](references/report-template.md). Cite every current external fact near the claim.

## Evidence rules

- Prefer primary sources: NHTSA, manufacturer recall/service sites, EPA, IIHS, government title systems, the listing, and the supplied history report.
- Use commercial history reports as evidence, not guarantees. A clean report does not prove no accident or damage occurred.
- Do not infer a closed recall merely because no open recall is shown; verify by VIN where possible.
- Separate `verified`, `reported`, `inferred`, and `unknown` facts.
- Record the as-of date for prices, recalls, warranties, and active listings.
- Never fabricate accident, title, service, ownership, or maintenance history.
- If a paywall or unavailable report blocks verification, state exactly what remains unknown and reduce confidence.

## Decision discipline

- Apply hard stops even when the numerical score is high.
- Do not award points for missing information.
- Recommend an independent PPI during Carvana's return window, including scan-tool diagnostics and a lift inspection.
- Treat refundable reservation/purchase steps, financing, insurance, trade-in, and checkout as external actions requiring user confirmation.
- Compare the top candidates side by side when evaluating more than one car; include score, confidence, hard stops, immediate spend, five-year risk, and best-use fit.

## Required output

Always include:

- Verdict and overall score out of 100
- Evidence confidence (High/Medium/Low and percentage)
- Category score table
- VIN identity and history findings
- Safety/recall status
- Mechanical and model-specific risks
- Tires, brakes, fluids, battery, glass, lights, HVAC, keys, spare/repair kit, and underbody observations
- Fair-value range, effective acquisition cost, and immediate/12-month spend range
- Hard stops, unknowns, and seller/Carvana questions
- Delivery-day and return-window inspection checklist
- Clear next action: buy, negotiate, reserve pending PPI, compare, or walk

