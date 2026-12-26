# A total domatic partition of the 12 × 12 queens graph into 19 classes

## What

The supplied board proves tdom(Q_12) ≥ 19, improving the lower endpoint of Lauri’s 2026 Table 1 by one.

On the [board](object/board.txt), integers 0 to 18 identify the classes. Every square shares a row, column or diagonal with a different square of each label, including its own. Intervening squares do not block an edge. There are eight classes of seven and eleven classes of eight.

## Check it yourself

Run `sh verify-it-yourself/run_checks.sh` from the package root with Python 3. The literal verifier checks all 2,736 pairs and a second program reconstructs the grid using six seeds. The check takes under a second on the review machine. The last line should read `PASS`.

## Compared to

[Juho Lauri, Corrigendum, 2026](https://www.dmlett.com/archive/v18/DML26_v18_pp34-35.pdf), Table 1, total domatic number, n = 12. The interval was 18–20 in the copy fetched at 2026-12-18T19:02:11Z. See the [source record](the-record-we-beat/record.md).

## Not claimed

No upper bound, exact value, claim of being first or claim of a novel search algorithm. This result concerns total domination only.

## Credits

Construction by dashgetlow with GPT-6.3 Astra. Juho Lauri’s [2025 paper](https://www.dmlett.com/archive/v16/DML25_v16_pp94-99.pdf), especially Figure 3.3(c), is an important comparison. Under separately chosen symmetries all eight seven-square classes occur there, and four more classes each differ by moving one square. The complete partition requires a different arrangement. See the [novelty review](panel/novelty.md) for the comparisons with that figure and V3R1T4S contributions by mohand-h-max and SrNicolas. The count of 72 minimum teams was already recorded in [OEIS A002566](https://oeis.org/A002566).
