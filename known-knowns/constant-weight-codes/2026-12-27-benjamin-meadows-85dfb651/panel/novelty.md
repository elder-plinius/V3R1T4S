# NOVELTY verdict: constant-weight-codes, cell A(19,4,7)
context: fresh reviewer (new subagent context started for the NOVELTY role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-27T19:44:52Z

## 1. Own checker (written before reading verify-it-yourself/)

scratch/mycheck.py (stdlib, all pairs, no sampling), run on pkg/object/A-19-4-7-3327words.txt:

```
sha256 85dfb651932b647b45e9a6155d8cee6536d33d7ab9d71e40b40ca88232d9e47d
words 3327 distinct 3327
pairs 5532801 min distance 4
```

Every word is 19 characters of 0/1 with weight 7 (asserted); one `#` header line. Matches the claimed sha256 in INDEX.csv.

Maximality (scratch, deterministic enumeration of all 50388 weight-7 words against the distance-<=2 neighbourhood of the code): `free weight-7 words (addable to object): 0`. The object is maximal; the package's "not checked" statement is accurate as a statement about the package.

## 2. Brouwer's table (one plain curl, default User-Agent)

```
fetch start 2026-12-27T19:36:37Z
HTTP/2 200
date: Sun, 27 Dec 2026 19:36:38 GMT
last-modified: Sun, 27 Dec 2026 17:55:02 GMT
etag: "20bae-663a141aa0b4f"
content-length: 134062
sha256 46334a0c8d9c17beb9a6aa587c0fefa4d794090b2bb1becccc5122ca12eeee71
```

Cell (line 648, row n=19 of the d=4 table): `<td><a href="cwc/d4/a19.4.7.3317H">3317</a><sup>Ata</sup></td>`
Label (line 239): `Ata: Yair Nik Atala Ríos, email 2026-12-27 with 12 new codes.`
Complement A(19,4,12): no `a19.4.12` link and no `19,4,12` text anywhere in the page (grep empty); the table lists w <= n/2 only. Page identical (Last-Modified, ETag, sha256) to the package's RECORD.md fetch of 18:28:40Z.

Recursive Johnson bound recomputed: J(19,7) = 3876 (= J(19,12)), matching the package.

Wayback CDX for Andw.html since 2026-12-20: one snapshot only (20261224025108), so the package's statements about the 26 Dec 11:51:43 and 23:50:51 table versions could not be checked against an archive. The hosted 3312H file's Last-Modified (Sat, 26 Dec 2026 18:24:00 GMT) is consistent with the 23:50:51 table listing it.

## 3. Public values at or above 3327

GitHub (read-only, 2026-12-27T19:37:27Z): `gh api search/issues` for "A(19,4,7)", "A(19,4,12)", "19,4,7", "19,4,12", "a19.4.7", "A(19;4;7)" each returned 0 (the tokenizer drops punctuation; sanity query "constant-weight" returned 166, `"A(19"` returned 140, none on this cell; "3327" 1 hit, #1084 apollo moonquakes; "3317" 0).
Full listing at 2026-12-27T19:37:48Z: `gh pr list --state all` 1554 PRs (max #1616), `gh issue list --state all` 60 issues; regex `A\(\s*19\s*[,;]\s*4\s*[,;]\s*(7|12)\s*\)|a19\.4\.(7|12)|19,\s*4,\s*(7|12)\b` over titles and bodies: 0 hits.
Main branch: TROPHY_CASE.md (100 lines) grep for `19[,;]4[,;](7|12)`: no match. Git tree of main (truncated=false) has 398 INDEX.csv files; each fetched and grepped: 0 hits.

arXiv (export.arxiv.org API over https, HTTP 200; plain http returned 301):
- id_list query returned all five: 2608.13906v1 (Echols, "seeded bit-swap tabu search"), 2607.19550v1 (Lysenstøen, A(23,6,10)/A(24,6,10)), 2610.24025v1, 2611.24958v1, 2612.10234v1.
- Searches `abs:"constant weight codes"` and `all:"constant-weight" AND all:"lower bounds"`, sorted by submission date, newest 15 each (latest 2612.37558, 2026-12-22): no newer paper on constant-weight lower bounds beyond the five above; abstracts mention only A(19,6,8) (2611.00173, an upper bound, other cell).
- Full PDFs (one fetch each, all HTTP 200) through pdftotext: Echols Table 1 has no row with d = 4 (only d = 6..14); 2611.24958 has d = 4 rows only for (16,4,7), (20,4,5), (25,4,6), (29/36/38/39/44/54/55/60/62,4,5); Lysenstøen, 2610.24025, 2612.10234 contain no A(19,4,7) or A(19,4,12) value.

No public value at or above 3327 found. Highest public value: 3317 (table).

## 4. Trivial derivations

Hosted A(20,4,8) code a20.4.8.8280H (HTTP 200, Last-Modified Sat, 26 Dec 2026 18:24:00 GMT, sha256 64675e5f9c89c2e8cf3db509dba8f7491917fbb17a4ce62c4781c408223e0a43) checks as 8280 distinct weight-8 words, distance 4. Words with a 1 at coordinate i, i = 0..19: 3312 at every coordinate (8280*8/20 = 3312), shortened code checks as an A(19,4,7) code of 3312. At coordinate 19 (counted from 0, last bit) the shortening is exactly Porto's hosted 3312 code (set equality). A(20,4,7) = 4218 (Por) and A(21,4,8) = 10767 (p) have no hosted code. Largest trivial derivation: 3312 < 3327.

## 5. Lineage

Hosted codes, hex read as 19-digit binary (MSB = character 0), fetched once each:
- a19.4.7.3312H: HTTP 200, 19160 bytes, sha256 821776afa9e624e2de08d620caae448c369b32c1ea15f0c2cc29ea2ad454050a; checks 3312 distinct, weight 7, distance 4.
- a19.4.7.3317H: HTTP 200, Last-Modified Sun, 27 Dec 2026 17:55:02 GMT, sha256 2e53b71c198b152be866865c7b54b1c07229a877b993bf4cc49c4ab61629e223; checks 3317 distinct, weight 7, distance 4.

```
overlap object & 3312: 3042
overlap object & 3317: 3038
overlap 3312 & 3317: 3264
overlap object & reversed 3312: 185   (bit-reversed reading, control)
```

All three lineage numbers in the package (3042, 3038, 3264) reproduce. The 3317 code's hosted Last-Modified equals the table version time 17:55:02 GMT, consistent with the package's statement that it was listed after the object's 13:57:08Z file time (that file time itself is not publicly checkable).

rr.cpp and cwlib.hpp in the package are byte-identical to the copies in PR #1568 at head a783cf02 (sha256 dcfb8fcc... and fb12f3d5... both sides). PR #1364 (DenysPiven, CLOSED, not merged) describes ruin and recreate; the package does not claim it was merged.

## 6. Credits and "Not claimed"

DOIs checked through Crossref: 10.1006/jcph.1999.6413 = "Record Breaking Optimization Results Using the Ruin and Recreate Principle", vol 159, pp 139-171; 10.1007/s10732-012-9196-4 = "Fast local search for the maximum independent set problem", vol 18, pp 525-547.

"Not claimed" checked line by line: no overstatement found (not optimal, cell scope, not a new method, descends from Porto's code, maximality not checked, not yet in the table: all true).

## Problems found

1. Credits omit two works the package compares against in its "Compared to" table: Echols (arXiv:2608.13906) and Lysenstøen (arXiv:2607.19550). Add to README.md Credits:
   `- Echols, New lower bounds for constant-weight codes via seeded bit-swap tabu search, arXiv:2608.13906, https://arxiv.org/abs/2608.13906 (compared against: Table 1 has no d = 4 row).`
   `- C. Lysenstøen, New lower bounds for binary constant-weight codes: A(23,6,10) >= 2979 and A(24,6,10) >= 4214, arXiv:2607.19550, https://arxiv.org/abs/2607.19550 (compared against: no value for this cell).`
2. Three credits have no link. Replace in README.md Credits:
   `Denys Piven, pull request #1364 of this repository:` -> `Denys Piven, pull request #1364 of this repository (https://github.com/elder-plinius/V3R1T4S/pull/1364):`
   `J. Comput. Phys. 159 (2000) 139-171:` -> `J. Comput. Phys. 159 (2000) 139-171, https://doi.org/10.1006/jcph.1999.6413:`
   `J. Heuristics 18 (2012):` -> `J. Heuristics 18 (2012) 525-547, https://doi.org/10.1007/s10732-012-9196-4:`
3. RECORD.md wording on the shortening understates what was found and implies coordinate 19 is special by size. Replace
   `gives at most 3312 words this way (coordinate 19).`
   with
   `gives exactly 3312 words at every one of its 20 coordinates (8280 x 8 / 20 = 3312); at coordinate 19 (counted from 0) the shortening is Porto's 3312-word code itself.`

None of these affects novelty.

## Reasoning

The object is a valid A(19,4,7) code of 3327 words (own all-pairs check). The table at 19:36:38 GMT still lists 3317 for the cell, no upper bound, and nothing for the complement cell. No PR, issue, TROPHY_CASE entry, INDEX.csv on main, or arXiv paper found gives 3327 or more for A(19,4,7) or A(19,4,12). The largest trivial derivation from hosted neighbouring codes is 3312. The lineage numbers reproduce, and the object's lower overlap with the 3317 code (3038) than with the 3312 start code (3042) is consistent with the 3317 code not being in its ancestry. The claimed value is new as of this check; the problems above are credit and wording fixes only.

pass: true
