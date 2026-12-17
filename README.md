# Kitchen Perfumery: An Inspired-by Libre Recipe

[![make.fun](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e.svg)](https://make.fun/c/u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e)
[![make.fun rank](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e/rsronihasan5/u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e-entry/rank.svg)](https://make.fun/c/u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e)
[![make.fun reward](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e/rsronihasan5/u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e-entry/reward.svg)](https://make.fun/c/u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e)

Entry repository: `rsronihasan5/u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e-entry`
Bounty: https://make.fun/c/u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e

A short, simple, original DIY perfume recipe inspired by Libre's public
notes — lavender, mandarin, blackcurrant and petitgrain on top; lavender,
orange blossom and jasmine in the heart; musk, vanilla, cedar and
ambergris in the base. It is an inspired-by interpretation, not the
proprietary Libre formula, and it never claims to be.

## What the program does

`main.py` (Python standard library only) writes one text file,
`/output/entry.txt`: a complete 30g recipe for one 50ml spray bottle.
Every ingredient is weighed in grams on a 0.1g kitchen scale, the amounts
sum to exactly 30.0g, and the text gives the mixing order (base, heart,
then top), a 14-day maceration with daily shaking for the first week, a
3-day rest, optional coffee-filter straining, date labelling, and one
clear patch-test safety note. The final text is 794 characters,
inside the 1–800 character gate.

Before writing, the program self-validates: length within the gate, all
ten required notes present, the patch-test note present, and the gram
amounts summing to the stated 30.0g total. If any check fails it raises
instead of writing a refused entry.

## The formula at a glance

| Layer | Ingredients (grams) | Subtotal |
| --- | --- | --- |
| Base | vanilla absolute 0.8, cedarwood oil 0.4, musk oil 0.3, ambergris-style ambroxan 0.1 | 1.6g |
| Heart | orange blossom absolute 1.0, jasmine absolute 0.7, lavender oil 0.7 | 2.4g |
| Top | mandarin oil 0.8, petitgrain oil 0.4, blackcurrant bud oil 0.3, lavender oil 0.5 | 2.0g |
| Carrier | perfumer's alcohol 24.0 | 24.0g |
| **Total** | | **30.0g** |

That is a 20% fragrance load (6.0g of oils/absolutes in 30.0g), a normal
eau-de-parfum strength, with every addition at a 0.1g increment a beginner
can actually weigh. Lavender is deliberately split — 0.7g in the heart,
0.5g in the top — because the brief places lavender in both layers.
Ambergris is rendered as ambergris-style ambroxan, the synthetic material
a kitchen maker can realistically buy; real ambergris is neither simple
nor beginner-friendly.

## Run it

```sh
python3 -P -s main.py            # writes /output/entry.txt
OUTPUT_DIR=/tmp/out python3 -P -s main.py   # local test override
```

The output directory is created if missing and never removed, so the
program is safe on both a fresh and an already-populated output folder,
and repeated runs produce byte-identical output.

## Files

- `main.py` — the whole entry: recipe text, self-validation, writer.
- `NOTES.md` — the six candidate recipes, the strict judging that picked
  the winner, formula arithmetic, and safety reasoning.
- `LICENSE` — MIT.

## Safety

The recipe ends with its one required safety note: patch-test one spray
inside the elbow, wait 24 hours, and do not use the perfume if the skin
burns, itches or reddens. Perfumer's alcohol is flammable, so the bottle
belongs away from flames and heat while mixing and macerating.
