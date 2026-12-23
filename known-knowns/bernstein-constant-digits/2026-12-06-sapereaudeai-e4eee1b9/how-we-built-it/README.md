# How this was built, in the order it happened

Every program here is shipped **byte-identical to the version that ran**. Where a program prints
something wrong, the wrong line is documented rather than corrected, because correcting it would
make the shipped file different from the one whose output is being relied on. Under this run's
standing rule, any change to a checker or extrapolator after its results were seen becomes a new
timestamped file and the earlier file ships unchanged.

## 1. The ladder of certificates

| file | what it is |
|---|---|
| `remez4.py` | the Remez exchange solver, in `arb` interval arithmetic |
| `certify_extrema_v2.py` | turns a solved polynomial into a two-sided certified bracket |
| `certify_ladder_v2.py` | the driver: runs the two above over a range of `n` and writes JSONL |

These are the same three files that built the previous submission's `dps = 450` ladder. They are
unchanged here; what changed is how they were invoked.

One run, `n = 1..486` at `dps = 600`, on 15 worker processes:

- started 2026-12-05T19:21:38Z, ended 2026-12-06T15:30:17Z, exit 0
- **20 h 08 min 39 s**, 486 of 486 rows `verdict: PASS`, `clears_1e-60` true on every row
- zero bytes on stderr

The run's own log fits `t = 1.14e-03 * n^2.072` with an 11% residual. That matters because an
earlier estimate for this run was made by scaling the `dps = 450` ladder's `n^1.768` law, which
gave 26% residuals and an ETA about three hours early. The quadratic law is the measured one.

## 2. The pre-registration, and why its timing is the point

`PREREG_precision_2026-12-05.md` fixes the rule that decides the claim: which node designs,
which witnesses, how the margin is set, and five conditions under which the result is to be
reported as a failure. `RESULT_precision_2026-12-06.md` reports the outcome against those five
conditions, including the one the result failed.

`extrapolate_precision_2026-12-06.py` is the program that rule describes. **It was written while
the ladder was at row 466 of 486, before any `dps = 600` determination of beta existed.** It
refuses to run at all unless the pre-registered rescaling reproduces its own table:

```python
PREREG_TABLE = {
    "A": (10, 260, 405, 312, 486),
    "B": (40, 268, 405, 322, 486),
    "C": (80, 280, 405, 336, 486),
}
```

so a later edit to the designs would stop the program rather than quietly change the answer. It
was validated before use by a known-answer test against the published `dps = 450` figures, which
it reproduces exactly: 325/328/332 and 301/305/309.

**The prediction in that pre-registration failed, and the result says so.** It predicted `D`
somewhere in 333-445. The answer, 334, is at the very bottom of that band - which is to say the
pre-registration's hedging clause about model truncation, not its central estimate, is the one
that turned out to describe reality.

## 3. The attempt that was rejected first

`PREREG_extension_2026-12-01.md` and `RESULT_extension_2026-12-02.md` are a previous attempt on
this same target, and its verdict was **REJECTED**. It ships because the history is part of the
evidence: it is the reason this run raised precision instead of lengthening the ladder.

What it found: at `dps = 450`, every determination's agreement equalled `min(pins)` **exactly**.
Precision was binding, not the model. A condition (c) witness steps to higher `n`, which adds
nodes and about 0.36 decades of amplification per node against a bracket width fixed by `dps`,
so a witness always pinned **less** than the pair it was testing. No longer ladder could fix
that, and the extension was rejected on its own pre-registered terms.

`extrapolate_extension_2026-12-02.py` is that attempt's program and is shipped here. The claim
program is its **sibling, not its revision**: all six of its functions - `val`, `digits_of`,
`enclose`, `block`, `common`, `pair` - are identical, as an AST comparison shows and as
`RUN_IT_YOURSELF.md` gives a command to check. Only module-level constants and the driver differ.
The arithmetic that produced the rejected result and the arithmetic that produced this one are
the same arithmetic.

At `dps = 600` the regime changed, and that is this submission's substantive finding. Agreement
now sits far **below** both pinned counts: model truncation binds, and the witnesses agree
**more** (411, 423, 408) than the claim pairs (342, 351, 339). The truncation ceiling was
measured for the first time - the claim pairs' blocks genuinely disagree at decimals **343**,
**352** and **340** - where before it was known only as "greater than 332". No amount of
precision moves that ceiling; only more terms in the model would.

## 4. The margin

| file | what it does |
|---|---|
| `measure_overclaims_2026-12-06.py` | first enumeration, 99 pairs on a sparse grid |
| `measure_overclaims_2026-12-06b.py` | same thing on a dense grid, 2,067 pairs |

The margin is `1 + M`, where `M` is the worst **overclaim** found: the number of decimals a
design licenses beyond the ones it gets right. Neither enumeration established a non-zero `M`:
across 2,066 of 2,067 pairs examined there were **zero contradictions**, and ten pairs licensed
424-427 decimals past the reference's 423, so their tails could not be measured at all. With `M`
not established, the margin fell back to its pre-registered default, `MARGIN_FALLBACK = 5`.

**The `b` variant exists because of an error, and its docstring records it.** The sparse grid had
been sized against an estimate of 25-100 seconds per block. The real cost is about **0.45 s** per
block - 120 distinct blocks in 54 seconds - so the estimate was wrong by roughly fiftyfold, and
"a genuine enumeration is not affordable" was simply false. The denser search was then run.

The reason a post-hoc strengthening of this particular search cannot flatter the result is a
matter of direction: a denser search can only find a **larger** overclaim, never a smaller one,
and a larger `M` means a larger margin and a **shorter** claim. Strengthening it can only cost
decimals.

## 5. The case against the claim, measured

| file | what it does |
|---|---|
| `find_rivals_334_2026-12-06.py` | enumerates 12,070 designs and finds those that contradict 334 |
| `test_rivals_c_334_2026-12-06.py` | puts each contradicting design through condition (c) |

Of 12,070 designs - all examined, none sampled - **6 contradict** the claim, 848 corroborate it
(licensing 334 or more and agreeing throughout), and 11,216 license fewer than 334 decimals and
so say nothing about it. Every one of the six is a *gapped* design. The worst overclaim among
them is 2.

All six **revert** under condition (c): step each block's largest `n` up by 20%, rounding up, and
every one of them agrees with every claimed decimal it licenses. None survives and none is
untestable. The previous submission had five of eleven rivals untestable for want of certified
rows; the longer ladder closes that gap by arithmetic, not by argument.

`test_rivals_c_334_2026-12-06.py` tests **persistence**, the stronger reading: a rival survives if
its stepped version contradicts the claim *anywhere* inside what it licenses, not merely at the
same decimal. Its docstring explains why the weaker reading - stability, reproducing the original
contradicting digit - was kept separate: conflating the two flattered an earlier draft of this
project's own work.

## 6. Cross-checks and packaging

| file | what it does |
|---|---|
| `crosscheck_334_2026-12-06.py` | three independent consistency checks, all PASS |
| `build_bounds_extract_2026-12-06.py` | writes the tier-2 bounds extract shipped in `object/` |
| `extract_full_certs_2026-12-06.py` | copies whole certificate rows out of the full set, byte for byte |
| `make_sha256sums_2026-12-06.py` | writes `SHA256SUMS` in the format both checkers parse |

The three cross-checks: the previously filed 274 decimals are an **exact prefix** of these 334;
the `dps = 450` determination agrees on all 296 decimals it licenses; and the first 50 decimals
of all three match the published comparator.

The last two tools exist for reasons worth stating, because both guard against a failure that
looks like success. `extract_full_certs` copies raw lines rather than re-serialising JSON, and
re-extracts any row already present to prove the copy is faithful - three such controls passed
byte for byte. `make_sha256sums` exists because Git Bash's `sha256sum` defaults to binary mode
and emits the digest, a space, then an asterisk immediately before the file name; both this
package's checker and `kit/check_run.py` would take the asterisk as part of the filename, report
every file missing, and fail the package for a reason having nothing to do with its contents.

## 7. What was not done

- **Phase 2 of the pre-registration was never run.** Phase 2 in
  `PREREG_precision_2026-12-05.md` section 7 is the optional **exact-integer re-check** of
  certified rows, not a ladder extension. It was not run, which is why `exact_recheck` is `null`
  on all 486 rows (see the next item but one).

  **An earlier version of this bullet said two things that were wrong**, and both are retracted
  here rather than silently edited, because a reviewer found them and the second was a substantive
  error, not a slip:

  1. It described Phase 2 as extending the ladder further at `dps = 600`. It is not that; it is
     the exact-integer re-check. The bullet misdescribed our own pre-registration.
  2. It said the ceiling is set by model truncation, "which more rows cannot move". **That is
     false, and this package's own table refutes it**: the three witnesses, which differ from the
     claim pairs by reaching to `n = 486` instead of 405, agree on **408 to 423** decimals against
     the pairs' **339 to 351**. More rows moved it by about 70 decimals. A panel reviewer measured
     the same effect across a grid of its own, finding the best achievable agreement rising from
     262 at cap 300 to 426 at cap 486.

     What is true is the narrower statement: more rows cannot move the ceiling **of a fixed node
     design**, and extra *precision* cannot move it at all once truncation binds. Extending the
     ladder does raise the ceiling, by letting a design place its nodes further out. So Phase 2
     being unrun is a real gap in this package's exact-recheck coverage, and a longer ladder is a
     live route to more decimals rather than a dead end - which is the opposite of what the
     earlier text told a reader.
- **`M` is not bounded above.** Two enumerations found no contradiction, which is evidence that
  the overclaim is small, not proof that it is zero. The margin of 5 is a fallback, not a
  derived bound.
- **No row was re-checked by the independent exact path.** `exact_recheck` is `null` on all 486
  rows; that path was built for the `dps = 450` ladder and was not re-run.
- **The ceiling is a measurement, not a theorem.** That the blocks disagree at decimal 340 is an
  observation about these node designs; no proof is offered that a different design could not do
  better.
