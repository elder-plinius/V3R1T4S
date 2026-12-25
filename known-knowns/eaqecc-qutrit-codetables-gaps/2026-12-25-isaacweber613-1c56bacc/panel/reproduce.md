# Independent Reproduction Report

context: subagent

## Claim checked
Target `eaqecc-qutrit-codetables-gaps`: explicit EAQECC `[[n,k,d;c]]_3 = [[32,15,10;9]]_3` with `c >= 1`, exact GF(3) symplectic generator matrix `S` (26 x 64), `c=rank(S J S^T)/2`, `k=n-s+c`, and exact minimum distance `d` (minimum symplectic weight in `span(S)^perp` outside `span(S) ∩ span(S)^perp`) satisfying `d > d_lower=9` and `d <= d_upper=14` for the saved table cell `[[32,15,9-14;9]]_3`.

## Independent checker (written before reading the author's checker)
Only files under `claim/` were used. Work files and compiled helper programs were written in a temporary directory outside `claim/`.

1. **Saved files and hashes**
   - `table/qutrit.php` SHA-256 `37bbf731030c113e2e2e75fe7b5ed0b1d11829cfc4a5f1ad948a38b1ac7c936c` matches `table/record.md`.
   - `object/eaqecc_32_15_10_9.json` SHA-256 `1c56bacca795888184c3243be827c9fcd59efe67fac11f7c45e93991d5d79d70` matches `checker/REPRODUCE.md`.
   - Parsing the saved table HTML finds exactly one entry for `(n,k,c)=(32,15,9)`: `[[32,15,9-14;9]]_3`, so `d_lower=9` and `d_upper=14`. Its title string also matches `table/record.md`.

2. **Matrix and parameter verification** (`own_check.py`, exact Python GF(3)/GF(9) arithmetic)
   - Object fields are `n=32,k=15,c=9,d=10`.
   - `S` is 26 x 64 with entries in `{0,1,2}`; `rank_GF3(S)=26` (26 independent generators).
   - Symplectic Gram matrix `S J S^T` (form `x·z' - z·x'`) has `rank_GF3=18`, so `c=18/2=9`; `k=32-26+9=15`; `c>=1`.
   - `S` equals, row for row, `phi(D9)` interleaved with `phi(w*D9)`. `rank_GF9(G9)=19`, `rank_GF9(D9)=13`, and `G9` is Hermitian-orthogonal to `D9`.
   - `phi(G9)` plus `phi(w*G9)` has rank 38, is symplectic-orthogonal to `S`, and therefore is the full symplectic dual of `span(S)` (dimension 64-26=38).
   - The isotropic part `span(S) ∩ span(S)^perp` has GF(3) dimension `26+38-56=8` (GF(9) hull dimension 4), matching the object's `hull_dimension=4`.

3. **Exact minimum distance** (own Rust exhaustive checker; no author code used)
   - Reduced the distance problem to minimum Hamming weight of the `[32,19]` code over GF(9) with parity-check matrix `D9` (conjugation preserves weight; `phi` maps GF(9) Hamming weight to symplectic weight).
   - Constructed a deterministic family of 32 full-rank 13-column bases `J` whose complements `I` are information sets. Exhaustively verified that every one of the `C(32,9)=28,048,800` 9-subsets contains at least 5 elements of some `J` (`bad subsets = 0`). Hence every codeword of weight `<=9` has support intersecting some information set `I` in at most 4 positions.
   - For each of the 32 information sets, exhaustively enumerated all `16,383,187` information vectors of weight `<=4` (total `524,261,984` candidates), computed the unique completed codeword via `-H_J^{-1}H_I`, and checked its total weight. None had weight `<=9`.
   - Positive witness: `w` has weight 10, lies in `C=rowspace(G9)`, is not in `C^\perp_H`, `phi(w)` is in the symplectic dual, has symplectic weight 10 (and 64-entry weight 10), and `phi(w)` is not in `span(S)` so it lies outside the isotropic part. Thus `d <= 10`; combined with the exhaustive lower bound, exact `d=10`.
   - Sanity check: the same enumerator with threshold 10 immediately found and syndrome-verified a weight-10 codeword.

4. **Cross-check of author's supplied checker**
   - `python checker/check_eaqecc.py object/eaqecc_32_15_10_9.json` printed all checks true and `PASS`; its `hdep.exe` reported `no dependent set of size <= 9: d >= 10` with `nodes=43081972`, agreeing with the independent proof.

## Result
- `[[n,k,d;c]]_3 = [[32,15,10;9]]_3` is confirmed: `n=32`, `k=15`, `d=10`, `c=9>=1`.
- `d=10` is strictly greater than table `d_lower=9` and at most `d_upper=14`.
- All deterministically checkable saved properties pass; no mismatch, missing object, or nondeterminism was found. The external `classical_source` SHA string is only referenced text (the source object itself is not in `claim/`), and is not needed because the explicit matrix and its properties were verified directly.

pass: true
