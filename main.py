#!/usr/bin/env python3
# Kitchen perfumery: nine public notes, weighed, blended, matured.
import os
from pathlib import Path

RECIPE = """Inspired-by floral gourmand perfume (not an original or proprietary formula).

Weigh fragrance accords on a 0.01 g scale:
Top: blackcurrant 0.60 g, pear 0.60 g.
Heart: iris 1.20 g, jasmine 1.00 g, orange blossom 0.80 g.
Base: praline 1.30 g, vanilla 1.50 g, patchouli 1.50 g, tonka bean 1.50 g.
Fragrance concentrate total: 10.00 g.

Blend the base accords, then the heart accords, then the top accords until uniform. Add 40.00 g perfumer's alcohol and shake for 30 seconds. Finished batch total: 50.00 g. Pour into a clean, airtight bottle and mature sealed in a cool, dark place for 2-4 weeks; do not shake during maturation.

Patch-test a small amount of the finished perfume on skin first; discontinue use if irritation occurs."""
GRAMS = [0.60, 0.60, 1.20, 1.00, 0.80, 1.30, 1.50, 1.50, 1.50]
NOTES = ["blackcurrant", "pear", "iris", "jasmine", "orange blossom",
         "praline", "vanilla", "patchouli", "tonka bean"]


def guard(text):
    if not 1 <= len(text) <= 800:
        raise ValueError("recipe length out of range")
    if abs(sum(GRAMS) - 10.00) >= 1e-9:
        raise ValueError("accords must total 10.00 g")
    missing = [note for note in NOTES if note not in text]
    if missing:
        raise ValueError("public notes missing: " + ", ".join(missing))
    if not text.endswith("discontinue use if irritation occurs."):
        raise ValueError("patch-test note must close the recipe")
    return text


def emit(text):
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_text(text, encoding="utf-8", newline="")
    assert target.read_text(encoding="utf-8") == text
    print(len(text), "characters ->", target)


if __name__ == "__main__":
    emit(guard(RECIPE))
