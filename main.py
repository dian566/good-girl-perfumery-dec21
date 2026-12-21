#!/usr/bin/env python3
"""Write the Good Girl-inspired kitchen perfumery recipe for make.fun."""

import os

ENTRY = """Good Girl at the Kitchen Bench (50 g, inspired-by, seven notes only)
Weigh on a 0.1 g scale in a clean glass beaker: tonka bean 1.4 g, cacao 0.8 g, vanilla 1.6 g (warm sweet base); tuberose 2.2 g, jasmine sambac 1.8 g (bright floral heart); almond 1.2 g, coffee 1.0 g (nutty top). Use perfumery-grade oils or absolutes and obey each supplier's skin-use limit.
Add in that order, base then heart then top, and stir 2 minutes. Slowly add perfumer's alcohol 40.0 g, stirring as you pour: 50.0 g total, 20% fragrance. Pour into a dark glass spray bottle, cap, label with the date, shake 30 seconds.
Macerate and cure 4 weeks in a cool, dark cupboard: shake daily in week 1, then weekly. The almond-coffee opening softens into tuberose and jasmine over tonka, cacao and vanilla.
Safety: flammable, so no flame or heat nearby. Patch-test one spray inside the elbow and wait 24 hours; do not use it if skin turns red, itchy or sore. Avoid eyes and broken skin, and stop if irritation occurs."""


MAX_CHARS = 1000  # the brief caps the recipe at 1000 characters
# Fragrance weights in grams; with 40.0 g of alcohol they make a 50.0 g
# batch at 20% fragrance, each weight readable on a 0.1 g kitchen scale.
GRAMS = {
    "almond": 1.2,
    "coffee": 1.0,
    "tuberose": 2.2,
    "jasmine sambac": 1.8,
    "tonka bean": 1.4,
    "cacao": 0.8,
    "vanilla": 1.6,
}
ALCOHOL_G = 40.0
REQUIRED = ("Patch-test", "24 hours", "4 weeks", "flammable", "50.0 g")


def validate(entry: str) -> str:
    """Fail loudly if the recipe breaks the brief, instead of submitting junk."""
    if not entry.strip():
        raise ValueError("entry is empty")
    if len(entry) > MAX_CHARS:
        raise ValueError(f"entry is {len(entry)} chars, over the {MAX_CHARS} cap")
    total = sum(GRAMS.values()) + ALCOHOL_G
    if abs(total - 50.0) > 1e-9:
        raise ValueError(f"ingredients total {total} g, not the stated 50.0 g")
    lowered = entry.lower()
    for note, grams in GRAMS.items():
        if note not in lowered or f"{grams:.1f} g" not in entry:
            raise ValueError(f"entry must state {note} at {grams:.1f} g")
    missing = [anchor for anchor in REQUIRED if anchor not in entry]
    if missing:
        raise ValueError(f"entry is missing required anchors: {missing}")
    return entry


def main() -> None:
    entry = validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(entry + "\n")


if __name__ == "__main__":
    main()
