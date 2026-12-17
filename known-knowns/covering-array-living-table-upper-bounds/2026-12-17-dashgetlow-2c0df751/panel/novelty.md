# Novelty review of CA(339; 3, 37, 5)

context: fresh subagent with claim only and public sources

novelty: PASS for the explicit upper bound at this cell

**CAN(3, 37, 5) ≤ 339.** This beats the best public witness located by four rows, the live step by five and the frozen step by 26. I accept the supplied evidence for this numerical result under the [criterion](../claim/criterion.json). I make no claim about optimality, a new general method, publication, or acceptance by the table maintainers.

## Manual check of the frozen comparison

**Rule 5 resolved.** I visually inspected the [user's screenshot](../claim/colbourn.png), SHA-256 `e9fa3a5b10dfb3a3d2b909d649e3808939e285124978881d134c829ec2a3260c`, supplied directly in response to the manual check of [Grömping's table](https://github.com/ugroempi/CAs/blob/main/ColbournTables.md) following an earlier 503. See [receipt](../claim/manual-source.md). I made no new network requests, including to the blocked or restricted sources.

The image labels strength 3, alphabet 5 and CAs 0.25-1. At width 37, the **Colbourn eCAN is 365** from SCPHF simulated annealing (TJ-IM). The adjacent package bestN is 350. The 37 row is marked extra. The preceding actual Colbourn row at width 36 gives 349 and cannot cover 37 columns. The next actual Colbourn row at width 52 gives 365, and width 55 gives 373.

The image contains no URL or snapshot date and ends at 55. I attribute the identification to the manual exchange and the data match. The user did not attest to unseen widths. I used the entire independently fetched CSV for that part. It is byte-identical to [the copy in the claim](../claim/ca_table.csv). Filtering t=3, v=5, snapshot_id=colbourn-2024-11-ug yielded 139 distinct widths from 6 to 10,000, all CITED S1 and nondecreasing in size. All 12 visible eCAN values matched the computed staircase, including the three extra widths. Of the 132 historical rows at width at least 37 the minimum is 365 at 52. Of the 130 beyond the image, the minimum is 404 at 82. This supplies both direct human evidence for the requested cell and a full check for any better wider historical entry.

Reproduce the historical comparison from the manual review directory containing claim/ and panel/ with Python.

```python
import csv
with open("claim/ca_table.csv") as f:
    steps = sorted((int(r["k"]), int(r["N"])) for r in csv.DictReader(f)
                   if (r["t"], r["v"], r["snapshot_id"]) == ("3", "5", "colbourn-2024-11-ug"))
seen = [(6,125),(7,170),(10,185),(12,225),(24,245),(31,249),
        (32,349),(36,349),(37,365),(48,365),(52,365),(55,373)]
assert all(min(n for w,n in steps if w >= k) == v for k,v in seen)
for k in (37,56):
    eligible = [(n,w) for w,n in steps if w >= k]
    print(len(eligible), min(eligible))
```

## Measurement

During this adjudication I made one plain public GET of [https://raw.githubusercontent.com/chrispbsmolen/ca-tools/main/table/ca_table.csv](https://raw.githubusercontent.com/chrispbsmolen/ca-tools/main/table/ca_table.csv), HTTP 200, 2026-12-17T22:48:01Z by [response headers](../../2026-12-18-ca339-adjudication/panel/novelty.headers). The [6,205,437-byte CSV](../../2026-12-18-ca339-adjudication/panel/novelty-live.csv) has SHA-256 `39f8ed7192f24e6625a31fdd064910e7748e2bc2f91a90f4325290117ee5cc62`. Minimum over CITED or VERIFIED at strength 3, alphabet 5 and width at least 37 was **344** at width 37, LaVerdi. The live CSV credits [the search repository](https://github.com/alexanderlvdi/covering-array-search) at 8680c30. Its GitHub releases endpoint returned 404, so I cannot verify its release history.

| Width | Live step minimum |
|---|---:|
|31|249|
|32|290|
|33|319|
|34–36|325|
|37|344|
|38–44|361|
|45–52|365|
|56, 62|373|

The live November 2024 snapshot rows alone give 365 at width 52. [Bergeron's supplied CSV](../claim/bergeron-current.csv) from [the RMS extension](https://github.com/MichelBacon/covering-arrays-rms-extension/blob/main/improvements.csv) gives 350 at 37 and also reports the old 365. These corroborate the manual check. None of the 40 [Numaro records](https://github.com/numaro-tech/numaro-results/blob/18629f19e605792b3cdd92a04b97040e150b8054/covering-arrays-colbourn/beats.json) qualifies. The smallest qualifying [derived entry](../claim/derived.csv) is 1425.

**Closest competitor** — [Go Check Yourself](https://gocheckyourself.org/audits/covering-arrays-2026/) lists [343 rows](https://gocheckyourself.org/data/files/covering-arrays-2026/CA_343_3_37_5.txt), dated 2026-12-15 02:43:49Z, crediting LaVerdi's source. The supplied copy matches the displayed digest prefix. I checked the candidate and all three same-width predecessors independently. Every one covers all 125 ordered triples on every one of 7,770 column triples. Candidate SHA-256 `2c0df7519abe239845a9327d32334f66e219bf43fd5c9c4a7a9219e576cd5f51`.

## Can a simple edit explain the witness?

The original independent checker and its receipts remain in the earlier adjudication directory. See [code](../../2026-12-18-ca339-adjudication/panel/novelty.py) and [actual results](../../2026-12-18-ca339-adjudication/panel/novelty-results.txt). Every row of the 343, 344 and 350 arrays is the sole witness for at least 35, 14 and 2 interactions respectively. None permits even one direct row deletion.

For each column pair I sorted its 25 tuple multiplicities descending. At each rank I sorted those counts descending across all pairs. Deleting rows can only lower order statistics. Deleting columns can only lower each surviving rank compared with the corresponding largest entries before deletion. Symbol permutations, row and column order leave these statistics invariant. One changed cell can raise at most one unit per affected pair in total after sorting, since moving a count transfers one unit and sorting cannot increase positive discrepancy. Thus total positive target excess divided by 36, rounded up, lower-bounds changed cells even after arbitrary restriction and relabelling.

| Starting array | Lower bound on cell changes after deletions |
|---|---:|
|343 × 37|55|
|344 × 37|35|
|350 × 37|50|
|361 × 44|473|
|373 × 56|411|
|373 × 62, developed from the supplied CPHF|411|
|385 × 62|106|

The [325 × 36 Bergeron array](https://github.com/MichelBacon/covering-arrays-rms-extension/blob/main/arrays/CA_325_3_36_5.txt) matches its live digest. Reversing the test requires at least 61 edits to recover it from 339 by restriction, excluding mere extension. The supplied generator credits Raaphorst, Moura and Stevens and Bergeron. Its 121 + 123 projective rows and 75 + 20 repair rows modify both projective blocks and the supplement. Bergeron's stated six-copy formula gives 350. A three-row standard or Sherwood CPHF directly costs 373 or 365. The tests exclude direct propagation by those formulas and the tested restrictions plus symmetries. I also checked whether the candidate could be a small local edit of these arrays.

### Additional edit tests

For each target column pair, take its 25 sorted counts and compare with each possible pair in a source array. Sum positive target excesses over the 25 ranks, then take the minimum over source pairs. This is a necessary number of changed cells within those two columns even allowing arbitrary deletions and symmetries. For disjoint target pairs the costs add. Using descending cost with lexicographic ties and greedily keeping disjoint positive-cost pairs gives the following stronger bounds.

| Source | Cells requiring change at minimum | Distinct columns requiring change at minimum |
|---|---:|---:|
|343 × 37|85|10|
|344 × 37|58|9|
|350 × 37|130|11|
|361 × 44|484|10|
|373 × 56|484|10|
|385 × 62|207|15|

For 343, zero-based pairs (6,7), (8,12), (9,25), (10,26) each cost 13. Pairs (i,i+31) for i=0 through 5 cost 3, 3, 3, 6, 9 and 9. Even permitting each pair to select independently from any of these six source arrays leaves a deficit of 54 cells across at least seven columns under this pair model.

The [generator](../claim/rebuild339.py) uses six schedules, separate symbol maps on the two projective blocks and a coordinated change across 14 supplement rows. I tested the role of this change by replacing entries in columns 7, 12, 25 and 26 by column 6 in rows 244 through 338, all zero-based, restoring a constant middle segment. This changes 56 entries and leaves 265 incomplete column triples with one missing tuple each. Thus the repair is substantive. The credited construction outperforms both the ordinary extension and the documented post-optimizations. I found no trivial derivation of the supplied witness. These tests do not exclude arbitrary future optimization, unrestricted recombination or a different witness. There is no exhaustive record of how the schedules were discovered. My judgment concerns the independently checked artifact and the known comparators only.

Reproduce these additional checks in the same directory.

```python
from collections import Counter
from itertools import combinations
def rows(name):
    with open("claim/" + name + ".txt") as f:
        return [list(map(int, r.split())) for r in f]
def pairs(a):
    columns = list(zip(*a))
    return {(i,j): tuple(sorted(Counter(zip(columns[i],columns[j])).values(), reverse=True))
            for i,j in combinations(range(len(columns)),2)}
a = rows("array")
target = pairs(a)
pool = set()
for name in ("gcy343","laverdi344","CA_350_3_37_5","CA_361_3_44_5",
             "CA_373_3_56_5","CA_385_3_62_5","pool"):
    sources = pool if name == "pool" else set(pairs(rows(name)).values())
    pool.update(sources)
    cost = {t:min(sum(max(0,y-x) for x,y in zip(s,t)) for s in sources)
            for t in set(target.values())}
    used, total = set(), 0
    for pair in sorted(target, key=lambda ij: (-cost[target[ij]],ij)):
        d = cost[target[pair]]
        if d and used.isdisjoint(pair):
            total += d
            used.update(pair)
    print(name, total, len(used)//2)
changes = 0
for r in a[244:]:
    for j in (7,12,25,26):
        changes += r[j] != r[6]
        r[j] = r[6]
loss = [125-len(set(zip(*t))) for t in combinations(zip(*a),3)]
assert (changes,sum(loss),sum(d>0 for d in loss)) == (56,265,265)
```

## Prior-art search

I searched the period 2024-12-18 through 2026-12-17 UTC, also including earlier criterion references. Web and arXiv searches used the exact cell, strength-three covering arrays, CPHF, orthogoval planes, upper bounds, Bergeron and Smolen. [The R manual](https://cran.rstudio.com/web/packages/CAs/CAs.pdf#page=127) gives 350. [Torres-Jimenez and Izquierdo-Marquez](https://www.mdpi.com/2227-7390/12/12/1908) study order seven. [Shokri, Moura and Stevens](https://arxiv.org/abs/2510.13122) concern strength four. [Bai's two-row construction](https://www.alphaxiv.org/abs/2610.singer-cycles-covering-perfect-hash-families) targets strengths four through six. I found no qualifying lower figure in these searches, [IRSI](https://irsi.ai/tables.html) or [Quantavane](https://quantavane.com/results/covering-arrays/).

I searched GitHub public repositories updated during the period, exact filenames CA_339_3_37_5 and CA_343_3_37_5, and [ca-tools PRs](https://github.com/chrispbsmolen/ca-tools/pulls?q=is%3Apr+%223%2C37%2C5%22) in both states using the cell, RMS and 37 with 5. I inspected [release metadata](../../2026-12-18-ca339-adjudication/panel/novelty-releases.json) including ca-tools through table-2026.11.14 and tns-research through v1.10. This was a metadata and indexed-code search, not exhaustive enumeration of release archives.

[V3R1T4S TROPHY_CASE](https://github.com/elder-plinius/V3R1T4S/blob/main/TROPHY_CASE.md) blob 18b731d7d4bf99efd323d48740284daccb8501b0 and [known-knowns](https://github.com/elder-plinius/V3R1T4S/tree/main/known-knowns) showed no matching entry. Code search for covering-array returned only known-unknowns. Searches for the exact bank ID returned zero [open](https://github.com/elder-plinius/V3R1T4S/pulls?q=is%3Apr+is%3Aopen+%22covering-array-living-table-upper-bounds%22) and zero [closed](https://github.com/elder-plinius/V3R1T4S/pulls?q=is%3Apr+is%3Aclosed+%22covering-array-living-table-upper-bounds%22) PRs. The broader covering query returned 27 open and 25 closed results with no target match. Index coverage and inaccessible sources limit the negative findings.

The [supplemental search notes](../claim/supplement/literature.json) also give the [Shokri–Moura formulas](https://doi.org/10.1002/jcd.21963), which evaluate at q=5 to 385 rows for 62 columns or 485 for 155. The [generalized Bush CPHF](https://arxiv.org/abs/2612.15106) parameters there require n at least 3 to reach 37 columns, hence at least five family rows, or 621 standard and 605 Sherwood rows by direct expansion. The notes list [NIST](https://math.nist.gov/coveringarrays/ipof/tables/table.3.5.html) at 539. These additional comparisons use the supplied notes, with arithmetic checked here.

pass: true
