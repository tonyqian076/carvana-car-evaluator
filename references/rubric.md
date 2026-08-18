# Scoring rubric

## Table of contents

- Scoring method
- Categories
- Hard stops and caps
- Verdict bands
- Input format

## Scoring method

Score each category from 0–100, then apply its weight. Evidence confidence is separate and never boosts quality. Use confidence values of 1.0 (verified primary or direct evidence), 0.75 (credible report), 0.5 (reasonable inference), 0.25 (weak/partial), or 0 (unknown).

| Category | Weight |
|---|---:|
| VIN, title, accident, odometer, ownership history | 20 |
| Mechanical reliability and maintenance | 18 |
| Current condition and consumables | 15 |
| Safety, recalls, and crash protection | 10 |
| Price and market value | 15 |
| Ownership cost and financial risk | 10 |
| Buyer fit and usability | 7 |
| Transaction, warranty, and delivery risk | 5 |

Start at 100 within each category and deduct only for supported risks. Use the anchors below; interpolate when necessary. Document every deduction.

## Categories

### 1. VIN and history — 20%

- 90–100: VIN matches; clean title evidence; consistent odometer; routine ownership pattern; no material accident, flood, fire, theft, lemon/buyback, structural or airbag concern.
- 70–89: minor damage or incomplete service/ownership evidence with no identity conflict.
- 40–69: accident of uncertain severity, rental/fleet use with extra wear risk, long registration gaps, repeated auctions, sparse history, or suspicious chronology.
- 0–39: branded/title anomaly, odometer inconsistency, structural/airbag/flood/fire evidence, VIN mismatch, unresolved theft/lien concern, or history unavailable despite material warning signs.

Check title brands, accident severity/location, structural statements, airbags, odometer chronology, owner count, commercial/rental/lease/fleet use, registration states, rust/flood geography, auction events/photos, theft/lien where legally available, service chronology, emissions/inspection events, and open campaigns.

### 2. Mechanical reliability and maintenance — 18%

Assess the exact model year, engine, transmission, drivetrain, and build date—not the model name alone. Consider known failure modes, maintenance proof, overdue time/mileage services, cold-start behavior, warning lights, leaks, noises, shifting, steering/suspension, cooling, AWD/4WD service, hybrid/EV battery health, charging, and diagnostic scan results.

- 90–100: strong powertrain record, maintenance documented, no symptoms, no overdue major service.
- 70–89: average reliability or small documentation gaps; manageable scheduled work.
- 40–69: meaningful known failure exposure, poor records, symptoms, overdue major service, or expensive component uncertainty.
- 0–39: active powertrain fault, overheating, severe leak/noise, transmission problem, battery degradation incompatible with use, or likely imminent major repair.

### 3. Condition and consumables — 15%

Use the complete checklist in `condition-and-consumables.md`. Include immediate replacement cost in value calculations.

- 90–100: even cosmetic condition, safe matched tires, healthy brakes/battery, two keys, all equipment working, no corrosion/leaks.
- 70–89: ordinary wear and limited near-term consumables.
- 40–69: multiple unknowns, mismatched/aged tires, near-limit brakes, missing key, cosmetic repair evidence, weak battery, damaged glass, or deferred fluids.
- 0–39: unsafe tire/brake condition, serious corrosion, active leak, water intrusion, damaged restraint/glass/lighting, or multiple major undisclosed defects.

### 4. Safety and recalls — 10%

Assess VIN-specific open recalls, remedy availability, crash ratings, crash-avoidance equipment, tire recalls, airbag status, ADAS calibration after glass/body work, child-seat needs, headlights, and theft susceptibility.

- 90–100: no unresolved material recall; strong protection; expected equipment present and functional.
- 70–89: average protection or recall with readily available remedy.
- 40–69: remedy delay, weak key crash result, missing desired safety feature, or uncertain ADAS repair/calibration.
- 0–39: do-not-drive recall, unavailable critical remedy, compromised restraint system, or safety equipment fault.

### 5. Price and market value — 15%

Compare effective acquisition cost: price + shipping + mandatory fees + immediate repairs/maintenance, excluding taxes that apply equally to alternatives. Use at least three credible comparable listings when possible. Normalize generation, trim, engine, drivetrain, mileage, history, condition, geography, and warranty.

- 90–100: at least 8% below adjusted market with no offsetting defect.
- 80–89: 3–8% below.
- 65–79: within ±3%.
- 40–64: 3–10% above.
- 0–39: over 10% above, or price cannot be justified due to material unknowns.

### 6. Ownership cost and financial risk — 10%

Estimate depreciation, fuel/electricity, insurance, taxes/registration, routine maintenance, tires, brakes, expected repairs, warranty coverage, financing/APR, and resale liquidity. Penalize negative equity, costly proprietary parts, premium fuel, poor efficiency, high theft/insurance exposure, or nearing warranty cliffs.

### 7. Buyer fit and usability — 7%

Score the user's actual needs: seating/cargo, parking, commute, range/charging, climate, snow, towing, accessibility, comfort, tech, fuel availability, garage dimensions, and expected annual mileage. Do not let a bargain compensate for a poor fit.

### 8. Transaction, warranty, and delivery risk — 5%

Assess return-window timing, PPI access, shipping delays/fees, registration/title timing, warranty exclusions, financing terms, trade-in coupling, insurance start date, delivery damage documentation, and whether the user can reject/return the car without losing material nonrefundable costs.

## Hard stops and caps

Recommend `walk` regardless of score for a VIN mismatch, confirmed title washing/odometer fraud, unresolved theft identity, active severe safety defect, structural damage that conflicts with the buyer's stated tolerance, flood/fire damage, or seller refusal to allow essential verification.

Cap the verdict at `reserve pending PPI` and the score at 69 when any of these are unresolved: title brand ambiguity, accident severity/airbag uncertainty, material leak/noise/warning light, hybrid/EV battery-health uncertainty, missing history report with red flags, or unsafe tire/brake evidence.

Cap confidence at 60% without a VIN-specific history source. Cap confidence at 70% without current tire/brake evidence. Cap confidence at 80% without an independent PPI/scan. A clean history report does not remove the PPI cap.

## Verdict bands

| Final score | Default verdict |
|---|---|
| 88–100 | Strong buy, subject to PPI |
| 78–87 | Buy if fit and price hold |
| 68–77 | Negotiate or compare |
| 55–67 | High caution; reserve only pending evidence/PPI |
| 0–54 | Walk |

Override the band downward when a hard stop or cap applies. Never override upward.

## Input format

```json
{
  "vehicle": "2022 Example Model Trim",
  "vin": "1HGBH41JXMN109186",
  "categories": {
    "history": {"score": 85, "confidence": 0.75},
    "mechanical": {"score": 80, "confidence": 0.5},
    "condition": {"score": 72, "confidence": 0.5},
    "safety": {"score": 90, "confidence": 1.0},
    "value": {"score": 75, "confidence": 0.75},
    "ownership": {"score": 70, "confidence": 0.5},
    "fit": {"score": 95, "confidence": 1.0},
    "transaction": {"score": 80, "confidence": 0.75}
  },
  "hard_stops": [],
  "unresolved_caps": ["No independent PPI"]
}
```

