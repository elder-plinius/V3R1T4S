# Result: raising the working precision to dps 600

Written **2026-12-06**, reporting the outcome of `PREREG_precision_2026-12-05.md` against that
file's own five acceptance conditions.

> **Verdict: ACCEPTED. `D = 334`**, sixty decimals above the standing claim of 274.

Everything below is measured. Where a number differs from what the pre-registration predicted, the
measured number is given and the prediction is reported as having been wrong.

## 1. Phase 1, as run

| | |
|---|---|
| command | `certify_ladder_v2.py 1-486 600 0 <rowcache> --solver=remez4 --recheck=off` |
| started | 2026-12-05T19:21:38Z |
| ended | 2026-12-06T15:30:17Z, exit code 0 |
| wall | **20 h 08 min 39 s**, one process, strictly sequential |
| rows | **486 of 486**, `n = 1..486` |
| verdicts | 486 `PASS`, 0 `FAIL`, `clears_1e-60` true on all 486 |
| stderr | 0 bytes; 0 matches for `FAIL`, `ERROR` or `Traceback` in the log |
| certificates | `logs/certs_1-486_dps600.jsonl`, 340,532,602 B, sha256 `190215936209664c4936f7052a750d03b96ccce23d447770d8b79b57c32f71e4` |
| row cache | `logs/rowcache_dps600.jsonl`, 143,138,556 B, sha256 `3ae72e4460904e06fdcac3cfcc105dbbe9d2ba707c6cbe8f5eed45c16e062446` |

The certifier's own closing line: *"first requested n that fails: none; every requested row up to
n = 486 passes"*.

The pre-registration priced this at about 22 h of solve plus 2.2 h of certify. It came in at
20 h 09 min for both, with the cost law measured from this run's own log at
`t = 1.14e-03 * n^2.072` for the solve - a steeper exponent than the `n^1.768` fitted from the
dps 450 logs, which is why a mid-run estimate of 12:50Z given to the operator was too optimistic
and was corrected to 15:45Z while the run was still going. It finished at 15:30Z.

No `dps = 450` row is used anywhere in this result. The two generations live in separate files.

## 2. The six determinations, and the regime change that is the actual finding

The design is unchanged from `PREREG_extension_2026-12-01.md`, rescaled by the same rule. The
program checked that the rescaling reproduces the pre-registered table exactly before computing
anything, and it does.

| determination | dps 450 pins | dps 450 agreed | dps 600 pins | dps 600 agreed |
|---|---|---|---|---|
| A `10-260 \| 261-405` | 350 / 325 | **325** | 500 / 475 | **342** |
| B `40-268 \| 269-405` | 347 / 328 | **328** | 496 / 477 | **351** |
| C `80-280 \| 281-405` | 344 / 332 | **332** | 494 / 482 | **339** |
| A' `10-312 \| 313-486` | 331 / 301 | **301** | 482 / 451 | **411** |
| B' `40-322 \| 323-486` | 328 / 305 | **305** | 477 / 455 | **423** |
| C' `80-336 \| 337-486` | 324 / 309 | **309** | 474 / 460 | **408** |

**At dps 450 every agreement equalled the smaller of the two pinned counts exactly.** Precision
was the binding constraint - the determination was *precision-limited* - and nothing disagreed
anywhere inside what the blocks pinned. That is why the 12-01 attempt failed: a witness steps to
higher `n`, which adds nodes, which raises amplification by about 0.36 decades per node against a
bracket width fixed by `dps`, so each witness pinned **less** than the pair it was testing. The
rule put the claim at 322 and the witnesses could only confirm 301.

**At dps 600 every agreement sits far below both pinned counts.** Precision is no longer binding;
**model truncation is**. And the ordering has inverted: the witnesses now agree on **408-423**
against the claim pairs' **339-351**, because higher degrees carry a smaller `n^(-2k)` residual.
Condition (c) now passes with 74 decimals to spare instead of failing by 21, and the minimum over
all six is set by a **claim pair** (C at 339), not by a witness. That is precisely the behaviour
section 5 of the pre-registration argued the rule change would produce.

**A quantity never previously measured is now measured.** The pre-registration stated plainly
that the model-truncation limit "binds somewhere **above 332** and has never been measured",
and called it "the quantity that decides whether this attempt gains 60 decimals or 170". It is
now located: the two blocks of A, B and C genuinely **disagree** at decimals **343, 352 and 340**
respectively. No amount of further precision moves that ceiling. Only more terms in
`f(n) = beta + sum_k c_k n^(-2k)` would.

It gained 60.

### Mutual consistency of the six

Measured by `code/measure_overclaims_2026-12-06.py`, which prints the full matrix. **No pair of
the six disagrees anywhere inside the shorter of their two licences** - every cell of the matrix
is a no-disagreement cell. The furthest-reaching determination is B' at 423 decimals, and the
other five agree with it as far as each one's own licence.

## 3. The five pre-registered acceptance conditions

| # | condition | outcome |
|---|---|---|
| 1 | every row used carries `PASS` and `clears_1e-60` | **PASS** - 477 rows, `n = 10..486`, all PASS, checked before any digit was computed |
| 2 | A, B, C do not contradict each other inside the prefix all three determine | **PASS** - they agree on all 339 decimals of the weakest of the three |
| 3 | all three strict condition (c) witnesses reproduce every claimed decimal | **PASS** - A' licenses 411, B' 423, C' 408, each needing 334; steps verified at +20.0%, +20.1%, +20.0% |
| 4 | the first 50 decimals match the live A073001 b-file, re-fetched immediately before claiming | **PASS** - re-fetched 2026-12-06T15:30:55Z, HTTP 200, 291 bytes, byte-identical to the 2026-12-03 fetch, still 50 digits |
| 5 | `D > 274` | **PASS** - `D = 334`, beating it by 60 |

The claim rule, applied: `D = min(342, 351, 339, 411, 423, 408) - (1 + M) = 339 - 5 = 334`.

## 4. The margin, and what the enumeration does and does not establish

Section 5 of the pre-registration requires `M` to be **measured, not chosen**, and fixes
`MARGIN = 5` in advance for the case where it cannot be. Two enumerations were run, each a new
dated file as that section requires.

| run | grid | pairs | contradictions | overclaim found |
|---|---|---|---|---|
| `measure_overclaims_2026-12-06.py` | lows every 20ish, splits every 20, cap 486 | 99 examined | **0** | none |
| `measure_overclaims_2026-12-06b.py` | lows every 5 from 10-200, splits every 5 from 200-460, cap 486 | **2066** examined of 2067 (1 skipped: `lo >= split`) | **0** | none |

**Why there are two.** The first was sized against an estimate of tens of seconds per block. It
measured its own cost on the way - 120 distinct blocks in 54 s, about 0.45 s each - showing the
estimate wrong by roughly fiftyfold and a dense enumeration entirely affordable. The second is
the same program with the grid it should have had: 2129 distinct blocks in 948 s.

**The direction of that change is what makes it legitimate to make after seeing `D = 334`.** A
denser search can only find a **larger** overclaim, and a larger overclaim can only widen the
margin and shrink the claim. It cannot flatter the result. A change that could only have helped
the claim would not have been made.

**What the result is.** 740 of the examined pairs license at least 334 decimals - the claim
itself - and every one of them agrees with the reference through its entire licence, with at
least 89 decimals of headroom. Nothing in 2066 pairs contradicts any decimal at or before 334.

**What the result is not.** It is not a measurement of `M`. A bounded enumeration that finds no
overclaim gives **no upper bound** on `M`; it gives a lower bound of zero over the grid examined.
Two specific limits:

- 2066 pairs is not every pair. The grid is declared in the program and above.
- The reference cannot see past its own licence. B' stops at 423, so an overclaim is detectable
  only where it falls inside that. **Ten pairs license past the reference** - all at split 325,
  licensing 424 to 427 - and for those a tail of 1 to 4 decimals is **unmeasurable** and is
  reported as such rather than as an overclaim of zero.

So `M` is **not established by this run**, and the pre-registered fallback applies:
**`MARGIN = 5`**. That happens to coincide with `1 + M` for the `M = 4` measured at caps 405 and
486 by two earlier review rounds - not by us - but the margin used here rests on the fallback,
which was fixed before any of this data existed, and not on that coincidence.

## 5. Cross-checks against everything already on record

Run by `code/crosscheck_334_2026-12-06.py`. Each of these could have invalidated the result.

| check | outcome |
|---|---|
| the **274 decimals already filed** in pull request #1354 are an exact prefix of the new value | **PASS, 274 of 274** |
| the dps 450 determination under the same rule agrees as far as the shorter of the two | **PASS, 296 of 296** |
| first 50 decimals of the new value, the dps 450 value and the filed 274 all match the b-file | **PASS, PASS, PASS** |

The first matters most: the filed 274 came from a different design, a different cap and a lower
precision, so agreement was not guaranteed by construction.

## 6. The prediction, which was wrong

Section 8 of the pre-registration recorded a prediction so that it could be wrong:

> the ceiling should land near **451** and `D` near **445** - unless the model-truncation limit
> binds first, which it must do somewhere above 332. A plausible outcome is therefore anywhere in
> **333 to 445**.

**The outcome is 334, the bottom of that band.** The hedge was the operative clause and the
headline figure was not approached. The witness ceiling did rise roughly as predicted - the
witnesses now license 408 to 423 against a predicted 451 - but the claim is set by the claim
pairs, and those are capped by truncation at 339 to 351. As section 8 itself instructed: this
report says 334 and does not present 445 as having been expected to be approached.

## 7. What was not done

- **Phase 2, the exact integer re-check, was not run.** The pre-registration marked it optional
  and expected exactly this: measured cost at `dps = 450` for only 86 rows was 99 h of per-row
  time, so at 486 rows and higher precision it is not affordable here. Every row's bracket
  carries a `PASS` certificate from phase 1; none has a second, independent integer re-proof.
  `exact_recheck` is `null` on all 486 rows and that is stated rather than glossed.
- **`M` was not bounded from above**, per section 4.
- **No package has been built and no outward action has been taken.** Pull request #1354 and
  package `2026-12-05-sapereaudeai-e7784403` are untouched and remain the claim of record. A
  superseding claim would be a **new claim folder and a new submission-id**, because a pull
  request is never amended once open; it would need `figcheck.py`, a **fresh** three-lens panel on
  the shipped bytes with no role-play, `check_run.py --package` to PASS, and the `kit/SUBMIT.md`
  section 3.1 handshake. None of that is authorised by this file.
