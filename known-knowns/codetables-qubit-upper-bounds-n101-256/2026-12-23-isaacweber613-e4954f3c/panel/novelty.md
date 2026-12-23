# Novelty review: [[102,4]] upper bound lowered from 35 to 33

context: subagent (fresh session started for this panel role)

## Scope and claim checked

Claim reviewed from `claim/README.md`, `claim/REPRODUCE.md`, `claim/data/`, and `claim/object/`: two exact integer Farkas certificates (`claim/object/cert_102_4_34_sh.json`, `claim/object/cert_102_4_35_sh.json`) show the quantum weight-enumerator LP with Rains shadow rows is infeasible at d=34 and d=35 for qubit [[102,4]], hence no [[102,4,d]] stabilizer code exists for d >= 34 and the live upper bound 35 drops to 33. The claim is compared against everything known in the live codetables.de page, the V3R1T4S repository (tree, releases, known-knowns, known-unknowns, open and closed pull requests, code search), and literature/code from the last 24 months.

## Primary live fetch (single attempt, no retries)

- URL: https://codetables.de/QECC.php?q=4&n=102&k=4
- Method: plain `curl.exe -sS --max-time 60 -A "V3R1T4S-panel-novelty/1.0 (verification; single fetch)"`; one request only, no retry.
- UTC time: started 2026-12-23T15:30:31Z, ended 2026-12-23T15:30:32Z; response header `Date: Wed, 23 Dec 2026 15:30:32 GMT`.
- HTTP status: 200 OK (headers: `Content-Type: text/html; charset=UTF-8`, `Server: Apache`, `X-Powered-By: PHP/8.4.29`, `X-WS-RateLimit-Limit: 1000`, `X-WS-RateLimit-Remaining: 999`; no challenge or block).
- Body: 42,923 bytes, sha256 `501c088103a7f820b7fa9b31088fc5c092eca72c04dacaae4f15e9d636873162`.
- Value shown (quoted): `Bounds on [[102,4]]_2 ... lower bound: 20 ... upper bound: 35`; construction is `[[102,4,20]]` from a cyclic [[93,3,21]] code.
- Page notes (quoted): `For n>100, the upper bounds on qubit codes are weak (and not necessarily monotone in k).` Footer: `last modified: 2022-08-02`, `Last change: 10.06.2024`.
- Hash agreement: live body sha256 equals the saved `claim/data/QECC_q4_n102_k4.html` sha256 `501c088103a7f820b7fa9b31088fc5c092eca72c04dacaae4f15e9d636873162`. The saved full-table snapshot `claim/data/qubit_table_full_live.html` locally hashes to `26245491ba119789eb338424ade4e6b5a74dd46e12df7cec47dd79845de4b0b6` (matches claim README). The full table was not re-fetched.

## Repository evidence (elder-plinius/V3R1T4S)

All API/raw reads were performed 2026-12-23 between 15:30:32Z and 15:41:03Z.

### Repo state, releases, tree, TROPHY_CASE.md

- `GET https://api.github.com/repos/elder-plinius/V3R1T4S`: default_branch `main`, `pushed_at` 2026-12-18T13:00:06Z, `updated_at` 2026-12-23T15:22:27Z, `open_issues_count` 653.
- `GET https://api.github.com/repos/elder-plinius/V3R1T4S/releases?per_page=100` returned `[]` (0 releases). `GET https://api.github.com/repos/elder-plinius/V3R1T4S/tags` returned 0 tags; branches returned only `main`. No release assets exist that could carry a newer value.
- `GET https://api.github.com/repos/elder-plinius/V3R1T4S/git/trees/main?recursive=1`: tree sha `f74d96a764569e8c1b6c59984784c593bca07cc4`, 15,527 entries, `truncated: false`.
- `https://raw.githubusercontent.com/elder-plinius/V3R1T4S/main/TROPHY_CASE.md` (31,306 bytes, 100 lines, 53 rows): covers six result families as of 2026-10-10/12 (degree-diameter graphs, constant-weight codes, matrix multiplication, Lehmer, VNN-COMP, RobustBench). It has no codetables/qubit-bound row and no mention of [[102,4]], shadow LP, or Farkas bounds. The qubit-upper-bound work lives under `known-knowns/`, not in TROPHY_CASE.md.
- `https://raw.githubusercontent.com/elder-plinius/V3R1T4S/main/known-unknowns/physics/codetables-qubit-upper-bounds-n101-256.md` (5,583 bytes): target open as of 2026-10-15; states upper bounds above n=100 are weak and that a win must not be implied by standard propagation rules.

### known-knowns and other entries

- Tree paths under `known-knowns/codetables-qubit-upper-bounds-n101-256/`: 68 claim directories, 107 object files. Extracting (n,k) from object certificate filenames gives 68 distinct cells: (104,2), (105,4), (107,2), (108,3), (110,2), (110,5), (111,3), (112,4), (113,2), (114,3), (115,2), (115,4), (116,2), (117,3), (118,4), (119,5), (120,2), (122,1), (123,2), (124,3), (125,4), (127,2), (128,5), (129,2), (132,1), (133,2), (135,1), (135,6), (135,8), (139,1), (140,2), (142,2), (145,1), (146,2), (148,2), (150,3), (152,1), (154,1), (155,3), (155,6), (158,1), (159,2), (161,2), (164,1), (165,2), (165,6), (167,2), (171,1), (173,2), (175,3), (177,1), (180,2), (183,1), (185,3), (190,2), (192,2), (195,2), (200,2), (200,5), (200,10), (207,2), (213,2), (215,6), (219,2), (225,2), (230,3), (230,5), (230,10).
- None is (102,4); all 68 claimed cells have n >= 104. The claimed map in `claim/data/closure_known.json` has exactly these 68 keys and values, and (102,4) is absent.
- Other known-knowns entries checked in the tree: `known-knowns/codetables-eaqecc-qubit-gaps/` has one claim ([[19,2,11;9]] qubit EAQECC, n=19); `known-knowns/eaqecc-qutrit-codetables-gaps/` is qutrit (not qubit); `known-knowns/codetables-binary-linear/` holds classical linear-code bounds and qubit stabilizer **lower-bound** codes (e.g. [[23,9,5]], [[37,26,4]], [[91,73,5]]), not upper bounds for [[102,4]]. No other entry or PR supplies a qubit upper bound for [[102,4]] or its neighbours.
- GitHub code search API `GET https://api.github.com/search/code` on `repo:elder-plinius/V3R1T4S`: query `"102,4"` returned 5 hits, all unrelated non-codetables files (a planetary-science note, an FMM panel note, and three FJSSP data JSONs); query `"[[102"` returned 0.

### Pull requests (open and closed)

- `GET https://api.github.com/search/issues?q=repo:elder-plinius/V3R1T4S+is:pr+is:open` returned `total_count` 597, matching the claim's snapshot; all 597 open PRs were also listed via `https://api.github.com/repos/elder-plinius/V3R1T4S/pulls?state=open&per_page=100&page=1..6` and their titles/bodies scanned.
- Query `repo:elder-plinius/V3R1T4S is:pr is:open "codetables-qubit-upper-bounds-n101-256"`: `total_count` 0. No open PR targets this cell or target.
- Query `repo:elder-plinius/V3R1T4S is:pr "codetables-qubit-upper-bounds-n101-256"`: `total_count` 69 = 68 merged claims + closed/unmerged PR #260 (`[claim] codetables-qubit-upper-bounds-n101-256: [[150,1]] upper bound lowered from 51 to 49`, merged_at null). Parsing the 68 merged PR titles gives 68 cells and new upper values that match `claim/data/closure_known.json`'s `claimed` map exactly (0 missing, 0 extra, 0 value mismatches); (102,4) is not among them.
- Cell searches across all PRs and issues: `is:pr "102,4"` 0; `is:pr "[[102,4]]"` 0; `is:issue "102,4"` 0; repo-wide `"102,4"` 0; repo-wide `"[[102,4]]"` 0. `is:pr "102, 4"` returned 8 unrelated hits (FMM, classical codetables-binary-linear GF(4) codes [157,10,102]/[160,11,102], Ramsey/group-testing numbers, etc.), none a qubit [[102,4]] bound. `is:pr "codetables" "102"` returned 5 hits, all classical `[157,10,102]`/`[160,11,102]`/`[148,7,107]` code claims, `[162,11,103]_4` classical submission, or PR #102 for cage-upper-bounds; none is [[102,4]] qubit.
- Immediate-neighbour PR searches: `"101,4"` 0, `"102,3"` 0, `"103,4"` 0, `"101,5"` 0, `"100,5"` 0, `"104,4"` 0; `"105,4"` returned only merged PR #269 ([[105,4]] 35 -> 34), already in known-knowns and only implying [[102,4]] <= 34 via R2/R1-type closure, not <= 33.
- Open PR scan: `is:pr is:open qubit` returned 8 PRs (magic-state-stabilizer, qrac, magic-state-distillation, codetables-binary-linear #528 lower-bound code [[37,26,4]], polytof, three qutrit eaqecc claims); `is:pr is:open codetables` returned 8 PRs (the same codetables-binary-linear lower-bound #528, qutrit eaqecc PRs, ame-states audit); `is:pr is:open "codetables-qubit-upper-bounds-n101-256"` 0. No open PR claims [[102,4]], an upper bound <=33, or a neighbour bound that would propagate to <=33.
- Global GitHub code search (`https://api.github.com/search/code`) for `"[[102,4,33]]"`, `"codetables-qubit-upper-bounds-n101-256" "102,4"`, `"no [[102,4"`, `"[[102,4]]" "codetables"`, `"102,4,33" "codetables"`: all `total_count` 0. A global hit on an external `stabilizer-codetables-records` repository (created 2026-12-07) was inspected: it holds exact-certified **lower-bound** code records for q=2..8; exact key `"102,4"` is absent from its q=2 and q=4 record and prior-art files.

## Claim-internal checks and propagation

- Ran `sh verify-it-yourself/run_checks.sh` from `claim/`: PASS. Output: both [[102,4,34]] and [[102,4,35]] verified by three exact checkers (`value_positive=True`, `max_col<=0`, 478/448-digit values, 68 multipliers each); `check2 PASS`; live [[102,4]] lower 20 upper 35; live-only propagation closure 34; live+68 known-knowns closure 34; chain `(100,5) upper 32 -> R3 (101,4) <= 33 -> R3 (102,3) <= 34 -> R1 (102,4) <= 34`; certified new upper bound 33 = 34 - 1 strictly below closure 34.
- Local sha256 verified: `claim/data/QECC_q4_n102_k4.html` `501c088103a7f820b7fa9b31088fc5c092eca72c04dacaae4f15e9d636873162`; `claim/data/qubit_table_full_live.html` `26245491ba119789eb338424ade4e6b5a74dd46e12df7cec47dd79845de4b0b6`; `claim/object/cert_102_4_34_sh.json` `e4954f3c950f300651bbfdf69b1c57fed47204e9bb3228b456046d2fcc93a2f2`; `claim/object/cert_102_4_35_sh.json` `edc26f6b247eae7050f515d5714340f8b02de35939dcecb1332fe7e4d0e225a1` (all match `claim/README.md`).
- Comparison: live upper bound 35; live-only closure at (102,4) 34; live + 68 known-knowns closure 34; new certified upper bound 33, strictly below both by 2 and 1 respectively. To imply <=33 by trivial propagation one would need a published/live value such as U(102,3) <= 33 (R1; live 35, closure 34), U(103,4) <= 33 (R2; live 35, closure 34), or U(101,5) <= 32 (R3: U(102,4) <= U(101,5)+1; live 34, closure 33). No such value exists in the live table, known-knowns, PRs, or literature searched. The claim's LP relaxation is feasible at d=33 and d=20 (`claim/data/lp_results_excerpt.jsonl`), so 33 is the LP boundary; a feasible LP at 33 is not a code and does not lower 33 further.

## Literature search (last 24 months, 2024-12-23 through 2026-12-23)

Endpoints: `https://export.arxiv.org/api/query` (Atom API, queries listed below), `https://arxiv.org/html/` and `https://arxiv.org/pdf/` (each followed by the arXiv paper identifier; full-text grep for `102,4`, `[[102`, and `102`), plus web search and `https://aqora.io/papers/W7250498003`.

### Queries and headline results

- arXiv API `all:"[[102,4"` -> 1 hit, only unrelated 1002.0588v28 (2010) on self-dual 1-configurations `(102_4)_1`; `all:"102,4" AND all:"quantum"` -> 0. Queries `all:"quantum stabilizer codes" AND all:"linear programming"`, `all:"quantum code" AND all:"shadow enumerator"`, `all:"quantum codes" AND all:"weight enumerator" AND all:"upper bound"`, `all:"quantum codes" AND all:"Rains" AND all:"bound"`, `all:"qubit stabilizer codes" AND all:"upper bounds"`, and the `abs:` variants returned recent titles listed below; none reports a [[102,4]] upper bound <= 33.
- Web queries: `"[[102,4]]" quantum stabilizer code upper bound` (no results); `"[[102,4" quantum code` (only codetables.de pages); `"102,4" qubit stabilizer code distance 33 OR 34 OR 35` (codetables cell lower 20 upper 35; an unrelated planar LDPC list); `"codetables.de" "102" "k=4" OR "[[102,4]]" OR "102,4,20"` (codetables cell lower 20 upper 35; classical BKLC [102,4,76] over GF(4)); `"[[102,4,20]]" OR "[[102,4,33]]" OR "[[102,4,35]]"` (only codetables cell); `"102,4,33" OR "102,4,34" OR "102,4,35" quantum code` (no quantum results); `Grassl quantum code tables upper bounds linear programming n>100 qubit codes 2026` (only lower-bound papers); `stabilizer code upper bound shadow enumerator linear programming rational certificate 2026 n=102` (unrelated). No public table or paper found listing <= 33 for [[102,4]].

### Recent papers checked in full text for cell 102,4

- arXiv:2610.37894v1, "Twisted Fourier Analysis of Quantum Weight Enumerators" (2026-10-27): 0 occurrences of "102"; improves two Grassl entries, [[11,3,5]] and [[11,5,4]]_3, not [[102,4]].
- arXiv:2603.19901v1, "SDP bounds on quantum codes: rational certificates" (2026-03-20): improves 18 upper bounds only for 6 <= n <= 19; "102" occurs once in a numeric table, no [[102,4]].
- arXiv:2601.15446v1, "Check-weight-constrained quantum codes: Bounds and examples" (2026-01-21): 0 occurrences of "102"; constrained CSS/subsystem check-weight bounds, not general [[102,4]].
- arXiv:2501.10163v3, "Invariant Theory, Magic State Distillation, and Bounds on Classical Codes" (2025-01-17, updated 2026-03-23): 0 occurrences of "102"; concerns [[n,1]] GF(4) M3 codes/quantum consistency constraints, not [[102,4]].
- arXiv:2502.14165v1, "A Quantum Analog of Delsarte's Linear Programming Bounds" (2025-02-20; PDF text 230,857 chars): 0 occurrences of "102,4"/"[[102"; one "102" equation number; general framework, no table entry.
- arXiv:2611.08744v2, "Random encoders and expurgation improve 1,873 entries of the Grassl qubit code tables" (2026-11-05/10): 0 occurrences of "102" in full HTML; reports 192 explicit codes and raises lower bounds only (d=5..13); no upper bound lowered.
- Hexagon preprint hexagon:2612.01318v1, "Universal Analytic Upper Bounds Beyond Rains's Linear Programming Limit and Exact Rational Three-Copy Certificates for Odd-Length Distance-Two Binary Quantum Codes" (2026-12-12; PDF text): 0 occurrences of "102"; distance-2 codes only, not distance ~33/[[102,4]].
- arXiv:2612.22713v1, "Applications of invariant theory for CSS codes" (2026-12-14): 0 occurrences of "[[102,4]]" or "102,4"; 102 mentions are equations/references.
- arXiv:2604.25790v2, "Mixed-dimensional quantum MacWilliams identity..." (2026-04-28): 0 occurrences of "[[102,4]]"/"102,4"; 102 occurrences are basis states.
- arXiv:2601.19848v2, "Theory of low-weight quantum codes" (2026-01-27): no 102,4; weight-constrained exact n<=9 results.
- arXiv:2612.26042v1 (2026-12-16): 0 occurrences of "102"; ternary code record only.
- arXiv:2610.36700v1, "Ancestor Lifting of Quasi-Cyclic Additive Codes and Certified Quantum Codes" (2026-10-27): no [[102,4]]; 102 occurrences are support-set entries; lower-bound certified codes only.
- arXiv:2612.33468v1, "Improved Quantum Stabilizer Codes From Bivariate Polynomials and Trace Maps" (2026-12-20): "102" occurrences refer to a count of 102 new lower-bound codes, not length 102; no [[102,4]].
- arXiv:2612.29978v1 (2026-12-12): only a reference to Phys. Rev. Lett. 102; no [[102,4]].
- arXiv:2611.21709v1, "QEDist: Practical Exact Distance Certification for Stabilizer Codes" (2026-11-16): certifies distances of explicit codes, not table upper bounds.
- aqora.io/papers/W7250498003, "Breaking 72 Records in Grassl's Quantum Code Tables on a Laptop via Subset-Exact Expurgation" (published 2026-12-14): 0 occurrences of "102"; lower bounds only, for d in {5,6,7}, n in [83,255].
- arXiv:2610.24025v1 (2026-10-16): qubit codes [[20,11,4]] and [[43,32,4]], n<=43; lower bounds only.
- arXiv:2604.16023v2 (2026-08-26): intrinsic quantum code SDP bounds; no [[102,4]].
- arXiv:2611.08744 cross-references and arXiv:2610.24025 both concern lower-bound code tables, so even where they improve cells, they cannot lower an upper bound.

## Novelty conclusion

The object is two new exact Farkas infeasibility certificates at d=34 and d=35 for the published Shor-Laflamme/Rains-shadow weight-enumerator LP. The method is standard and the claim does not present a new algorithm; novelty rests on the new exact certificate and the resulting cell bound for [[102,4]]. It is not obtained from a published object by deletion, restriction, relabelling, symmetry, propagation, or local numerical polish: no prior certificate or claimed value exists for (102,4), and the standard propagation closure (live-only or live plus all 68 known-knowns claims) is 34. The live page still lists upper 35 (single fetch: HTTP 200, 2026-12-23T15:30:31Z-15:30:32Z, sha256 501c0881...), open PRs contain no competing claim (0 for target id, 0 for the cell, immediate-neighbour searches 0), closed merged claims cover 68 other cells matching the closure input exactly, and no 2024-12-23 to 2026-12-23 paper or code hit lists [[102,4]] <= 33 or a neighbour value that trivially implies <= 33. The certified 33 strictly beats the live 35 and the propagation closure 34; it is not a tie.

verdict: SURVIVES

pass: true
