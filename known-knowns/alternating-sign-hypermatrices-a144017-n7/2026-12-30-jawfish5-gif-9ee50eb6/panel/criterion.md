context: subagent
date: 2026-12-30

# CRITERION report: alternating-sign-hypermatrices-a144017-n7 (full success criterion)

## Verbatim success criterion (`claim/target.json`, `claim/spec.md`, `claim/CLAIM.md`)

> "The exact integer A144017(7), not in the DATA when re-fetched immediately before claiming. It must come from two independent runs that agree exactly, using different methods (for example the partial-sum DP vs a corner-sum or meet-in-the-middle count, or the same DP under a different layer order). The same code must reproduce a(0)..a(6)."

## Live OEIS check

- Fetched `https://oeis.org/search?q=id:A144017&fmt=json` once (no retries) on 2026-12-30 10:42:23 MST (`2026-12-30T17:42:23+00:00`), User-Agent `V3R1T4S-hunter (jawfish5-gif; Grok Bot Newton)`, HTTP 200, sha256 `361270cf4af9a860839450cb473d382f99bbfd35a7fadbbc4951bfb8ce6f3b1c`.
- Live DATA: `1,1,2,14,924,852960,27729279360` (offset `0,3`, revision 19, last modified `2026-02-11T16:45:22-05:00`, i.e., 2026-02-11 14:45:22 MST).
- This covers `a(0)..a(6)` only. `A144017(7)` is absent from the DATA.

## Clause-by-clause review

1. **Exact integer `A144017(7)`, not in the DATA when re-fetched immediately before claiming.**
   - Satisfied (`PROVED-HERE` for absence from OEIS DATA). The claimed value in `claim/object/witness.json` is `57106401448859236` (17 digits).
   - Source hashes in `claim/object/witness.json` match the files in `claim/code/`:
     - `claim/code/ashm_m1.cpp`: `ae07021ed73f469b7a3e4bf5e0b4e281d25f06c5f5923b7ec1a0bdcd74781617`
     - `claim/code/ashm_m2.cpp`: `57d11b9eef61c0977aa259e0519a3c9e89063af4fd07622d6bdc192cc221d91c`

2. **Two independent runs that agree exactly, using different methods.**
   - Satisfied literally, with one explicit caveat noted.
   - `claim/code/ashm_m1.cpp` (Method 1): forward partial-sum DP (`0 -> L1 -> L2 -> L3`), row-major 49-bit state encoding (`r * n + c`), row-by-row ASM addition (`rt`), minimum-representative `D_4` canonicalization, SplitMix64 hash, and read-only on-the-fly `L3 -> L4` meet-in-the-middle sum in exact `unsigned __int128`.
   - `claim/code/ashm_m2.cpp` (Method 2): backward partial-sum DP (`J -> L6 -> L5 -> L4 -> L3`), column-major 49-bit state encoding (`c * n + r`), column-by-column ASM subtraction (`ct`), maximum-representative `D_4` canonicalization, MurmurHash3 finalizer, explicit `L4 -> L3` materialization into a pre-keyed atomic array (`acc_arr`) with per-orbit divisibility verification (`wb4 % orb == 0`), and 2-prime CRT reconstruction (`p1 = 2305843009213693951 = 2^61 - 1`, `p2 = 1000000000000000003 = 10^18 + 3`, verified by deterministic 64-bit Miller-Rabin).
   - CRT uniqueness bound (`PROVED-HERE`): the first and last slices of any order-7 ASHM must be permutation matrices (`7! = 5040` choices each) and the 5 interior slices are ASMs (`A005130(7) = 218348`), giving the elementary bound `A144017(7) <= 5040^2 * 218348^5 = 12606866800263789767739277855948800 < p1 * p2 ≈ 2.3058e36` (ratio `0.005467`). Both claimed residues equal `57106401448859236` itself, and `57106401448859236 < min(p1, p2)`.
   - **Caveat:** Both programs belong to the same algorithmic family (`D_4`-orbit partial-sum DP exploiting vertical-reversal meet-in-the-middle `F_back(S) = F_fwd(J - S)`) and were written by the same author, rather than contrasting partial-sum DP against an unrelated formulation such as 3D corner-sum matrices. However, the success criterion explicitly lists "the same DP under a different layer order" as a valid example of different methods, and these two programs differ in layer direction, state orientation, transition operator, middle-layer execution, canonicalization, hashing, and arithmetic.
   - **Compute scope:** Per panel division of labor, I did not recompute `n = 7`; confirmation of the `n = 7` output rests with REPRODUCE, and literature novelty rests with NOVELTY.

3. **The same code must reproduce `a(0)..a(6)`.**
   - Satisfied (`PROVED-HERE`). I compiled `claim/code/ashm_m1.cpp` and `claim/code/ashm_m2.cpp` with `g++ -O3 -march=native -std=c++20 -pthread` and ran both for `n <= 6` on 2 threads under `nice -n 10`:
     - `m1 6 2` reproduced `a(0)..a(6) = 1, 1, 2, 14, 924, 852960, 27729279360` (`n=6` in 102 ms).
     - `m2 6 2` reproduced `a(0)..a(6) = 1, 1, 2, 14, 924, 852960, 27729279360` (`n=6` in 93 ms).
   - **Code-path audit for `n == 7`:** Both files contain `n == 7`-gated fast paths not executed during `n <= 6` calibration: unrolled transition loops (`for_each_next_7` in `ashm_m1.cpp`, `for_each_prev_7` in `ashm_m2.cpp`) and thread-local `FlatMap` parallelization at `k = 3` / `step = 3`. Line-by-line inspection confirms exact semantic equivalence to the general `for_each_next` / `for_each_prev` and sequential `nxt.add` paths. Hash table capacities for `n = 7` (`1 << 12`, `1 << 20`, `1 << 24`) have load factors `<= 51.4%` for the reported orbit counts (`694`, `390816`, `8627003`), and intermediate `uint64_t` weights (`max W_3 <= 104216`, `max W_back4 <= 1.285e8`) are far below `2^64`.

## Definition check, hidden quantifiers, null model, and subsumption

- **Definition equivalence (`PROVED-HERE`):** An `n x n x n` array over `{-1, 0, +1}` is an ASHM iff each horizontal slice is an ASM and vertical partial sums stay in `{0, 1}` from `P_0 = 0` to `P_n = J`. Both programs enforce row and column alternation on every slice and `{0, 1}` vertical partial sums, avoiding the horizontal-slice trap in `claim/spec.md`.
- **Independent definition-level check (`PROVED-HERE`):** I wrote a separate Python checker with no `D_4` reduction, no MITM, and no row/column DP transitions:
  - Pure brute force over all `ASM^n` tuples for `n = 0..3`: `1, 1, 2, 14`.
  - Plain full-layer forward DP over explicit ASMs for `n = 0..5`: `1, 1, 2, 14, 924, 852960`.
  All match OEIS A144017 and both claimant programs.
- **Hidden quantifiers / stretched definitions / null model / subsumption:** None found. Exact integer enumeration requires no statistical null model. The claim targets the full success criterion (not partial win `p1`) and is not subsumed by any other claim in the package.

confirmed_scope: Two independent C++ implementations (forward row-major exact 128-bit meet-in-the-middle DP in claim/code/ashm_m1.cpp and backward column-major materialized 2-prime CRT DP in claim/code/ashm_m2.cpp) each reproduce A144017(0..6) = 1, 1, 2, 14, 924, 852960, 27729279360 and report A144017(7) = 57106401448859236, which is absent from the live OEIS A144017 DATA as of 2026-12-30 and literally satisfies the full success criterion subject to REPRODUCE confirming the n = 7 value and NOVELTY confirming absence from the literature.

pass: true
