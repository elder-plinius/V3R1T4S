# REPRODUCE review: 15 single-cell-dna-sequencing MaxSAT instances below best_known_cost
context: fresh subagent started for this claim only

Role: REPRODUCE. Files read: claim/CLAIM.md, claim/target.md, claim/REPRODUCE.md, claim/rows.csv, claim/SHA256SUMS, claim/data/meta.db, claim/data/inst/*, claim/object/*. I opened claim/code/verify.py (and glanced at claim/code/zero.py and claim/provenance/README.md) only after my own checker had run on every row. I modified nothing under claim/. My scratch files are in panel/work-reproduce/ (mycheck.cpp, compare.py, gbdhash.py, mkcorrupt.py and the *_out.txt logs). Every process was run on its own under `nice -n 15`. Peak memory was under 25 MB. I started no solver.

## Definition used (quoted)
From claim/REPRODUCE.md step 2: "lines starting with 'c' are comments. New format: `h l1 l2 ... 0` is a hard clause, `w l1 l2 ... 0` a soft clause of weight w. Old format: header `p wcnf <vars> <clauses> <top>`; a clause of weight >= top is hard. Literal l > 0 means variable l is true, l < 0 that it is false. Cost = total weight of soft clauses without a true literal. The assignment is feasible when every hard clause has a true literal." Step 3: "Object (<hash>.sol.xz): `v`, then one signed literal for each variable 1..n."
From claim/target.md success_criterion: "a complete assignment to the standardised WCNF (... GBD hash equal to the row's hash) that satisfies every hard clause and whose total weight of falsified soft clauses is strictly less than B".

## My checker (panel/work-reproduce/mycheck.cpp, C++, written before reading verify.py)
- Works in a single streaming pass over the xz-decompressed instance and adds up weights in 128-bit integers.
- Rejects the object on any of these:
  - a duplicate variable, a missing variable in 1..n, or a variable above n (n is the header variable count in the old format, the largest variable in the new format);
  - a 0 literal, a bad token or a non-`v` line;
  - a hard clause with no true literal;
  - a malformed clause line or a zero weight;
  - a literal above the header count, or a header clause count that does not equal hard + soft.
- Prints the hard, soft and variable counts and the cost.

## Results, row by row
For every row my checker reports:
- format: old for 52abf84a0c, 8fb439367e, b136c5b771, ebbfbaaa32 and fcb898bbb6, new for the others;
- every variable assigned exactly once: no duplicates, nothing missing, nothing extra;
- 0 hard clauses violated;
- no bad lines;
- variable, hard and soft counts equal to rows.csv;
- in the old format, header clause count = hard + soft, and every soft weight below top (soft weight sum = top - 1).

compare.py then checked, per row:
- cost equals `ours`;
- `ours` < `public_best` <= `best_known_cost`;
- below_public = public_best - ours, and the % equals it;
- the meta.db row, loaded into sqlite: family single-cell-dna-sequencing, disqualified 'no', optimal_cost 'unknown', best_known_cost equal to rows.csv.

Results (gbd = gbdc.wcnfhash of data/inst/<hash>.wcnf.xz; verify.py run with `OURS BEST_KNOWN_COST` as REPRODUCE.md says):

| row | my cost (= ours) | public_best | best_known (meta.db) | meta.db fields | gbd | verify.py | all checks |
|---|---:|---:|---:|---|---|---|---|
| 26cbedb22d | 1539737897422222 | 1547430962711202 | 1547430962711202 | ok | match | PASS | OK |
| 2d655dead8 | 816233900111282 | 822716631543200 | 825303004422848 | ok | match | PASS | OK |
| 3e7323d788 | 1066423655378042 | 1072641029828876 | 1078385915841721 | ok | match | PASS | OK |
| 4a7a9159c6 | 4530584396253753 | 4572868207305600 | 4572868207305600 | ok | match | PASS | OK |
| 525bb7b659 | 246710476966194 | 247150113275636 | 247704136203892 | ok | match | PASS | OK |
| 52abf84a0c | 1605773820147507 | 1617717848907654 | 1933421698075122 | ok | match | PASS | OK |
| 719f76d24f | 937411362795270 | 940603203580178 | 985724551960378 | ok | match | PASS | OK |
| 8fb439367e | 2040820415489524 | 2047186186893526 | 8412990598493466 | ok | match | PASS | OK |
| a14e900d27 | 382943724804575 | 383767157932528 | 384590591060481 | ok | match | PASS | OK |
| af8c165964 | 1483790936814584 | 1497973685335542 | 1497973685335542 | ok | match | PASS | OK |
| b136c5b771 | 3104456106110096 | 3144137760578690 | 12522730322858662 | ok | match | PASS | OK |
| b772801028 | 1142754472930336 | 1144513018168104 | 1144513018168104 | ok | match | PASS | OK |
| df6db306ef | 3127014509130243 | 3164173709717367 | 3164173709717367 | ok | match | PASS | OK |
| ebbfbaaa32 | 648849727117521 | 652388698602009 | 660351384442107 | ok | match | PASS | OK |
| fcb898bbb6 | 937792952450397 | 942400513568016 | 949478456536992 | ok | match | PASS | OK |

On all 15 rows verify.py's hard count, soft count, 0 broken and cost are identical to my checker's.

The table in CLAIM.md (best_known_cost, best public, ours, difference, %) matches rows.csv on all 15 rows.

## Integrity
- `sha256sum -c SHA256SUMS`: all 98 listed files OK.
- Every file in claim/ apart from SHA256SUMS is listed, and none is missing.
- The object_sha256 and instance_sha256 columns of rows.csv equal the SHA256SUMS entries.
- PREREG.md matches PREREG.sha256.
- Determinism: a repeat run of my checker on 525bb7b659 gave the same cost. The two independent checkers agree on every row.

## Corruption tests (my checker)
I built these objects myself in panel/work-reproduce/corrupt/, for 525bb7b659 (new format) and ebbfbaaa32 (old format).

My checker REJECTED all of them:
- a flip of the only true literal of a hard clause: 1 and 37 hard violations;
- a dropped last variable;
- a duplicated variable;
- a duplicated variable with the opposite sign;
- an extra variable n+1;
- a bad token.

Single flips of each of 12 variables of 525bb7b659 were all rejected as infeasible. One of them would have lowered the cost to 246270840656752 and was still rejected.

Instance corruption, by adding 1 to the weight of one falsified soft clause:
- my checker's cost becomes 246710476966195, which is not equal to `ours`, so the row fails;
- gbdc.wcnfhash changes to b51179f8...

Adding 1 to the first soft weight (a satisfied clause) also changes the hash (bbdbdffc...).

verify.py also FAILED each of breakhard, dropvar, dupvar and extravar, and an expected cost off by one.

## Notes (none changes the verdict)
- verify.py does not check the old-format header clause count or reject zero weights; my checker did, and all 15 files pass those checks.
- verify.py's MUST_BE_BELOW argument is best_known_cost. I checked the stricter `ours` < public_best separately, and it holds on every row.
- Outside my role: whether `public_best` really is the lowest public cost, and the dropped 16th instance 259e7a54b9.

## Verdict
All 15 rows reproduce exactly: each assignment is feasible, its cost equals `ours`, and ours < public_best <= best_known_cost. The meta.db fields, GBD hashes and checksums all match, and the authors' checker agrees with mine. No row fails.

pass: true
