#!/usr/bin/env python3
"""Kitchen Perfumery - an inspired-by La Vie Est Belle recipe.

Writes one short DIY perfume recipe (1-800 characters) to
/output/entry.txt, built only from the public notes: blackcurrant and
pear on top, iris, jasmine and orange blossom at the heart, praline,
vanilla, patchouli and tonka bean at the base. Every accord is weighed
in grams and the nine accords add up to a 10.00 g concentrate.
"""

import os
from pathlib import Path

ENTRY = """Inspired-by floral gourmand perfume (not an original or proprietary formula).

Weigh fragrance accords on a 0.01 g scale:
Top: blackcurrant 0.60 g, pear 0.60 g.
Heart: iris 1.20 g, jasmine 1.00 g, orange blossom 0.80 g.
Base: praline 1.30 g, vanilla 1.50 g, patchouli 1.50 g, tonka bean 1.50 g.
Fragrance concentrate total: 10.00 g.

Blend the base accords, then the heart accords, then the top accords until uniform. Add 40.00 g perfumer's alcohol and shake for 30 seconds. Finished batch total: 50.00 g. Pour into a clean, airtight bottle and mature sealed in a cool, dark place for 2-4 weeks; do not shake during maturation.

Patch-test a small amount of the finished perfume on skin first; discontinue use if irritation occurs."""

MAX_CHARS = 800
ACCORD_GRAMS = (0.60, 0.60, 1.20, 1.00, 0.80, 1.30, 1.50, 1.50, 1.50)


def validate(entry: str) -> None:
    if not 1 <= len(entry) <= MAX_CHARS:
        raise ValueError(f"Character count must be between 1 and {MAX_CHARS}.")
    if abs(sum(ACCORD_GRAMS) - 10.00) > 1e-9:
        raise ValueError("Accords must add up to the 10.00 g concentrate.")
    for note in (
        "blackcurrant", "pear", "iris", "jasmine", "orange blossom",
        "praline", "vanilla", "patchouli", "tonka bean",
    ):
        if note not in entry:
            raise ValueError(f"Recipe lost a public note: {note}")
    if not entry.rstrip().endswith("discontinue use if irritation occurs."):
        raise ValueError("Recipe must end with the patch-test note.")


def main() -> None:
    validate(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    output_path.write_text(ENTRY, encoding="utf-8", newline="")
    written = output_path.read_text(encoding="utf-8")
    if written != ENTRY:
        raise RuntimeError("Read-back verification failed.")
    print(f"{output_path} ({len(written)} characters)")


if __name__ == "__main__":
    main()
