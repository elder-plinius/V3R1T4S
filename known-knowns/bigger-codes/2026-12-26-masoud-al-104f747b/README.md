# A(26,6,12) ≥ 15,773

## What

The explicit code in object/code.txt establishes A(26,6,12) ≥ 15,773, improving the checked Brouwer lower bound of 15,754 by 19.

## Check it yourself

Run `sh verify-it-yourself/run_checks.sh` from this directory with Python 3.10 or later.
It checks all 124,385,878 pairs and prints `PASS`. Allow about a minute on a laptop.

## Compared to

[Brouwer’s table](https://aeb.win.tue.nl/codes/Andw.html) listed 15,754 ≤ A(26,6,12) ≤ 50,169
at 2026-12-26T04:41:44Z. See the [table receipt](the-record-we-beat/RECORD.md).
The new code retains 15,077 seed words, removes 677 and adds 696.

## Not claimed

The exact maximum remains open. The claim concerns only this explicit lower bound.

## Credits

[Masoud Alipour](https://github.com/masoud-al) found this code using a modified version of
[Denys Piven’s search](https://github.com/DenysPiven/constant-weight-codes).
The seed was Warren Smith’s [published 15,754-word certificate](https://aeb.win.tue.nl/codes/cwc/d6/a26.6.12.15754H), credited as Smi by Brouwer.
This improves on my earlier submissions [#1495](https://github.com/elder-plinius/V3R1T4S/pull/1495)
and [#1518](https://github.com/elder-plinius/V3R1T4S/pull/1518).
