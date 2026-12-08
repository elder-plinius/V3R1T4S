# NOVELTY verdict: brouwer-mixed-binary-ternary-codes, cell N(3,11,7)
context: fresh reviewer (new subagent context started for the NOVELTY role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-08T18:57:41Z

## Claim under review

N(3,11,7) >= 126, object object/N-3-11-7-126words.txt. M = 126.

My own check, written from the definition (standard-library Python, in my scratch folder) before and without reading anything in verify-it-yourself/ (I did not open the claimant's checker at all; it is outside the NOVELTY role):

```
shasum -a 256: 2c58b9a6ecf75c45ec21371ebc48b76e7620ee3c0ed45ffbc52bba0a3dc41d3b
words 126 distinct 126 alphabets_ok True pairs 7875 min_dist 7 dist [(7, 2313), (8, 1917), (9, 198), (10, 1764), (11, 1458), (12, 63), (13, 162)]
```

So M = 126 is the size of the object, and the hash matches the claim.

## 1. Live table

One plain curl request, fetched 2026-12-08T18:55:02Z (from `date -u` just before the request):

| item | value |
|---|---|
| URL | https://aeb.win.tue.nl/codes/23codes.html |
| HTTP status | 200 |
| Date | Tue, 08 Dec 2026 18:55:03 GMT |
| Last-Modified | Tue, 08 Dec 2026 13:14:42 GMT |
| ETag | "cb61-6621f2015b144" |
| Content-Length | 52065 (body 52065 bytes) |
| sha256 of body | 846761159fcca6e798ad80433cdccf757497382644f0513c2a53f4538e6af8e7 |

This is byte-identical (same sha256, same Last-Modified and ETag) to the page recorded in the-record-we-beat/RECORD.md.

Cell: section "d = 7" has one table, header row `m\n` with columns 0 to 14. Row 3 reads 1,1,1,1,2,3,4,7,16-18,30-48,57-112,108-288 for n = 0..11, so column 11 is `<td>108-288</td>`: lower bound 108, upper bound 288. My parser of the table gives the same: `N(3,11,7) cell: 108-288`.

Notes on the page naming this cell or its source bound:
- "The bounds N(1,12,7) ≥ 108 and N(2,12,7) ≥ 162 and N(3,11,7) ≥ 108 follow from N(0,13,7) ≥ 162."
- "The bound N(0,13,7) ≥ 162 follows by explicit construction (18 cosets of <1011100011122,0100011122111>) due to spaik, 2011-06-11." (forum link start=692)

No other note names N(3,11,7). The last d = 7 note is "The bound N(4,10,7) ≥ 86 is due to Ben Meadows, 2026-11-22." The only HTML comment in the d = 7 notes is a commented-out older bound N(0,12,7) ≥ 54 (Kai Valinen, 2002); the comments in the d = 7 table are `<!--Pucho-->` on N(10,4,7) and `<!--aeb-->` on N(12,2,7). None concerns this cell.

Introduction: the tables cover m > 0, n > 0 (m = 0 or n = 0 rows/columns come from the binary and ternary tables), with m + n ≤ 14 ("Values for m+n = 14 were added"). The only relations the introduction states are the upper-bound relations N(m+1,n,d) ≤ 2N(m,n,d) and N(m,n+1,d) ≤ 3N(m,n,d). Elsewhere, HTML comments name the lower-bound relations "N(b+2,t-1,d) >= N(b,t,d)", "2/3 of N(...)" and "via (u,u+v)" (the last in d = 4 only); the first two are among the steps computed below.

## 2. Derived bounds

From the printed lower bounds of the live page (my script parses the d = 7 and d = 8 tables):

```
lengthening                              N(2,11,7)  lb   77 -> 77
lengthening                              N(3,10,7)  lb   57 -> 57
shortening /2                            N(4,11,7)  outside the tables
shortening /3                            N(3,12,7)  outside the tables
puncturing                               N(4,11,8)  outside the tables
puncturing                               N(3,12,8)  outside the tables
ternary place -> two binary places       N(1,12,7)  lb  108 -> 108
binary place -> ternary place            N(4,10,7)  lb   86 -> 86
restrict ternary place to 2 symbols      N(2,12,7)  lb  162 -> 108
trivial d -> d+1 (same cell, d=8)        N(3,11,8)  lb   54 -> 54
largest derived: 108  table lb: 108  ub: 288
```

The four cells with m + n = 15 are outside the page's tables (which stop at m + n = 14). Two-step chains through the m + n ≤ 14 cells (for example N(1,13,7) ≥ 243 restricted twice, or N(0,13,7) ≥ 162 restricted then split, which is the page's own derivation) also give at most 108. Largest value found: 108 < 126.

## 3. Literature

- Forum post http://www.free1x2.com/foros/viewtopic.php?t=27028&start=692 (the construction of N(0,13,7) ≥ 162 from which this cell's bound follows): one curl request at 2026-12-08T18:55:25Z with a 60 s limit; no response (curl exit 28, timeout, status 000, 0 bytes). Not retried. Result: not read.
- arXiv searches, one request each, sorted newest first (fetched 2026-12-08T18:56:30Z and 18:56:47Z), all HTTP 200:
  - "mixed binary/ternary": hits 2604.11963 (quantum hardware), 2105.14697, 1606.06930 (Litjens, semidefinite upper bounds, 2018), 0808.1888. No 2025/2026 paper on these codes.
  - "football pool codes": 2504.01932 (semidefinite lower bounds for covering codes, revised June 2026; covering, not packing, so no bound for N), 2210.00531. Nothing for N(3,11,7).
  - "quiniela": no results.
  - "mixed binary ternary codes": 2605.05167, 2604.11963, 2509.16989 and older unrelated items, plus 1606.06930. Nothing for N(3,11,7).
  - "mixed Hamming packings": 2611.27637 and 2310.01883.
- arXiv:2310.01883 (Naszvadi and Koniorczyk, v1 only, October 2023), abstract read: improves upper bounds by MILP; the page names it only in an HTML comment under d = 3 for upper bounds N(7,1,3), N(4,3,3), N(6,2,3), N(3,4,3), N(2,5,3). No lower bound for N(3,11,7).
- arXiv:2611.27637 (Naszvadi, Tukora, Kužel, Koniorczyk, submitted 20 November 2026), abstract read: QUBO benchmark instances from mixed Hamming packing, 133 small instances with optima certified by MILP. The abstract states no new lower bound; certified optima are not plausible for this cell, whose page interval is 108-288. Only the abstract was read.
- One stray request to https://arxiv.org/a/search?x=1 was sent by a mistyped command line; its output was discarded and it plays no part in this review.

No source opened gives a value for N(3,11,7) above 108.

## 4. The V3R1T4S repository

One request each, 2026-12-08T18:57:00Z to 18:57:13Z:
- TROPHY_CASE.md on main (raw.githubusercontent.com): HTTP 200, 31306 bytes; no line mentions brouwer, mixed, ternary, 23codes or N(3,...).
- known-knowns/brouwer-mixed-binary-ternary-codes/ on main (GitHub contents API): HTTP 404; the known-knowns/ listing (HTTP 200, 92 entries) has no entry containing brouwer, mixed or ternary.
- GitHub issue search `"N(3,11,7)"` in the repository: 1 result, pull request #1387 (open, 2026-12-08) "N(3,11,7) >= 109 (table 108)". This is the claimant's own earlier, smaller claim, which README.md says this claim replaces. 109 < 126.
- GitHub search `"brouwer-mixed" is:pr` (open and closed): 10 results, all open; the only one on this cell is #1387. Search `23codes`: the same 10 pull requests. The pending claim N(4,10,7) >= 89 (#1367) would give N(3,11,7) >= 89 by replacing a binary place with a ternary place, still below 126.

No claim in the repository equals or exceeds 126 for this cell.

## Problems found

none that affect the verdict. Limitation: the forum post linked from the note timed out and was not read; it is the source of the N(0,13,7) ≥ 162 construction and is not a source the success criterion requires (the criterion asks for the live table and an arXiv/journal search). Journal coverage beyond arXiv was not searched separately; the page's own references (BHÖS 1998, Litjens 2018) give nothing above 108 here.

## Reasoning

M = 126 exceeds the live table's lower bound 108 by 18, exceeds every one-step derived value (largest 108), exceeds every value found on arXiv (none above 108) and every claim in the repository (largest 109, the claimant's own superseded pull request), and does not exceed the upper bound 288. The size is new as far as these sources show.

pass: true
