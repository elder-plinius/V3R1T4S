# REPRODUCE panel verdict, claim_r6

context: subagent (general-purpose, Claude Code Agent tool)

Scope: I read only files inside the claim folder. I opened no other path except my own scratch
directory and this verdict file. To run the documented commands I copied the claim folder into
scratch and ran them there; the claim folder was not modified. All paths below are relative to
the claim folder.

## Verdict: FLAWED

The object reproduces. All 400 certificates are valid. The digit string matches byte for byte, and
every number in the condition (a), (b) and (c) tables comes out of independent code. The
documentation is a different matter. It still makes several universal statements that an
exhaustive enumeration refutes, and those statements are the stated basis for the 3-decimal
margin. It also re-asserts a statement it has withdrawn elsewhere, and it has wrong counts and
wrong cross-references. One of its determinism promises fails. The claimed digits themselves are
not refuted (see section 6).

## 1. The definition, quoted and restated

Quoted from REPRODUCE.md section 0: "`E_m(|x|)` is the error of the best uniform approximation of
`|x|` on `[-1,1]` by real polynomials of degree at most `m`: E_m(|x|) = min over p of degree <= m
of max over x in [-1,1] of | p(x) - |x| |. Bernstein's constant is `beta = lim_{n->inf} 2n
E_2n(|x|)`. ... E_2n(|x|) = E_n(sqrt t) on [0,1]".

Restated: row n brackets the minimax error of degree-n polynomials in t against sqrt(t) on [0,1].
This equals E_2n(|x|) because the best approximation of an even function is even. Lower bound
(de la Vallee Poussin): if p - sqrt(t) alternates strictly at n+2 increasing points, then E is at
least the smallest of those errors. Upper bound: E is at most sup |p - sqrt(t)|.

## 2. Own checker (written before reading any author code)

- Own derivation: with t = s^2, 2t - 1 = T_2(s), so T_k(2t-1) = T_{2k}(s). That gives
  g(s) = p(s^2) - s = sum c_k T_{2k}(s) - s exactly. Scaled by 10^D, this is an integer
  polynomial G. All inputs are parsed exactly (strict plain-decimal parser; dyadic mantissa/exponent).
- Lower bound: n+2 points, strictly increasing, in [0,1]; G(s_i) is evaluated in Arb (4000 bits,
  escalating to 32000, then exact fmpq). The signs must strictly alternate and every |g(s_i)| must
  be >= L.
- Upper bound: n intervals, each with 0 < a_j <= b_j <= 1, pairwise disjoint and ordered. Each one
  must certainly contain a root of g': strict opposite signs at the ends, or an exact zero on a
  degenerate interval. I also computed the exact Descartes sign-change count of G'. The bound is
  max(|g(0)|, |g(1)|, |g(a_j)| + M2_j (b_j - a_j)^2 / 2) <= U.
- **Own second-derivative constant:** M2_j is a rigorous Arb ball enclosure of g'' over each
  [a_j, b_j], which is local. The global Markov constant sum |c_k| (2k)^2((2k)^2-1)/3 is checked
  separately.

## 3. Certificate rows: 400 of 400 verified

- The file has n = 1..400, each exactly once, ascending. Every row passes both tests, with the
  local and also the global g'' constant.
- The Descartes count of g' equals n on every row, so the supplied intervals exhaust the positive
  roots.
- 4000-bit balls decided every comparison; no exact fallback was needed.
- Smallest lower-bound margin: (min|g| - L)/L = 10^-702.7 (n = 396). This matches the documented
  "about 1e-703". Smallest upper margin: 10^-643.2 (n = 382).
- Relative widths run from 10^-440.4 to 10^-444.0. Row 1 is exact, L = U = 1/8.
- Every row n <= 200 is below 1e-60 (partial win p1; there is no n = 0 row, as disclosed).
- Metadata on all 400 shipped rows: solver remez4, re-check backend fmpz, verdict PASS, dps 450.

## 4. Digit string, conditions, certification clause

- My own exact-rational extrapolation is independent code. It uses
  w_i = prod n_i^2/(n_i^2 - n_j^2) with floor/ceil at 10^-1500.
- Condition (a) pairs 10-214|215-333, 40-220|221-333 and 80-230|231-333 license **281 / 285 / 279**.
  They agree with each other on 279. Decimals 277-279 are 5, 6, 7.
- **The digit string is byte-for-byte identical** to object/beta_decimals_276.txt: 279 bytes,
  "0." + 276 decimals + LF. It is a truncation: rounding would give a final 9.
- Condition (c), strict reading: 10-257|258-400, 40-264|265-400 and 80-276|277-400 license
  **326 / 328 / 334**. All three reproduce the 276 decimals. Every block's own n_max rises by at
  least 20% (257/214, 264/220, 276/230, 400/333).
- Condition (b): the first 50 decimals equal record/b073001.txt (offset 0,1).
- Certification clause: 400/400 (section 3).

## 5. Defect injection

- Rows 1, 2, 57, 214, 333 and 400: **124 defects injected, 120 rejected.**
- The 4 accepted are not defects:
  - on row 1, "L := U" and "swap L, U" are no-ops, because L = U = 1/8;
  - on rows 57 and 333, a +1e-460 shift of c_0 is smaller than the spread of |g| across the
    points, so the mutated row is still a valid bracket (re-proved rigorously).
- The rejected defects include:
  - L moved just above the evaluated min |g(s_i)| (L <= U kept);
  - U moved just below the evaluated extremes (L <= U kept);
  - a c_0 shift, a coefficient sign flip, and swapped, moved or out-of-range points;
  - points read as t;
  - a dropped, duplicated, shifted, widened, reversed or zero-straddling root interval;
  - an interval beyond 1, a relabelled n, scientific notation, and a fraction string.
- 18 controls were all accepted: a no-op, U doubled, and L halved.

## 6. Trying to break it: exhaustive pair enumeration (main finding)

- **Method.**
  - Fast step: every consecutive block [a,b] with at least 8 nodes and b <= 400 (77,421 blocks).
    The centre comes from exact-integer Neville at x = 0 (scale 10^-2600). The half-width is
    sum |w_i| n_i (U_i - L_i) from closed-form weights; lo = c - R and hi = c + R exactly.
  - Validation: on 24 named blocks this matched the exact rational code with 0 mismatches.
  - Exact re-check: every pair quoted below was recomputed in exact rationals.
- **Results** ("correct" means measured against the 334-decimal cap-400 witness):
  - **adjacent `75-222 | 223-324` licenses 278 and contradicts the claim at decimal 276**
    (overclaim +3);
  - adjacent `93-231 | 232-332` licenses 277 and contradicts at 276;
  - 16 adjacent pairs that license >= 276 contradict the claim, 9 of them with cap <= 333;
  - gapped `118-245 | 293-385` and `87-228 | 305-396` license **279**, the same as the weakest
    condition (a) pair, yet both contradict at **276** (overclaim +4);
  - at cap 400, gapped `151-267 | 310-400` licenses 276 and contradicts at 275, and
    `9-207 | 311-400` licenses 276 and contradicts at 273. Adjacent `215-313 | 314-400` licenses
    267 and contradicts at 267;
  - adjacent overclaims of +4 occur at high licensed counts: `38-233 | 234-348` licenses 307 and
    is correct to 303. The same holds for `50-232 | 233-345` and `114-257 | 258-365`;
  - rates, to be fair to the claim:
    - of 1,126,409 adjacent pairs licensing >= 240, 2454 overclaim (0.22%) and 935 contradict the
      claim;
    - of 466,132 adjacent pairs licensing >= 276, 1535 overclaim and 16 contradict.
- **What still supports the digits.**
  - No disjoint pair in the enumeration that licenses more than 279 contradicts the claim. The
    highest-licensing contradicting pairs are the two gapped pairs at 279.
  - All three cap-400 witnesses (326-334) agree with the claim, and so does the 298-decimal
    reference.
  - The confirmed 96-232|233-333 = 275 is the best adjacent pair over all splits with
    96 <= a, b <= 333, not only splits of [96,333].
  - Taken together, the 276 digits remain well supported as an asymptotic determination. What
    fails is the documented argument for the margin.

## 7. Documented commands

`python3` was replaced by the venv interpreter, because `python3` is a Store stub on this
machine. All commands were run in a scratch copy.

- REPRODUCE.md section 1, sha256: 24/24 OK.
- `certify_ladder_v2.py 1-4 120 0 - --solver=remez4 --certs=out/recheck.jsonl`:
  - output exactly as promised: four PASS rows, `rel width 0.000e+00` on row 1, E_1 a
    zero-width bracket of 0.125 to 70 decimals, about 1 s;
  - rebuilt rows record backend `int`, and they contain the shipped brackets;
  - a rerun gives identical stdout and identical JSON.
- `extrapolate_disjoint_2026-12-02.py object/certs_exact_1-400_dps450.jsonl record/b073001.txt`:
  - output as promised in section 3;
  - deterministic;
  - byte-identical to the output of the 12-01 file;
  - the third-argument file is byte-identical to object/beta_decimals_276.txt;
  - the ASTs are identical once the docstrings are removed.
- `extrapolate_parity_2026-12-01.py`: deterministic. It prints 276, the witnesses
  339/338/333/313/278, and the `409...` note.
- `design_survey_2026-12-01d.py CERTS CLAIMED_DIGITS_FILE`:
  - deterministic;
  - every row of DESIGN_PROVENANCE.md section 3 matches, including the stale "<- THE CLAIM" label
    that the document discloses;
  - its memo key has no collisions on the node sets it builds.
- `extrapolate_v2_certified.py CERTS` (docstring usage): ran in 78 s. On the shipped file it
  reports D = 298 from 97-248|249-400, not the 247 of 96-214|215-333 that REPRODUCE.md's table
  associates with it. Its closing line is `0.000e+00`, as disclosed.
- **Failure of a documented promise:** REPRODUCE.md section 6 says the certifier chain has "no
  wall-clock dependence" and that re-runs "must reproduce byte-identical output". It prints
  timing columns. Two runs of `certify_ladder_v2.py 30,60 120 0 - --solver=remez4` differ in those
  columns. Computed values are identical; the 1-4 rebuild only matched because every time rounded
  to 0.0.

## 8. Load-bearing numbers in DESIGN_PROVENANCE.md

All of these were confirmed by my own code:

- 281/285/279;
- 247 and 261, each agreeing with the claim on all the decimals it determines;
- gapped 100-228|239-333: licenses 266, correct to 265, contradicts at 266;
- 10-211|232-333: licenses 279, correct to 277;
- 96-232|233-333: 275 (and 96-236|237-333: 269);
- parity [114/122/130, 333]: 267/263/258;
- mod-4: licenses 277, correct to 276;
- parity [50/70/82, 333] overclaim by 1, and [261,400] by 2;
- the parity blocks sit 0.1584 and 0.5196 units of 1e-276 below the 334-decimal witness;
- 384 vs 345 pins; 215-333 correct to 298 against the reference and 305 against the 334 witness.

Not reproducible from shipped code:

- 239/300, 227/300, 0/509, 37/509 and 3243.
- The Spearman -0.81 to -0.83. Over the 32 blocks of the section 3 table I get -0.73, and -0.67
  after excluding the reference-capped blocks; the set the document used is not stated.

## 9. Documentation that is still wrong, selective or miscross-referenced

1. CLAIM.md: "no design that reaches it disagrees". **False.** See section 6: adjacent
   75-222|223-324 reaches 278 and disagrees at 276.
2. CLAIM.md and DESIGN_PROVENANCE.md section 2 give the reason for the 3-decimal margin as "the
   worst overclaim found among disjoint pairs is 2". **False.** Disjoint pairs, adjacent ones
   included, overclaim by 3 and 4. Two pairs licensing 279 are wrong at 276.
3. CLAIM.md "adjacency is" what makes a pair trustworthy. DESIGN_PROVENANCE.md section 2 and
   section 4 item 5 say "clean in 3243 adjacent pairs tested at caps 250-400". REPRODUCE.md
   sections 4 and 5 say "the class that held up in testing" and "0 of 509". **All refuted** by the
   exhaustive enumeration: thousands of adjacent pairs overclaim, and 935 contradict the claim.
4. DESIGN_PROVENANCE.md section 6 item 5: "Try to find a pair of disjoint ranges that contradicts
   the claimed digits. None was found here". **False even by its own section 2**
   (100-228|239-333), as well as by section 6 above.
5. **A withdrawn claim is still asserted.** CLAIM.md says "almost every parity split tested
   overclaims by exactly one decimal", and the claim program's 12-02 docstring says "essentially
   every parity split". DESIGN_PROVENANCE.md section 2 says "It is not true that almost every
   parity split overclaims".
6. DESIGN_PROVENANCE.md section 2: "four in the section 3 table overclaim by nothing". Only three
   parity rows do (96-333, 241-400, 281-400). Counting every interleaved design gives six.
7. DESIGN_PROVENANCE.md section 3: "the three in section 1 at 326/328/334". **Wrong
   cross-reference:** section 1 does not contain them. They are in section 5 and in CLAIM.md.
8. REPRODUCE.md section 2 table: the false "269 with no cap" statement is "corrected ... in
   DESIGN_PROVENANCE.md section 4". **Wrong cross-reference:** "269" does not appear anywhere in
   DESIGN_PROVENANCE.md.
9. REPRODUCE.md section 2 table: "Two statements in its [12-01] docstring are false". There is a
   third, the "essentially every parity split" sentence, and it survives into the 12-02 docstring.
10. REPRODUCE.md section 2: "Three extrapolation programs ship here". Its own table lists four.
    Section 6: "All five programs in code/ ... the three extrapolators" omits the 12-01
    extrapolator.
11. REPRODUCE.md section 6: the determinism and "no wall-clock dependence" promise fails for the
    certifier's stdout (section 7).
12. DESIGN_PROVENANCE.md introduction:
    - It says sections 1 and 5 come from the disjoint and parity programs. The figure 261 is
      printed only by the survey.
    - It lists only "the two randomisation counts" as not reproducible. Section 2 also cites
      3243, 37/509 and 227/300, none of which shipped code reproduces.
13. The 509-sample is described inconsistently: "disjoint splits" in CLAIM.md and in the
    DESIGN_PROVENANCE.md introduction, "adjacent" in DESIGN_PROVENANCE.md section 2 and
    REPRODUCE.md section 5.
14. Minor:
    - REPRODUCE.md: lower-DPS brackets "must contain" the shipped ones. They need only overlap;
      containment does hold for rows 1-4.
    - REPRODUCE.md associates extrapolate_v2_certified.py with 96-214|215-333 and 247. On the
      shipped data it reports 298 from 97-248|249-400.
    - The 12-02 docstring's usage line names the 12-01 file.

## Repair hint

- Withdraw items 1-4 of section 9 and fix items 5-13.
- Publish the exhaustive enumeration instead of the 509/3243 samples, with its rates and the
  contradicting pairs: 75-222|223-324, 93-231|232-332, 118-245|293-385, 87-228|305-396 and
  151-267|310-400.
- Rest the margin on what the data does show:
  - every disjoint pair licensing more than 279 agrees with the claim;
  - the three cap-400 witnesses agree to 326 or more.
  Alternatively, widen the margin.
- Drop the timing columns from the certifier's stdout, or qualify the determinism claim.

pass: false
