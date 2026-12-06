context: subagent, fresh context, blocked from panel/
target: bernstein-constant-digits
folder: claim_r10
claim: 274 decimals
pass: false

## Disclosure on the widened do-not-read list

I read no file in any `panel/` directory, nothing under `outbox/`, no `gate.md`,
`REDACTIONS.md`, `RECEIPTS.md` or `SUMMARY.md`, and no file whose name begins with
`reproduce_`, `criterion_` or `novelty_` in lower case. I did read
`claim_r10/CRITERION_full.txt` and `claim_r10/CRITERION_partial_wins.json`, because my
brief named both and required me to quote from them rather than paraphrase; they are the
folder's own criterion files, upper case, and are not panel verdicts. I did not read the
run's `data/criterion_verbatim.txt`. I also did not read `BRIEF.md`, `LOG.md`,
`REPORT.md`, `FIXLIST_2026-12-02.md`, `RESUME_WORKFLOWS.md`, the run-root
`RESULT_extension_2026-12-02.md`, anything under `logs/`, any other claim folder, or
`private/`. No `.p` file was loaded anywhere.

## 1. What I ran

Interpreter: the workspace virtual environment's Python 3.11.15 with mpmath 1.3.0,
python-flint 0.9.0, sympy 1.14.0, always with `-I -u`. Where a document prints
`python3`, I ran the same text through that interpreter (bare `python3` on this machine
is a stub). Working directory is the claim folder throughout. Start 2026-12-04T22:22Z,
end 2026-12-04T23:02Z.

### 1.1 Digests and file set

    sha256sum -c MANIFEST.sha256
    sha256sum -c object/certificates.sha256

All 34 manifest entries print `OK`, including the 177 MB certificate file; both
certificate objects print `OK`. `find . -type f` lists 35 files and the only one absent
from the manifest is `MANIFEST.sha256` itself, so CLAIM.md's description of the manifest
("every file in the folder ... excluding only itself") is exact.
`object/certificates.sha256` has exactly two lines, as CLAIM.md says. Run from inside
`object/` it fails with `No such file or directory`, as documented.

One observation, not a defect: `MANIFEST.sha256` has a modification time of
2026-12-04T23:14 local, later than every file it covers (the documents are
2026-12-03T21:49-21:50), so the manifest was regenerated after the folder was written.
Every digest in it matches the current bytes.

### 1.2 The claim's own program

    python3 code/extrapolate_disjoint_2026-12-03c.py \
        object/certs_exact_1-400_dps450.jsonl record/b073001.txt

6.6 s. It prints the three condition (a) pairs at `AGREE 281`, `285`, `279`, the three
strict condition (c) witnesses at `326`, `328`, `334`, `first 50: match`, the parity
route at `276`, and a 274-decimal string that is byte-identical to
`object/beta_decimals_274.txt` (compared with `cmp`). It closes with the next decimals
`98567872`, matching CLAIM.md and REPRODUCE.md. The `-12-03`, `-12-03b` and `-12-03c`
programs print byte-identical output, and a rerun of `-12-03c` is byte-identical, so the
determinism promise holds. `design_survey_2026-12-01d.py` and
`extrapolate_parity_2026-12-01.py` are also byte-identical on a rerun.
`certify_ladder_v2.py 30,60 120 0 - --solver=remez4` differs between two runs only in the
`solve s` / `cert s` / re-check timing columns, with every computed value identical,
exactly as REPRODUCE.md section 6 says.

### 1.3 Every documented one-liner, run verbatim

- REPRODUCE.md section 1 digest loop: prints `OK` for both objects.
- REPRODUCE.md section 2 width loop: prints
  `widest relative width: n = 149 4.173764579E-441`, the documented expectation, in 1.6 s.
- REPRODUCE.md section 3 AST lineage check: **all nine lines print `True`.**
- `python3 code/design_survey_2026-12-01d.py` with no arguments: `IndexError`, as
  documented.
- `python3 code/remez4.py --audit`:
  `ModuleNotFoundError: No module named 'remez4_flint'`, as REPRODUCE.md discloses, so
  that file's bit-for-bit equality claim is not checkable from what ships.
- `grep AUTO_INT_MAX_N code/certify_ladder_v2.py` gives `AUTO_INT_MAX_N = 50` and
  `("int" if n <= AUTO_INT_MAX_N else "fmpz")`, as documented.

### 1.4 My own extrapolator, written from the mathematics and not from their code

From REPRODUCE.md section 3's model `f(n) = 2n E_2n = beta + sum_k c_k n^(-2k)`, with
`x = 1/n^2` the extrapolation is Lagrange interpolation at `x = 0`. I derived the weight
in closed form rather than coding their expression:

    w_i = prod_{j!=i} (0 - x_j)/(x_i - x_j) = prod_{j!=i} n_i^2/(n_i^2 - n_j^2)
        = n_i^(2(m-1)) / prod_{j!=i} (n_i^2 - n_j^2)

an exact rational with integer numerator and denominator. Each `f(n_i)` enters as the
exact rational interval `[2 n_i L_i, 2 n_i U_i]` built from `L_man_exp` and `U_man_exp`
(`mantissa * 2^exp`), each `f_i` appearing once, so the output interval is
`lo = sum_i (w_i>0 ? w_i a_i : w_i b_i)`, `hi` symmetrically. Arithmetic is
`fractions.Fraction` only; no float anywhere. "Pinned" is the common decimal prefix of
`lo` and `hi`; a pair's licence is the common prefix of its two blocks' pinned strings.

### 1.5 My own certificate checker, written from the definition

For each row: `p(t) = sum_k c_k T_k(2t-1)`, `g(s) = p(s^2) - s`. Lower bound: `n+2`
points strictly increasing in `[0,1]`, `g` strictly alternating, `min_i |g(s_i)| >= L`.
Upper bound: using `T_k(T_2(s)) = T_{2k}(s)` so that `p(s^2) = sum_k c_k T_{2k}(s)` and
`g'(s) = sum_k 2k c_k U_{2k-1}(s) - 1`; each supplied `root_intervals` entry is checked
to lie in `(0,1]`, to be ordered and disjoint from its neighbours, and to contain a root
of `g'` by a strict sign change at its endpoints; the `n` intervals then exhaust the
Descartes bound of `n` positive roots, and `sup |g|` is bounded by the maximum of
`|g(0)|`, `|g(1)|` and `|g(x)| + M2 (b_j-a_j)^2/2` with
`M2 = sum_k |c_k| (2k)^2((2k)^2-1)/3`, which must be `<= U`. I checked the `T_m''`
bound behind that `M2` and it is correct. Arithmetic is python-flint `arb` balls with
precision escalating until every comparison is decided; the one degenerate interval
(`a = b`, row `n = 1`) is settled in exact rationals, since a ball cannot prove
`g'(a) = 0`.

### 1.6 My own enumeration of the design space

For every contiguous block `[a,b]` with `b <= 400` and at least 8 nodes I computed a
rigorous decimal prefix of its enclosure, in integer fixed point scaled by `10^500` with
every rounding taken outward, weights maintained incrementally per left endpoint so the
whole family costs O(1) big-integer work per (block, node). That is **77,421 blocks**,
the folder's own figure. On 21 blocks spread over the range (including `1-8`, `1-400`,
`10-214`, `80-276`, `277-400`, `393-400`) the fast path agrees digit for digit with the
exact-rational path, with zero mismatches.

Then: all adjacent pairs of such blocks; and, for the question that matters, **all pairs
of disjoint blocks, gapped included**. The second is exhaustive without enumerating about
3e9 pairs: if a pair licenses `L` and its licensed digits differ from a string at
position `d <= L`, then both blocks pin at least `L` digits and share the same first `L`,
so grouping blocks by their first `T` decimals and keeping groups whose key already
disagrees finds every such pair. The same trick makes the overclaim maximum exhaustive
(group by `prefix[:r+1]`, where `r` is agreement with the reference).

### 1.7 The live comparator

One honest request per source, generic user agent naming the project, no retries, no
varied headers.

| URL | UTC | HTTP | bytes | sha256 |
|---|---|---|---|---|
| `https://oeis.org/A073001` | 2026-12-04T22:47:07Z | 200 | 3443 of ~17409, transfer timed out at 30 s | `0db9c0e2a39d67c4952c18531a1a7965041015849899b2b3de2db88403ed7953` (partial body) |
| `https://oeis.org/A073001/b073001.txt` | 2026-12-04T22:47:37Z | 200 | 291 | `3743af34dd4e5dec92cdc1b06635eb004a49d4635d3200d5c12444ee075d7db7` |

The b-file is **byte-identical** to `claim_r10/record/b073001.txt` and to
`claim_r10/data/b073001.txt`: 50 terms, indices 0..49, first line
`# A073001 (b-file synthesized from sequence entry)`. So the comparator is still 50 and
`274 > 50` holds, and CLAIM.md's statement that the shipped copy matches what OEIS serves
is true. The record page body I received is the first 3443 bytes and carries no DATA
field; I did not retry it, and I did not fetch the revision history, so nothing
containing the reverted a(50)-a(106) digits was fetched and none was used as a target,
seed or check anywhere in this verdict.

## 2. What reproduced, and at what precision

**The 274 decimals reproduce by my own independent means.** My exact-rational
extrapolator, run on the shipped brackets, gives

- `10-214 | 215-333`: pins 367/345, agree **281**
- `40-220 | 221-333`: pins 365/348, agree **285**
- `80-230 | 231-333`: pins 363/352, agree **279**

the three mutually agreeing on all 279 decimals of the weakest, and the claimed
274-decimal string is a strict prefix of each. The strict condition (c) witnesses give
326, 328 and 334 and reproduce all 274. The reference pairs give `97-248 | 249-400` = 298
and `80-276 | 277-400` = 334; the two agree on all 298 decimals of the shorter. The
parity split of `[96,333]` gives 276. The first 50 decimals equal the live b-file's 50
terms. Every one of those figures matches the folder's own output exactly.

**All 400 certificates are valid.** My checker passes **400 of 400** rows with no
problems: 373 rows decided at 3000 bits of ball precision, rows 374-400 at 6000 bits
(they are undecided at 3000, which is consistent with REPRODUCE.md's warning that
roughly 700 or more digits are needed). This is a full pass, not a sample. Independently
of that, a cold re-solve, `python3 code/certify_ladder_v2.py 1-4 120 0 - --solver=remez4`,
rebuilds rows 1-4 from scratch at dps 120 and its wider brackets contain the shipped ones
for all four rows, with `verdict PASS` and `rel width 0.000e+00` on row 1 and the
zero-width `E_1` bracket printed as documented.

**The enumeration reproduces exactly, every figure.** My own implementation gives:
77,421 blocks; 1,126,409 adjacent pairs licensing >= 240; 2,454 overclaiming and 27
whose licence exceeds the 334-decimal reference (2,481 if those are counted as
overclaiming); 935 contradicting the superseded 276-string and **907** contradicting the
274 claimed; 466,132 adjacent pairs licensing >= 276 with **0** contradicting; 1,535
overclaiming among those (1,562 with the clipped ones); worst adjacent overclaim in that
sample **4**; highest licence among the 907 contradicting pairs **274**; exactly **11**
adjacent pairs licensing 274 that contradict, and they are the eleven the documents name,
ten wrong at decimal 274 and `36-209 | 210-312` wrong at 273, their 274th digits being
3, 4 and 5 against the claim's 6; of the 907, **283** cannot be stepped and the **624**
that can all revert, with **no survivors**. The documents call these figures reviewers'
and not reproducible from shipped code; they are reproducible, and they are right.

Also reproduced: the whole section 3 survey table including its corrected last column
(`comb runs of 7` and `shells 96-155+274-333 | 156-273` reach 274 exactly; mod-4
overclaims by 1 and is wrong at 277; parity `217-400` contradicts at 265; parity
`261-400` contradicts at 221); the single-block table of section 4 item 1 (371/247,
345/305, 367/281, 363/283, 352/279); the parity overclaims of 1 for `[50,333]`,
`[70,333]`, `[82,333]`, `[114,333]`, `[122,333]`, `[130,333]` and 2 for `[261,400]`; the
exhaustive statement that the best adjacent pair with `96 <= a, b <= 333` is
`96-232 | 233-333` at 275 (I checked all 1,873,200 such pairs); every named design's
licence, accuracy and clash decimal in DESIGN_PROVENANCE section 2 and in
`measure_overclaims_2026-12-03c.py`'s table; the four-readings table for row `n = 1`
(`+0.1250, -0.1250, +0.1250` and the other three readings, with rows two and four failing
alternation and row three failing only the magnitude test); 274 - 107 = 167; the +20%
arithmetic (214 to 257 is +20.09%, 220 to 264 and 230 to 276 are +20.00%, 333 to 400 is
+20.12%, 333*1.2 = 399.6, 334*1.2 = 400.8); and the claimed value lying inside the cited
Zenodo enclosure `0.280169499016595460711186 <= beta <= 0.28016949904799999998`, whose
two bounds first differ at the 11th decimal, so ten decimals are determined by it.
`extrapolate_v2_certified.py` on this folder's certificates reports
`best agreement at m = 151`, blocks `97..248` and `249..400`, 298 decimals, with the
documented wrong closing line `0.000e+00`, as described. My own 300 pair-randomised
interleavings of `[96,333]` overclaim in **228** of 300 cases, between the two reviewer
figures (239 and 227) the documents quote.

I found no arithmetic error in any table, no digest mismatch, no non-determinism, and no
sign of table evasion (`code/` and `data/` contain no browser user agent, cookie replay
or retry-after-403 logic; the record's own fetch log reports two 403s that were not
retried).

## 3. Defects

### Defect 1. "The largest overclaim measured anywhere is 4" is false, and the margin rests on it

`claim_r10/CLAIM.md`, under "Where the five-decimal margin comes from":

> **The largest overclaim measured anywhere is 4.** Gapped `118-245 | 293-385` and
> `87-228 | 305-396` each license 279 - the same as our weakest pair - and are each wrong
> at decimal 276.

and the margin follows from it: "So the margin is `1 + M` where `M = 4` is that measured
worst case", giving `279 - 5 = 274`. `DESIGN_PROVENANCE.md` section 4 item 7 states the
same thing about the wider class: "'The worst overclaim found among disjoint pairs is 2.'
False. It is **4**."

Measured with the documents' own statistic (`LICENSES - CORRECT`), their own 334-decimal
reference `80-276 | 277-400`, and the design class `PREREG.md` actually pre-registered
("two ranges with no shared `n` ... each of at least 20 values"), the largest overclaim is
**7**, not 4. Exhaustively over all pairs of disjoint contiguous blocks with at least 20
nodes each (72,771 blocks, about 2.6e9 pairs, searched by the grouping argument of 1.6):

| design | kind | licence | correct | overclaim |
|---|---|---|---|---|
| `75-164 \| 173-239` | gapped | 194 | 187 | **7** |
| `3-203 \| 218-316` | gapped | 272 | 266 | **6** |
| `12-236 \| 288-397` | gapped | 314 | 309 | **5** |
| `33-231 \| 289-394` | gapped | 307 | 302 | **5** |
| `2-225 \| 246-354` | gapped | 300 | 295 | **5** |
| `126-260 \| 271-373` | gapped | 295 | 290 | **5** |
| `79-235 \| 271-373` | gapped | 295 | 290 | **5** |

All of these were recomputed in exact rationals, not only in the fast path. The worst
overclaim is 5 in **every** licence band from 274 up to 298, so this is not an artefact
of weak, low-licensing designs: `12-236 | 288-397` licenses 314, which is more than any
pair the claim offers, and overclaims by 5. Applying the claim's own rule
`MARGIN = 1 + M` to the pre-registered class gives `279 - 6 = 273` at best, and
`279 - 8 = 271` if `M` is taken over the whole class as the sentence quoted above says it
is. The claimed 274 is above what the claim's own rule licenses.

How much to discount this: restricted to *adjacent* pairs licensing >= 240, which is the
sample the enumeration actually covered, `M = 4` is exactly right and I reproduce it; and
`PREREG_extension_2026-12-01.md`'s amendment does define `M` by enumerating "adjacent
pairs of disjoint ranges". So the rule as pre-registered is applied faithfully. What is
wrong is the sentence, which says "anywhere" and illustrates itself with gapped pairs, and
the mismatch it conceals: the margin is calibrated on a sub-class narrower than the class
`PREREG.md` pre-registered and narrower than the criterion's own wording "two disjoint
ranges of `n`". The error runs **in the claim's favour**: a larger `M` forces a shorter
claim.

### Defect 2. Designs that license more than 274 contradict the claim at decimals 272, 273 and 274

`DESIGN_PROVENANCE.md` section 2 and CLAIM.md both rest the digits on:

> **No adjacent pair licensing 275 or more contradicts them** ... and the highest licence
> among all 907 contradicting pairs is **274**, reached by the eleven in the table above.

That is true of adjacent pairs, and I confirm it. Over the pre-registered disjoint class
it is false. Exhaustively, **82** disjoint pairs with at least 20 nodes per block license
**275 or 276** and contradict the claim inside its own 274 decimals: 4 license 276 and 78
license 275; 61 clash at decimal **274**, 18 at **273**, 3 at **272**. The extremes,
all confirmed in exact rationals:

| design | kind | licence | correct | clashes at |
|---|---|---|---|---|
| `52-213 \| 295-386` | gapped | 276 | 273 | **274** |
| `9-207 \| 311-400` | gapped | 276 | 272 | 273 |
| `3-207 \| 242-339` | gapped | 276 | 272 | 273 |
| `138-256 \| 287-378` | gapped | 275 | 271 | **272** |
| `41-209 \| 306-395` | gapped | 275 | 271 | **272** |
| `25-207 \| 213-314` | gapped | 275 | 271 | **272** |

Each is a pair of disjoint ranges of `n` with no shared row and well over 20 values per
block, so each satisfies condition (a) as the criterion words it and as `PREREG.md`
defines disjointness. The folder names exactly one of the 82 (`9-207 | 311-400`) and
discloses that the enumeration holds no gapped pairs; it nowhere reports that a design
licensing 276 clashes at the last decimal claimed, that three of the last three claimed
decimals are each contradicted by better-licensed designs, or the count. Against the
claim. This is the answer to the question my brief asked me to settle: such designs exist,
there are at least 82 of them, and the worst licenses two more decimals than the claim
makes.

### Defect 3. "the rows do not exist" is contradicted by a file shipped in the same folder

`CLAIM.md`:

> **Six of the fourteen contradicting determinations above cannot be tested under
> condition (c) at all** ... the ladder stops at `n = 400` ... For the other six the step
> would need rows past `n = 400`, which do not exist ... A pre-registered attempt to build
> the missing rows failed; `RESULT_extension_2026-12-02.md` is shipped here and reports
> it.

`claim_r10/RESULT_extension_2026-12-02.md`, shipped beside it, says the opposite about the
rows:

> Phase 1 finished on its own at 17:34 local. Rows `401..486` at `dps = 450`: **86 rows,
> no gaps, every one `verdict PASS` with `clears_1e-60` true**.

and in its section 6: "Rows `401..486` are already solved and keep their value for
whatever cap a future design uses." What failed was the pre-registered *claim* extension
(its acceptance condition 3), not the construction of the rows. So condition (c) is
untested on 283 of the 907 contradicting adjacent pairs, and on 73 to 82 of the 82
gapped designs of defect 2, because those rows were **not shipped**, not because they do
not exist. The strongest counterexample I found, `52-213 | 295-386`, needs rows at
`n = 256` and `n = 464`, both inside the existing 486-row ladder; the step on it was
available and was not run. The wording converts an omitted check into an impossible one,
which runs in the claim's favour. (`measure_overclaims_2026-12-03c.py`'s own per-pair
lines say "which do not exist **here**", which is accurate; the documents' prose drops
the "here".)

For what it is worth, under both readings of the step I could apply inside the shipped
set - ends raised with the left edges fixed, and the whole design scaled - none of the 82
survives: 9 revert and 73 cannot be stepped. So this is an untested check, not a known
failure.

### Defect 4. The `backend` explanation does not fit the shipped rows

`REPRODUCE.md`:

> Rows rebuilt by this command record `"backend": "int"` in their `exact_recheck` where
> the shipped rows record `"fmpz"`. That is the default `--recheck=auto` rule ...
> `AUTO_INT_MAX_N = 50` and chooses `"int" if n <= 50 else "fmpz"`, so the documented
> four-row rebuild (`1-4`) is always `int` while every shipped row above 50 is `fmpz`.

All **400** shipped rows record `"fmpz"`, including `n = 1`, `2`, ..., `50`, which the
auto rule would label `"int"`. So the auto rule explains the rebuild's label but not the
shipped set's, which cannot have been produced under `--recheck=auto`. The following
sentence ("pass `--recheck=fmpz` explicitly to force the same label as the shipped rows")
is consistent with that, so this is a loose explanation rather than a false one, and it
has no effect on any bracket: both backends are exact and I verified rows 1-50 myself.
Minor, neutral.

### Defect 5. The claim program does not enforce the row-acceptance commitment

`PREREG.md` commits: "**A row whose bracket does not meet 1e-60 is not used for beta**".
`code/extrapolate_disjoint_2026-12-03c.py` reads only `n`, `L_man_exp` and `U_man_exp`
(line 200) and never looks at `verdict`, `clears_1e-60` or `exact_recheck`, so a row that
failed to certify would be used silently. No row is in that state - all 400 record
`verdict PASS`, `clears_1e-60 true`, `exact_recheck.ok true` with empty `problems`, and I
re-verified all 400 from the definition - so nothing is wrong in fact. The commitment is
enforced by hand, not by the artifact. Minor.

### Defect 6. Every overclaim figure, mine included, is circular

Disclosed in DESIGN_PROVENANCE section 2 ("It is not independent of this claim"), and I
record it because my defect 1 inherits it: "correct to" is measured against
`80-276 | 277-400`, which is pair C's own condition (c) witness. If the claim's late
decimals were wrong, `M` would be mismeasured in an unknown direction. The two references
do agree on all 298 decimals of the shorter, which is the most that can be said. Neutral.

## 4. What I could not check

- **The Zenodo citation.** `https://doi.org/10.5281/zenodo.22106775` resolved (HTTP 302
  to `zenodo.org/doi/10.5281/zenodo.22106775`) at 2026-12-04T22:53:45Z and then timed out
  with 0 bytes after 40 s. Per the one-honest-request rule I did not retry, so the
  attribution, licence, enclosure, `m = 64000`, "not peer reviewed" and "no priority
  claim" statements in `record/PUBLISHED_RECORD.md` are **unverified**. The arithmetic I
  could check without the source (the claimed value lies inside the quoted interval, the
  quoted width, and ten determined decimals) is correct.
- **The OEIS record page.** I received 3443 of about 17409 bytes before the transfer timed
  out, and did not retry; the page's DATA field, OFFSET, KEYWORD and revision number are
  therefore not confirmed by me. The b-file, which `STATUS_SOURCE.txt` names as the
  comparator, was fetched whole and is byte-identical to the shipped copy at 50 terms.
- **Condition (c) on the untestable designs**, including the 82 of defect 2 and the 283
  adjacent pairs, because rows 401-486 are not in the claim folder and the run's `logs/`
  is outside what I am permitted to read.
- **Whether the superseded programs are byte-identical to the versions that actually ran.**
  The AST checks prove the relations between the shipped files, which is all that can be
  proved from inside the folder.
- **The five files `PREREG.md` cites that are not shipped** (`code/dvp_check.py`,
  `BRIEF.md`, `data/criterion_verbatim.txt`, `LOG.md`, the "83a pull request") and the
  four modules `remez4.py --audit` wants. The folder discloses all nine.
- **The reviewer-attributed sweeps as such** (the 16,950-pair grid, the 5,410,240-pair
  sweep, the roughly 3,000,000 and 4,000,000 gapped draws, the 239 of 300 and 227 of 300
  interleavings, the Spearman figures). I did not reproduce those runs; I ran my own
  exhaustive disjoint-pair search instead, which subsumes the gapped sampling, and my own
  300 interleavings (228 overclaim).
- **Model-truncation error**, which nothing in the folder bounds and which the folder says
  it does not bound. The enclosures I computed are rigorous given the brackets and the
  `m`-term model only; they are not bounds on `beta`.

## 5. Verdict

I reproduced the claimed 274 decimals by my own means - an exact-rational extrapolator
derived from the stated model, over brackets I verified myself from the de la Vallee
Poussin definition in interval arithmetic at 3000 to 6000 bits, all 400 rows passing - and
I reproduced every enumeration figure, every table and every named design in the folder,
including the eleven adjacent counterexamples, the 907 and the 0, and `M = 4` in the
sample where that is what `M` is. The documentation is unusually honest and unusually
accurate: I found no arithmetic error in it. But the claim fails at exactly the place it
chose to stand. Over the design class `PREREG.md` pre-registered and the criterion
words - two disjoint ranges of `n`, not merely adjacent ones - the worst overclaim is 5 in
every licence band that matters and 7 overall, not 4, so the claim's own rule
`MARGIN = 1 + M` licenses at most 273; 82 such designs license 275 or 276 and contradict
the claimed string at decimals 272, 273 and 274, one of them licensing 276 and clashing at
decimal 274 itself; CLAIM.md's load-bearing sentence "the largest overclaim measured
anywhere is 4" is false as written and false in the claim's favour; and the condition (c)
step that would test the worst of those designs was available in the run's own 486-row
ladder, which a file shipped in this same folder reports as built and passing, while
CLAIM.md says the rows "do not exist". Decimals 1 to 271 look to me very well supported by
this data; 272 to 274 do not, and 274 least of all. A claim of 271 on this evidence I
would have passed.

pass: false
