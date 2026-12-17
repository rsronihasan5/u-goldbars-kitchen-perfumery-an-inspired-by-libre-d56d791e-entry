#!/usr/bin/env python3
"""Write the Kitchen Perfumery inspired-by Libre recipe to entry.txt.

Standard library only. The grader runs this as ``python3 -P -s main.py``
and reads ``/output/entry.txt``; OUTPUT_DIR overrides the output directory
for local testing. The output directory is created if needed and is never
removed, so fresh and already-populated output folders both work and
repeated runs are byte-identical.

Before anything is written, :func:`validate` re-checks every invariant the
entry depends on -- the 1-800 character gate, all ten required notes, the
patch-test safety note, and the formula arithmetic (each addition positive
and weighable on a 0.1g scale, summing to the stated 30.0g total, with each
amount actually printed in the text). A failed check raises instead of
writing an entry the gate would refuse.
"""

import os
import sys
from pathlib import Path

ENTRY = """Libre-Inspired Kitchen Perfume (30g, one 50ml spray bottle)
An original inspired-by blend, not Libre's formula. Put the clean bottle on a 0.1g scale; tare after each addition.
Base first: vanilla absolute 0.8g, cedarwood oil 0.4g, musk oil 0.3g, ambergris-style ambroxan 0.1g.
Heart next: orange blossom absolute 1.0g, jasmine absolute 0.7g, lavender oil 0.7g.
Top last: mandarin oil 0.8g, petitgrain oil 0.4g, blackcurrant bud oil 0.3g, lavender oil 0.5g.
Add perfumer's alcohol 24.0g (30.0g total), cap and shake 1 minute. Macerate in a cool, dark cupboard 14 days, shaking gently daily for 7 days; rest 3 days, strain through a coffee filter if cloudy, and label with the date.
Safety: patch-test one spray inside your elbow and wait 24 hours; do not use it if skin burns, itches or reddens."""

# Every weighed addition, in the order the recipe adds them. Lavender is
# split across heart (0.7g) and top (0.5g), matching the brief, which
# places lavender in both layers.
AMOUNTS_G = [
    0.8, 0.4, 0.3, 0.1,   # base: vanilla, cedarwood, musk, ambroxan
    1.0, 0.7, 0.7,        # heart: orange blossom, jasmine, lavender
    0.8, 0.4, 0.3, 0.5,   # top: mandarin, petitgrain, blackcurrant, lavender
    24.0,                 # perfumer's alcohol carrier
]

REQUIRED_NOTES = [
    "lavender", "mandarin", "blackcurrant", "petitgrain",
    "orange blossom", "jasmine", "musk", "vanilla", "cedar",
    "ambergris",
]


def validate(text):
    """Fail loudly rather than write an entry the gate would refuse.

    Checks, in order: the text is a non-blank string inside the 1-800
    character gate with no leading/trailing whitespace to waste budget;
    every required note and the patch-test safety note are present; and
    the formula arithmetic is internally consistent -- each addition is
    positive, weighable at a 0.1g increment, printed in the text exactly
    as weighed, and the additions sum to the stated 30.0g total.
    """
    if not isinstance(text, str):
        raise TypeError(f"entry must be str, got {type(text).__name__}")
    if not 1 <= len(text) <= 800:
        raise ValueError(f"entry is {len(text)} chars, gate allows 1-800")
    if not text.strip():
        raise ValueError("entry is only white space")
    if text != text.strip():
        raise ValueError("entry has leading/trailing whitespace")
    lowered = text.lower()
    missing = [note for note in REQUIRED_NOTES if note not in lowered]
    if missing:
        raise ValueError(f"missing required notes: {missing}")
    if "patch-test" not in lowered or "24 hours" not in lowered:
        raise ValueError("missing patch-test safety note")
    for amount in AMOUNTS_G:
        if amount <= 0:
            raise ValueError(f"non-positive addition: {amount}g")
        if round(amount * 10) != amount * 10:
            raise ValueError(f"addition not weighable on a 0.1g scale: {amount}g")
        if f"{amount:.1f}g" not in text:
            raise ValueError(f"amount {amount:.1f}g not printed in entry text")
    total = round(sum(AMOUNTS_G), 10)
    if total != 30.0:
        raise ValueError(f"formula sums to {total}g, not 30.0g")
    if "30.0g total" not in text:
        raise ValueError("stated total missing from entry text")


def main():
    validate(ENTRY)
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    target.write_text(ENTRY, encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
