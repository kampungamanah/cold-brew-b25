"""The 3-Minute Barista Cold Brew Concentrate Formula.

Writes one home cold brew concentrate recipe (at most 180 characters)
to /output/entry.txt.

Formula logic:
- Concentrate ratio 1:5 (100 g coffee to 500 g water) brews strong.
- Diluting 1 part concentrate with 2 parts water lands the finished
  cup at 1:15, a balanced drinking strength.
- Coarse, crumb-size grounds, an 18-hour fridge steep, and two passes
  through paper keep extraction clean and sweet.
- The pro secret: never squeeze the filter. Squeezing forces bitter
  fine grounds through, so the concentrate stays free of bitterness.
- Three minutes is the hands-on prep; the fridge does the steeping.
"""

import os
import sys

# Brew parameters (grams, hours, parts).
DOSE_G = 100            # coffee dose
CONCENTRATE_RATIO = 5   # 1 part coffee to 5 parts water
STEEP_HOURS = 18        # fridge steep
DILUTION_PARTS = 2      # 1 part concentrate to 2 parts water
STIR_SECONDS = 30
FILTER_PASSES = 2
STORAGE_DAYS = 7

WATER_G = DOSE_G * CONCENTRATE_RATIO
FINAL_RATIO = CONCENTRATE_RATIO * (1 + DILUTION_PARTS)


def build_entry():
    """Assemble the recipe text from the brew parameters."""
    return (
        f"3-min: {DOSE_G}g coarse coffee (crumb-size)+{WATER_G}g cold "
        f"filtered water (1:{CONCENTRATE_RATIO}) in jar. "
        f"Stir {STIR_SECONDS}s; fridge {STEEP_HOURS}h. "
        f"Paper-filter {FILTER_PASSES}x; don't squeeze, bitter fines. "
        f"Dilute 1:{DILUTION_PARTS} over ice. Chill {STORAGE_DAYS}d max."
    )


def self_check(entry):
    """Verify the entry against the gate and the recipe brief."""
    checks = []

    def record(name, ok):
        checks.append((name, ok))
        return ok

    record("1-180 characters", 1 <= len(entry) <= 180)
    record("not only whitespace", bool(entry.strip()))
    record("exact coffee grams", f"{DOSE_G}g" in entry)
    record("exact water grams", f"{WATER_G}g" in entry)
    record("water matches ratio", WATER_G == DOSE_G * CONCENTRATE_RATIO)
    record("concentrate ratio stated", f"1:{CONCENTRATE_RATIO}" in entry)
    record("grind cue stated", "coarse" in entry and "crumb-size" in entry)
    record("steep time stated", f"{STEEP_HOURS}h" in entry)
    record("dilution ratio stated", f"1:{DILUTION_PARTS}" in entry)
    record("finished cup lands at 1:15", FINAL_RATIO == 15)
    record("bitterness secret stated", "squeeze" in entry and "bitter" in entry)
    record("jar and fridge steps stated", "jar" in entry and "fridge" in entry)
    record("storage limit stated", f"{STORAGE_DAYS}d" in entry)
    record("plain ASCII text", entry.isascii())

    failed = [name for name, ok in checks if not ok]
    if failed:
        raise SystemExit(f"self-check failed: {', '.join(failed)}")
    return checks


def main():
    entry = build_entry()
    checks = self_check(entry)

    output_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(entry)

    print(f"entry: {entry}")
    print(f"characters: {len(entry)} / 180")
    print(f"bytes: {len(entry.encode('utf-8'))}")
    print(f"formula: {DOSE_G}g coffee + {WATER_G}g water "
          f"(1:{CONCENTRATE_RATIO}), dilute 1:{DILUTION_PARTS} "
          f"-> finished cup 1:{FINAL_RATIO}")
    print(f"self-check: {len(checks)}/{len(checks)} passed")
    return 0


if __name__ == "__main__":
    sys.exit(main())
