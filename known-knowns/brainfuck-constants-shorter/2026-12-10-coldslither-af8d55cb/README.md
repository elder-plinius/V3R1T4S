# Brainfuck constants: bars 1 to 11 are optimal at any step count

## What

For the 22 cells in objects/ties_step_unbounded.tsv with bars 1 to 11, exhaustive enumeration of every canonical, wrapping, 8-bit, no-I/O program of length at most 10 whose pointer never goes left of the origin shows that none halts with the listed value at the final pointer at any step count in fewer instructions than the bar, and a program of exactly the bar length does, subject to the 2^-128 cycle-detection collision bound.

## Check it yourself

```
sh verify-it-yourself/run_checks.sh
```

Expected last line: `PASS`. Rough time: under a minute on a laptop (the exact decision of ten programs
takes well under a second; the Python witness checks are instant).

## Compared to

Page: https://esolangs.org/wiki/Brainfuck_constants (revision 160357, fetched 2026-12-10T21:13:20Z,
HTTP 200, 136940 bytes, sha256 d78c05da7dbb20b80f70cceea943fdd429372ae6abfbb3fe810cc29471db0dd4).
Extracted cells: the 22 wrapping bars above, values 1 to 11.

Prior work: https://esolangs.org/wiki/Brainfuck_constants/Crunchfuck states "These are the shortest (in
length, cells and steps) results under 5000 steps". Its program `src/crunchfuck-5.c` has
`static int max_steps = 5000` and a plain cutoff, with no cycle detection, so it does not decide
non-halting programs. The Crunchfuck page itself shows that raising the cap to 1,000,000 yields 29
strings shorter in length or cells. This certificate removes that step bound for the 22 cells: every
program of length <= 10 is decided, including ten cap hitters proven non-halting.

## Not claimed

- Not a shorter program. The full criterion (produce a strictly shorter program) is not met.
- Not a statement about the non-wrapping columns, about wider cells, or about bars above 11.
- Not a statement over programs using I/O.
- Canonical form is WLOG for minimum length but the claim is stated over the canonical class, not
  silently over all programs.

## Credits

- The esolangs wiki contributors for the constants table.
- Roman Muentener for Crunchfuck and rdebath for `crunchingbrains`, the prior bounded enumeration this
  result is compared against.
