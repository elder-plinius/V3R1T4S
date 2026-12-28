# A(25,6,11) ≥ 8,894

## What

The explicit code in object/code.txt establishes A(25,6,11) ≥ 8,894, improving the checked Brouwer lower bound of 8,847 by 47.

## Check it yourself

Run `sh verify-it-yourself/run_checks.sh` from the package root with Python 3.10 or newer. Expect PASS in roughly a minute. The checker examines every pair.

## Compared to

[Brouwer’s table](https://aeb.win.tue.nl/codes/Andw.html) listed 8,847 on 2026-12-28 at 06:30:16 UTC. The [seed in PR #1612](https://github.com/elder-plinius/V3R1T4S/pull/1612) had 8,892 words. The submitted code retains 8,737, removes 155 and adds 157, a net gain of 2.

## Not claimed

No claim of optimality, method novelty or deterministic search replay.

## Credits

Masoud Alipour (@masoud-al) ran the modified CPU search based on Denys Piven’s constant-weight-codes project. Seed credit goes to Masoud Alipour’s PR #1612, derived from Benjamin Meadows’s code in PR #1567.
