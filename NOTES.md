# Notes — Kitchen Perfumery: An Inspired-by Libre Recipe

Bounty: https://make.fun/c/u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e
Pool $2, 5 paid places, deadline 2026-12-20T01:05Z, entry fee verified
None and acceptingSubmissions=true via the API detail before building.
Harness program/v1; gate: /output/entry.txt is UTF-8 text of 1–800
characters. Judge: pairwise, one model, both orders, margin 1–5.

## What the judge rewards (from RULES.txt, read in full)

1. A short, simple, original DIY recipe inspired by Libre's public notes,
   with lavender, mandarin, blackcurrant, petitgrain, orange blossom,
   jasmine, musk, vanilla, cedar and ambergris all present.
2. Every ingredient amount in grams for one small bottle, in a formula a
   beginner could actually measure out.
3. An original inspired-by blend, not the proprietary formula, with top,
   heart and base notes built from the listed materials. The task text
   places lavender in BOTH the top and the heart.
4. Mixing and maceration steps short and simple enough for a kitchen
   table.
5. One clear patch-test safety note.
Length for its own sake does not count; theory and extra equipment hurt.

Design consequences: name all ten notes explicitly; split lavender across
top and heart exactly as the brief does; use 0.1g increments (a cheap
kitchen scale reads 0.1g; 0.01g amounts would fail criterion 2 for most
beginners); make the gram amounts sum exactly to a stated total; give the
mixing order, maceration length, shaking rhythm, rest, and finishing step
in two sentences; end on the patch test. Target 750–799 characters so the
recipe is complete without filler.

## Six candidate variants

### A — 30g, layered list, tare instruction (836 chars, over gate)

Libre-Inspired Kitchen Perfume (30g for one 50ml spray bottle) / original
blend disclaimer / bottle on a 0.1g scale, tare after each addition /
Top: lavender 0.5, mandarin 0.8, blackcurrant bud 0.3, petitgrain 0.4 /
Heart: lavender 0.7, orange blossom 1.0, jasmine 0.7 / Base: musk 0.3,
vanilla 0.8, cedarwood 0.4, ambergris-style ambroxan 0.1 / perfumer's
alcohol 24.0, total 30.0 / mix base-heart-top, shake 1 minute, macerate
14 days shaking daily 7 days, rest 3, coffee-filter, label / patch test.
Complete but 36 chars over the gate — unusable as written.

### B — 10g trial bottle (577 chars)

Top 0.7g + heart 0.7g + base 0.6g + alcohol 8.0g = 10.0g, 0.01g scale,
10-day maceration, patch test. Weaknesses: a 0.01g scale is extra
equipment a beginner may not own (criterion 2/4), several 0.1g additions
in a 10g batch are proportionally error-prone, and the short text leaves
room the judge reads as less complete.

### C — 30g, "notes" headings, 3-week maceration (724 chars)

Top 2.2g + heart 2.3g + base 1.5g + alcohol 24.0g = 30.0g. Complete and
valid, but lists top before base while the steps say weigh base first, so
the reader must reorder; no tare instruction, so cumulative weighing
errors creep in; 3 weeks is a longer wait than needed.

### D — 20g, amounts without "g" on each line (681 chars)

Top 1.4 + heart 1.6 + base 1.1 + alcohol 15.9 = 20.0g. Says "all amounts
in grams" once, but criterion 2 wants every amount in grams — a strict
judge can mark the bare numbers down. Also "ambergris oil" is a material
a beginner cannot really buy, and 15.9g of carrier looks fiddly.

### E — 30g, addition order as structure (669 chars)

Base first / heart next / top last, same winning formula as A, alcohol
24.0g, 30.0g total, shake 1 minute, 14-day maceration, rest 3 days,
coffee-filter, date-label, patch test. The structure IS the method: the
reader weighs in reading order, no reordering. Missing only the tare
instruction and the explicit not-the-formula disclaimer strength of A.

### F — 15g simple version (585 chars)

Top 1.0 + heart 1.2 + base 0.9 + alcohol 11.9 = 15.0g. Clean and valid,
but 11.9g carrier and the thinner steps read as the minimum build; less
complete on maceration detail than E.

## Strict judging

Scored 0–5 per criterion (notes/originality, grams/measurability,
top-heart-base structure, simple steps, patch test), gate as a hard fail:

| Variant | Chars | Notes | Grams | Structure | Steps | Safety | Verdict |
| --- | --- | --- | --- | --- | --- | --- | --- |
| A | 836 | 5 | 5 | 5 | 5 | 5 | FAIL — over 800 gate |
| B | 577 | 5 | 3 | 5 | 4 | 5 | 0.01g scale hurts |
| C | 724 | 5 | 5 | 4 | 4 | 5 | reorder + no tare |
| D | 681 | 5 | 3 | 5 | 4 | 5 | bare numbers, fake material |
| E | 669 | 5 | 5 | 5 | 5 | 5 | winner shape |
| F | 585 | 5 | 4 | 5 | 4 | 5 | minimum-build feel |

Winner: E's addition-order structure carrying A's formula, plus A's tare
instruction and disclaimer, tightened to 794 characters — near
the cap, no filler. Every sentence earns its place: title/bottle,
originality + scale + tare, three weighed layers, carrier + total, mix,
macerate, rest/filter/label, patch test.

## Formula arithmetic (final)

Base 0.8+0.4+0.3+0.1 = 1.6g. Heart 1.0+0.7+0.7 = 2.4g. Top
0.8+0.4+0.3+0.5 = 2.0g. Oils/absolutes total 6.0g; perfumer's alcohol
24.0g; batch 30.0g exactly. Fragrance load 20% — eau-de-parfum strength,
strong enough that the lavender/orange-blossom heart survives the citrus
top, dilute enough to spray. Lavender totals 1.2g (0.7 heart + 0.5 top),
the largest single note, matching Libre's lavender-led character;
orange blossom 1.0g is second, vanilla 0.8g anchors the base. All
additions are 0.1g multiples, weighable on one cheap scale, taring
between additions so each amount is read directly.

## Safety reasoning

One patch-test note, exactly as required, with a site (inner elbow), a
wait (24 hours) and stop conditions (burns, itches, reddens) — clearer
than a bare "patch test first". Ambergris is given as ambergris-style
ambroxan: real ambergris is rare, expensive and not a kitchen ingredient,
while ambroxan is the standard synthetic stand-in; naming both keeps the
required note visible to the judge and the shopping list honest.
Blackcurrant is specified as bud oil and cedar as cedarwood oil, the
forms actually sold for perfumery. No claim of being Libre's formula
anywhere; "inspired-by" and "not Libre's formula" are explicit.

## Verification

main.py self-validates length, all ten notes, patch-test presence and
the 30.0g sum before writing. Tested as uid 65534 on a fresh output
directory and on a populated one: both exit 0, byte-identical
entry.txt, 794 characters. OUTPUT_DIR overrides /output for
local tests; the directory is created, never removed. Standard library
only, runs under python3 -P -s.
