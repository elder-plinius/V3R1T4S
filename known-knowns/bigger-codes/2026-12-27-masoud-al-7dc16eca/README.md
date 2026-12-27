# A(26,6,12) ≥ 15,777

## What

The explicit code in object/code.txt establishes A(26,6,12) ≥ 15,777, improving the checked Brouwer lower bound of 15,754 by 23.

## Check it yourself

Run `sh verify-it-yourself/run_checks.sh` from the package root with Python 3.10 or newer. Expect PASS in roughly a minute. The checker examines every pair.

## Compared to

[Brouwer’s table](https://aeb.win.tue.nl/codes/Andw.html) listed 15,754 on 2026-12-27 at 02:10:34 UTC. The [seed in PR #1604](https://github.com/elder-plinius/V3R1T4S/pull/1604) had 15,773 words. The submitted code retains 15,487, removes 286 and adds 290, a net gain of 4.

## Not claimed

No claim of optimality, method novelty or deterministic search replay.

## Credits

Masoud Alipour (@masoud-al) ran the modified CPU search based on Denys Piven’s constant-weight-codes project. Seed credit goes to Masoud Alipour’s earlier search starting from Warren Smith’s code.
