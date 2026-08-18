# VIN-first research

## Table of contents

- Identity
- History
- Safety and technical research
- Market and cost research
- Evidence hierarchy

## Identity

1. Extract the VIN from the listing's Vehicle Details section and the linked history-report URL when available.
2. Validate 17 characters and exclude I, O, and Q. Apply the North American check digit when applicable.
3. Decode through NHTSA vPIC and compare year, make, model, body, engine, restraint system, plant, and model-year character with the listing.
4. Record mismatches before any scoring. Do not “correct” a mismatch by assumption.

## History

Collect VIN-specific evidence for:

- Current and prior title brands: salvage, rebuilt, flood, fire, junk, lemon/buyback, hail, manufacturer buyback, nonrepairable
- Accident dates, severity, impact area, tow/airbag/structural indicators, and repair documentation
- Odometer readings in chronological order; flag reversals, implausible annual mileage, or long gaps
- Owners, use type (personal, lease, rental, fleet, taxi/rideshare), auction/dealer churn, registration states, and long inactive periods
- Service history and time/mileage-based maintenance
- Theft, lien, export/import, and auction imagery where lawfully available
- Flood/rust exposure based on registration geography and event dates; treat geography as a risk lead, not proof

Useful US sources include the Carvana-linked report, NMVTIS-approved providers, NICB VINCheck, manufacturer owner portals when authorized, and state inspection/title records where public. Commercial reports may omit events; reconcile contradictions instead of choosing the more favorable source.

## Safety and technical research

- Query NHTSA recalls by VIN and by year/make/model; VIN lookup answers open-recall status while model lookup helps find campaigns needing verification.
- Check the manufacturer's recall portal for the VIN and remedy availability.
- Review NHTSA complaints as signals, not incidence rates; account for fleet size and duplicates.
- Use NHTSA and IIHS crash tests for the exact generation/body style. Do not merge results across redesigns.
- Search manufacturer technical service bulletins and warranty extensions when accessible. A bulletin is not automatically a defect or recall.
- For repaired glass/body areas near cameras or radar, request ADAS calibration documentation.
- For EVs/hybrids, seek battery state of health, warranty in-service date, fast-charge history when available, charging function, thermal-management faults, and battery recalls.

## Market and cost research

Use same-generation, engine, drivetrain and broadly similar trim/mileage comparisons. Prefer active local listings plus at least one valuation source. Record date, geography, asking versus transaction-price limitation, shipping, certification/warranty differences, and each adjustment.

Estimate immediate and 12-month work from actual evidence. Typical forgotten adjustments include a second key, four matched tires, alignment, brakes, 12-V battery, windshield/ADAS calibration, fluids, overdue spark plugs/belts, registration, premium fuel, EV charging equipment, and insurance deductibles.

## Evidence hierarchy

1. Direct inspection/PPI, VIN-specific government or manufacturer result
2. VIN-specific reputable history report or documented invoice
3. Listing disclosure and timestamped photos
4. Model-level primary technical/safety evidence
5. Credible secondary research
6. Owner anecdotes and forums as leads only

