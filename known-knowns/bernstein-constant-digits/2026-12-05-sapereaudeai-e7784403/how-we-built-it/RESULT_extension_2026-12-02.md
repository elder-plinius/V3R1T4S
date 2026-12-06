# Result of the pre-registered extension: REJECTED

Written **2026-12-02T17:28Z**, immediately after the derivation ran. This file exists because
`PREREG_extension_2026-12-01.md` section 4 requires the outcome to be reported whatever it
shows, and section 3's amendment requires the enumeration "to be published whatever they show".

## 1. The ladder reached the pre-registered extent

Phase 1 finished on its own at 17:34 local. Rows `401..486` at `dps = 450`: **86 rows, no gaps,
every one `verdict PASS` with `clears_1e-60` true**. The contingency clause in section 2 does
not fire, so the claim cap is `N = 405` exactly as pre-registered, and the condition (c)
witnesses run to 486 exactly as pre-registered.

Acceptance condition 1 holds over all 477 rows used (`n = 10..486`).

## 2. The derivation, and the condition that failed

`code/extrapolate_extension_2026-12-02.py`, written before any row above 400 existed, run
unedited. Full output in `logs/extrapolate_extension_2026-12-02.log`.

| condition | result |
|---|---|
| 1. every row PASS and clears 1e-60 | **holds** (477/477) |
| 2. the three pairs do not contradict each other | **holds** (agree on all 325 of the weakest) |
| 3. all three strict condition (c) witnesses reproduce the claim | **FAILS** |
| 4. first 50 decimals match the published b-file | **holds** |
| 5. `D > 276` | holds arithmetically (`D = 322`) |

Condition (a), cap `N = 405`:

| pair | blocks | nodes | pins | agreement |
|---|---|---|---|---|
| A | `10-260 \| 261-405` | 251+145 | 350/325 | 325 |
| B | `40-268 \| 269-405` | 229+137 | 347/328 | 328 |
| C | `80-280 \| 281-405` | 201+125 | 344/332 | 332 |

The pre-registered rule `D = min(agreement) - MARGIN` gives `D = 325 - 3 = 322`.

Condition (c), strict, every block's own `n_max` raised by at least 20%:

| witness | blocks | nodes | pins | agreement | reproduces 322? |
|---|---|---|---|---|---|
| A' | `10-312 \| 313-486` | 303+174 | 331/301 | 301 | no |
| B' | `40-322 \| 323-486` | 283+164 | 328/305 | 305 | no |
| C' | `80-336 \| 337-486` | 257+150 | 324/309 | 309 | no |

All three witnesses determine **fewer** decimals than the claim they are meant to confirm.

**Per the pre-registration the claim stays where it was and this is reported as a failure, not
as a reason to look for a different design, a different cap or a different margin.** No other
pair has been tried, and none will be.

## 3. The failure does not depend on the margin amendment

The 2026-12-02T13:55Z amendment replaced `MARGIN = 3` with `1 + M`. It changes nothing here.
The weakest witness determines 301 decimals, so acceptance 3 needs `D <= 301`, i.e.
`MARGIN >= 24`. The largest overclaim ever measured on this target is **4**, and the
pre-registered fallback is 5. Both give `D = 320` or `321`, which still fail. The amendment is
therefore not what sank this, and raising the margin to 24 to rescue it would be precisely the
post-hoc tuning the pre-registration exists to forbid.

## 4. The prediction recorded in advance was wrong

Section 3 of the pre-registration recorded "the current data suggests `D` near 340", explicitly
"so it can be wrong". It is wrong. No figure above 276 was established. The pairs do agree on
325 decimals, but that agreement is not a claim and is not offered as one.

## 5. Why it failed, measured rather than argued

Two post-hoc diagnostics, declared as post-hoc per the standing rule that any checker written
after results are seen is a new timestamped file:
`code/diagnose_saturation_2026-12-02.py` and `code/diagnose_highblock_2026-12-02.py`
(logs of the same names).

**(a) At cap 405 every determination is limited by arithmetic precision, not by the model.**
Each pair's agreement equals the smaller of its two blocks' pinned counts exactly - 325 =
min(350, 325), 328 = min(347, 328), 332 = min(344, 332). The two blocks of each pair agree on
every decimal they both pin; nothing disagrees anywhere. The limit is enclosure width alone.

That is a different regime from the standing claim. At cap 333 pair A pins 345 on its high
block but agrees on only 281 - there the blocks genuinely part company, well inside what they
pin. So the 276/275 claim is *disagreement*-limited and this extension is *precision*-limited.

**(b) The strict 20% step always costs pinned decimals, at every cap measurable.**

| cap | pair's high block | pins | witness high block | pins | step |
|---|---|---|---|---|---|
| 333 | `215-333` | 345 | `258-400` | 326 | **-19** |
| 350 | `226-350` | 340 | `271-420` | 321 | **-19** |
| 370 | `239-370` | 335 | `287-444` | 313 | **-22** |
| 385 | `248-385` | 330 | `298-462` | 308 | **-22** |
| 405 | `261-405` | 325 | `313-486` | 301 | **-24** |

Raising a block's `n_max` by 20% always adds nodes, and extrapolation amplification rises about
0.36 decades per node while the input bracket width is fixed by `dps`. So a witness always pins
less than the pair it tests. At cap 333 that cost 19 decimals and did not matter, because the
claim (276) sat far below the witness ceiling (326). At cap 405 the rule put the claim at 322,
*above* the witness ceiling of 301, and the same 20% step that was harmless became fatal.

**This is a flaw in the pre-registered rule, not a discovery about the constant.** `D =
min(agreement) - MARGIN` is only compatible with a strict condition (c) while the agreement is
disagreement-limited and sits below the witness ceiling. Once the determination becomes
precision-limited, the rule can specify a `D` that condition (c) cannot confirm by construction.
That is now known, it was not known when the file was written, and the right place to fix it is
a new pre-registration written before the next batch of data - not here.

**(c) The 86 new rows were not the bottleneck, and more rows cannot become one.**
Row brackets are set by the working precision and essentially nothing else. Measured on a single
cold-solved row `n = 40`:

| dps | row bracket | solve time |
|---|---|---|
| 300 | `6.903e-325` | 1.0 s |
| 450 | `1.144e-459` | 1.4 s |
| 600 | `4.418e-614` | 2.8 s |

Width tracks `dps` about 1:1. For a low block, pinned decimals *fall* monotonically as rows are
added: `10-120` pins 401, `10-260` pins 350, `10-486` pins 267. At `dps = 450` no quantity of
further rows raises the ceiling; it is the precision that binds.

## 6. What this means for any future attempt

Stated as a cost, not as a plan, and nothing here is authorised by this file:

- The lever is `dps`, not more rows. Roughly one extra pinned decimal per extra working digit.
- Cost is about 2x per row from `dps 450` to `dps 600`, so the 486-row ladder becomes a
  multi-day job rather than an overnight one, and the 177 MB certificate set grows with it.
- Rows `401..486` are already solved and keep their value for whatever cap a future design uses.
- Any future attempt needs its rule fixed in advance against the failure in section 5(b): a
  claim must be specified so that condition (c) can confirm it in the precision-limited regime.

## 7. What is not changed by this

The standing claim and its package are untouched. No outward action is taken or authorised: no
submission, pull request, comment or message. The retarget of the standing claim from 276 to 275
is a separate matter, driven by the measured overclaim of 4, and is unaffected by this result.

## 8. Errata, added 2026-12-05

The body above is left exactly as it was written on 2026-12-02, because it is a dated report of
an outcome and rewriting it would misrepresent when it was written. Six corrections belong
with it: the first three were found by a later review, the fourth by re-reading this file against
`CLAIM.md` after that review, and the last two by a further review that found the fourth
correction had itself missed a stale figure two lines further on:

1. **Section 3 says "Both give `D = 320` or `321`".** Both give 320. The agreement is 325 and
   both branches of the amendment put `MARGIN` at 5, so `325 - 5 = 320` either way; 321 would
   need `MARGIN = 4`, which is neither branch. The conclusion it supports - that the amendment
   is not what sank the extension - is unaffected.

2. **Four files this report names are not in this folder.**
   `code/extrapolate_extension_2026-12-02.py`,
   `logs/extrapolate_extension_2026-12-02.log`, `code/diagnose_saturation_2026-12-02.py` and
   `code/diagnose_highblock_2026-12-02.py` exist only in the run directory. The paths above are
   relative to the run, not to this folder, and nothing here is reproducible from them.

3. **The 86 rows this report describes are not in this folder either.** They are in
   `logs/certs_ext_401-486_dps450.jsonl` in the run directory, which no document named until
   now. That file holds 92 lines for 86 rows: `401..406` appear twice as byte-identical restart
   duplicates, so it must be de-duplicated before use. Section 1's description of the rows -
   86 rows, no gaps, every one `verdict PASS` with `clears_1e-60` true - holds. What section 1
   does not say, and what `CLAIM.md` now states, is that those rows were certified with the
   exact integer re-check switched off, so each carries `exact_recheck: null` and one proof of
   its enclosure rather than the two that rows `1..400` carry.

4. **Section 3 says "The largest overclaim ever measured on this target is 4".** That sentence
   is false as written, and `CLAIM.md` now retracts the same sentence in its own text. 4 is the
   largest overclaim among **adjacent** pairs licensing 240 or more - the population the margin
   rule's own wording points at. Over wider populations it is larger: 5 for adjacent pairs with
   no licence window, 7 over the whole condition (a) class with gaps allowed, 9 once blocks are
   allowed down to 8 values. `CLAIM.md` tabulates all four with their witnesses. Section 3's
   conclusion is unaffected, and this is worth being plain about rather than letting the
   correction imply more than it does: the argument there is that acceptance condition 3 would
   need `MARGIN >= 24`, and every figure in that table - 4, 5, 7 or 9 - is far below 24, so the
   extension fails on all of them. Correcting 4 to 9 *narrows* the gap, from 19 to 14, without
   coming near to closing it. An earlier version of this item said it widened the gap, which is
   backwards.

5. **Section 7 says "The retarget of the standing claim from 276 to 275".** The standing claim
   was retargeted from 276 to **274**, not 275, and it was already 274 when the errata above were
   written - so this is a stale figure that the first three errata items should have caught and
   did not. The sentence's point stands: that retarget was driven by the measured overclaim and
   is independent of this extension's failure. Only the number is wrong.

6. **Section 5(b)'s table and section 6 are about rows this folder does not ship.** Rows
   `401..486` exist in the run directory only, as item 3 says, and the second `+20%` step that
   `REPRODUCE.md` now reports - the one that takes the three condition (c) witnesses to
   `10-309 | 310-480`, `40-317 | 318-480` and `80-332 | 333-480`, licensing 303, 305 and 311 -
   likewise needs row 480 from there. None of it is reproducible from this folder, and all of it
   is listed in the canonical table in the opening note of `DESIGN_PROVENANCE.md`.
