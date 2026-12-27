# A(26,6,11) ≥ 13,928

## What

The explicit code in object/code.txt establishes A(26,6,11) ≥ 13,928, improving the checked Brouwer lower bound of 13,926 by 2.

## Check it yourself

Run `sh verify-it-yourself/run_checks.sh` from the package root with Python 3.10 or newer. Expect PASS in roughly a minute. The checker examines every pair.

## Compared to

[Brouwer’s table](https://aeb.win.tue.nl/codes/Andw.html) listed 13,926 on 2026-12-27 at 02:10:34 UTC. The [seed in PR #1547](https://github.com/elder-plinius/V3R1T4S/pull/1547) had 13,926 words. The submitted code retains 13,759, removes 167 and adds 169, a net gain of 2.

## Not claimed

No claim of optimality, method novelty or deterministic search replay.

## Credits

Masoud Alipour (@masoud-al) ran the modified CPU search based on Denys Piven’s constant-weight-codes project. Seed credit goes to Benjamin Meadows.
