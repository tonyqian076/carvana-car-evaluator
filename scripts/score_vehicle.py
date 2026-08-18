#!/usr/bin/env python3
"""Calculate a transparent Carvana vehicle score from rubric inputs."""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

WEIGHTS = {
    "history": 20,
    "mechanical": 18,
    "condition": 15,
    "safety": 10,
    "value": 15,
    "ownership": 10,
    "fit": 7,
    "transaction": 5,
}

VIN_RE = re.compile(r"^[A-HJ-NPR-Z0-9]{17}$")


def validate(data: dict) -> list[str]:
    errors: list[str] = []
    vin = str(data.get("vin", "")).upper()
    if not VIN_RE.fullmatch(vin):
        errors.append("vin must contain 17 valid VIN characters (I, O, and Q excluded)")
    categories = data.get("categories")
    if not isinstance(categories, dict):
        return errors + ["categories must be an object"]
    for name in WEIGHTS:
        entry = categories.get(name)
        if not isinstance(entry, dict):
            errors.append(f"missing category: {name}")
            continue
        score = entry.get("score")
        confidence = entry.get("confidence")
        if not isinstance(score, (int, float)) or not 0 <= score <= 100:
            errors.append(f"{name}.score must be between 0 and 100")
        if not isinstance(confidence, (int, float)) or not 0 <= confidence <= 1:
            errors.append(f"{name}.confidence must be between 0 and 1")
    for field in ("hard_stops", "unresolved_caps"):
        if field in data and not isinstance(data[field], list):
            errors.append(f"{field} must be an array")
    return errors


def band(score: float) -> str:
    if score >= 88:
        return "Strong buy, subject to PPI"
    if score >= 78:
        return "Buy if fit and price hold"
    if score >= 68:
        return "Negotiate or compare"
    if score >= 55:
        return "High caution; reserve only pending evidence/PPI"
    return "Walk"


def calculate(data: dict) -> dict:
    rows = []
    total = 0.0
    confidence = 0.0
    for name, weight in WEIGHTS.items():
        entry = data["categories"][name]
        weighted = float(entry["score"]) * weight / 100
        total += weighted
        confidence += float(entry["confidence"]) * weight
        rows.append({
            "category": name,
            "weight": weight,
            "score": round(float(entry["score"]), 1),
            "weighted": round(weighted, 2),
            "confidence": round(float(entry["confidence"]) * 100, 1),
        })

    hard_stops = data.get("hard_stops", [])
    caps = data.get("unresolved_caps", [])
    total = round(total, 1)
    if hard_stops:
        verdict = "Walk"
    elif caps and total > 69:
        total = 69.0
        verdict = "High caution; reserve only pending evidence/PPI"
    else:
        verdict = band(total)

    return {
        "vehicle": data.get("vehicle", "Unknown vehicle"),
        "vin": str(data["vin"]).upper(),
        "score": total,
        "confidence": round(confidence, 1),
        "verdict": verdict,
        "hard_stops": hard_stops,
        "unresolved_caps": caps,
        "categories": rows,
    }


def render_markdown(result: dict) -> str:
    lines = [
        f"# {result['vehicle']}",
        "",
        f"**{result['verdict']} — {result['score']}/100; evidence confidence {result['confidence']}%.**",
        "",
        f"VIN: `{result['vin']}`",
        "",
        "| Category | Weight | Score | Weighted | Confidence |",
        "|---|---:|---:|---:|---:|",
    ]
    for row in result["categories"]:
        lines.append(
            f"| {row['category'].title()} | {row['weight']} | {row['score']} | "
            f"{row['weighted']} | {row['confidence']}% |"
        )
    if result["hard_stops"]:
        lines.extend(["", "Hard stops: " + "; ".join(result["hard_stops"])])
    if result["unresolved_caps"]:
        lines.extend(["", "Unresolved caps: " + "; ".join(result["unresolved_caps"])])
    return "\n".join(lines) + "\n"


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("input", type=Path)
    parser.add_argument("--json", action="store_true", help="emit JSON instead of Markdown")
    args = parser.parse_args()
    try:
        data = json.loads(args.input.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2
    errors = validate(data)
    if errors:
        print("error: " + "; ".join(errors), file=sys.stderr)
        return 2
    result = calculate(data)
    print(json.dumps(result, indent=2) if args.json else render_markdown(result), end="")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

