context: subagent

# REPRODUCE skeptic verdict: brainfuck-constants-shorter, step-unbounded optimality

Scope: only the claim folder. Before reading any author code I wrote my own Brainfuck
checker from `claim/CLAIM.md`: 8-bit wrapping cells, zero-initialized, pointer at the
origin, left-bounded tape, `[`/`]` jump semantics, one instruction = one step, and the
halting value = the cell under the pointer when the instruction pointer runs off the end.
That checker agrees with `claim/inputs/bf_check.py` in semantics.

## 1. The 22 objects

`claim/objects/ties_step_unbounded.tsv` has a `n bar program check` header and 22 rows,
bars 1..11, all 22 `check` fields `PASS`, 22 distinct `n`, 11 values 245..255 all
present. Under my own checker all 22 HALT with value `n` at exactly the bar length
(`len(prog) == bar`); no CAP, no left-of-origin violation. Steps: 599, 598, 599, 767,
766, 767, 766, 767, 683, 598, 599 for the loop witnesses, then 11, 10, 9, 8, 7, 6, 5,
4, 3, 2, 1 for the `-` runs. All 22 are canonical (no adjacent inverse pair). Two runs of
my checker produced identical output. The reference checker invoked as
`python3 claim/inputs/bf_check.py --prog=PROG --n=N --mode=wrapping` also passes 22/22.

## 2. Completeness over length <= 10

Both C sources compiled cleanly with `cc -O2`. Fresh run
`CAPLOG=cap.txt ./enum_sound 10 wrap 2000000`:

    mode wrap LMAX 10 stepcap 2000000 programs 2067601 halt 815209 cap 10
    loop_state 205758 loop_front 52860 left_illegal 993764 left_unavail 0
    maxreal 3112 maxreal_halt 10 slides 0 aborted 0

Every field matches the expected header in `claim/REPRODUCE.md` and the header of
`claim/inputs/L10.txt` (only `seconds` differs, 2.29 vs 2.37), and the printed table body
is byte-identical to `claim/inputs/L10.txt`. The generated cap file has exactly 10 lines
and is byte-identical to `claim/inputs/cap_L10.txt`.

`./exact_t wrap 50000000 < cap.txt` returns `programs 10 halt 0 loop 10 unres 0 illegal
0 best_steps 0`: no HALT, no UNRES, no ILLEGAL. The 10 LOOP verdicts (2 at 6,811,647
steps, 8 at 3,414,015) are byte-identical to `claim/inputs/cap_L10_decided.txt`.

Independent checks of the space and of the deciders:
- My own memoized DP over the canonical grammar (maximal runs, no adjacent inverse pair,
  balanced brackets) gives per-length counts 1, 4, 13, 48, 194, 824, 3613, 16228,
  74298, 345468, 1626910, total 2,067,601: exactly the enumerated `programs` count.
- My own exact cycle decider (state repeat plus translated-frontier repeat, no hashing)
  decides all 10 cap hitters non-halting at 20,588..40,908 steps, far inside the
  50,000,000-step cap; consistent with the exact_t LOOP verdicts.
- Extending the enumeration to `,` (EOF=0 and EOF=255 semantics; `.` is a removable
  tape no-op) gives 16,487,794 canonical programs of length <= 10 with no counterexample
  for any of the 22 values below its bar; its 10/15 cap hitters are likewise all decided
  non-halting by my exact decider. So the six-instruction class hides no shorter program.

Determinism: two fresh `enum_sound` runs gave identical headers (excluding `seconds`),
identical table bodies and identical cap files; two `exact_t` runs gave identical
verdicts and identical stderr headers.

## 3. Minimum length vs bar, and bucket accounting

`claim/inputs/L10.txt` has 25 `n` entries. The 8 claimed `n` with bar 11 (84, 86, 126,
128, 130, 170, 172, 245) are absent from it; the other 14 appear with minimum length
exactly equal to their bar. `claim/inputs/L11.txt` lists all 22 at exactly their bar.
Recomputing bars from `claim/inputs/constants.json` as the minimum `len` over `wrapping`
rows (and also over all rows) reproduces all 22 bars exactly. No value has a minimum
length below its bar.

The buckets account for every generated program:
`815209 + 10 + 205758 + 52860 + 993764 + 0 = 2067601`, with `left_unavail 0` and
`aborted 0`. The `claim/inputs/L11.txt` header also balances:
`3745313 + 112 + 1010014 + 277478 + 4778320 + 0 = 9811237`. This is an exhaustive
enumeration with the 10 cap hitters separately decided, not a sample presented as complete.

## Caveats (not refutations)

The `loop_state` classifications use a 128-bit Zobrist state hash and `loop_front` a
27-cell window repeat; exact_t's memcmp/Brent cycle detection was applied only to the 10
cap hitters, as specified. Residual false-positive risk is a hash collision of order
2^-128. Programs moving left of the origin are excluded per the page convention, and the
canonical restriction is WLOG for minimum length (merging equal adjacent runs and
deleting adjacent inverse pairs yields a no-longer program with identical behaviour).

No mismatch, missing object, non-determinism, or sample-as-complete found.

pass: true
