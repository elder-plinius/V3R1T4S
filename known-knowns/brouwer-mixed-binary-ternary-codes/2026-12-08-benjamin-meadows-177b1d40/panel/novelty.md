# NOVELTY verdict: brouwer-mixed-binary-ternary-codes, cell N(3,11,7)
context: fresh reviewer (new subagent context started for the NOVELTY role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-08T16:08:31Z

## Claim under review

N(3,11,7) >= 109, object file object/N-3-11-7-109words.txt. Live table bound for the cell: 108-288.

## 1. Live table

One plain curl request, started at 2026-12-08T16:05:49Z (from `date -u`). Headers and body are saved in my scratch folder.

| item | value |
|---|---|
| URL | https://aeb.win.tue.nl/codes/23codes.html |
| HTTP status | 200 |
| Date | Tue, 08 Dec 2026 16:05:50 GMT |
| Last-Modified | Tue, 08 Dec 2026 13:14:42 GMT |
| ETag | "cb61-6621f2015b144" |
| Content-Length | 52065 (body on disk: 52065 bytes) |
| sha256 of body | 846761159fcca6e798ad80433cdccf757497382644f0513c2a53f4538e6af8e7 |

The sha256, Last-Modified, ETag and length match what the-record-we-beat/RECORD.md records for the claimant's fetch at 15:53:28Z, so the page has not changed since then.

Reading the cell: on this version of the page the d = 7 section has a single table. Its header row is `m\n` followed by columns 0 to 14. Row m = 3 holds the cells for n = 0..11: `1 1 1 1 2 3 4 7 16-18 30-48 57-112 108-288`. The cell at n = 11 is `<td>108-288</td>`: **lower bound 108, upper bound 288**, not coloured, with no HTML comment. A parser I wrote (derive.py in my scratch folder) reads it the same way: `cell N(3,11,7) = (108, 288, '108-288')`.

Notes on the page that name this cell, verbatim:
- "The bounds N(1,12,7) ≥ 108 and N(2,12,7) ≥ 162 and N(3,11,7) ≥ 108 follow from N(0,13,7) ≥ 162."
- "The bound N(0,13,7) ≥ 162 follows by explicit construction (18 cosets of <1011100011122,0100011122111>) due to spaik, 2011-06-11." (links to free1x2.com, start=692)

Introduction: N(m,n,d) is defined as the largest number of words with m binary and n ternary places at mutual distance at least d. The tables cover m > 0, n > 0, and m+n <= 14 after the "Additions" section. The page states the relations N(m+1,n,d) <= 2N(m,n,d) and N(m,n+1,d) <= 3N(m,n,d) for upper bounds. HTML comments elsewhere on the page also name the rules "N(b+2,t-1,d) >= N(b,t,d)", "2/3 of N(...)" and "via (u,u+v)". The only HTML comment inside the d = 7 notes is a commented-out older bound N(0,12,7) >= 54 (Kai Valinen, 2002), which is lower than the bound of 60 now listed. No comment or note mentions a value above 108 for this cell.

## 2. Derived bounds

These are computed by derive.py (my own script, run with `/opt/homebrew/bin/python3 -I`) from the lower bounds printed in the d = 7 and d = 8 tables of the saved page. Real output:

```
lengthening                      N(2,11,7)        source lb 77    -> N(3,11,7) >= 77
lengthening                      N(3,10,7)        source lb 57    -> N(3,11,7) >= 57
shortening                       N(4,11,7)/2      outside the page's tables
shortening                       N(3,12,7)/3      outside the page's tables
puncturing                       N(4,11,8)        outside the page's tables
puncturing                       N(3,12,8)        outside the page's tables
ternary place as two binary      N(1,12,7)        source lb 108   -> N(3,11,7) >= 108
binary place to ternary          N(4,10,7)        source lb 86    -> N(3,11,7) >= 86
restrict ternary to 2 symbols    2/3 N(2,12,7)    source lb 162   -> N(3,11,7) >= 108
largest derived lower bound: 108
table lower/upper: 108 288
```

The four cells reported as outside the tables (N(4,11,7), N(3,12,7), N(4,11,8), N(3,12,8)) all have m+n = 15, which is beyond the page's limit of m+n <= 14.

I also worked through some two-step routes by hand from the m+n = 14 cells, and none gives more than 108:
- N(1,13,7) >= 243 gives N(3,12,7) >= 243 (one ternary place written as two binary places), then shortening a ternary place gives 81.
- N(0,14,7) >= 243 restricted twice gives 108 for N(2,12,7), and a third restriction gives 72.
- N(1,13,8) >= 86 punctures to N(1,12,7) >= 86, so 86.
- N(2,12,8) >= 75 gives 75.

The page's upper-bound relations give N(3,11,7) <= 2 x 144 = 288 (from N(2,11,7) <= 144) and <= 3 x 112 = 336 (from N(3,10,7) <= 112). This matches the printed 288.

The largest lower bound I found, printed or derived, is 108. M = 109 is above it, and 109 <= 288.

## 3. Literature

- Forum post http://www.free1x2.com/foros/viewtopic.php?t=27028&start=692 (the only post linked from the notes on this cell): one curl request returned no HTTP status (`000`, curl exit 28) after 30 seconds. I did not retry, so I could not read the post. The page records what it contains: N(0,13,7) >= 162. That bound, through the relations above, gives exactly 108 for this cell.
- arXiv API (export.arxiv.org, https, sorted by submission date, newest first):
  - "mixed binary/ternary": 4 hits. The only coding paper among them is arXiv:1606.06930 (Litjens, semidefinite upper bounds, 2016).
  - "football pool": 2 hits. arXiv:2504.01932 is about covering codes, and arXiv:2210.00531 is from 2022. Neither concerns packing bounds.
  - "quiniela": 0 hits.
  - "mixed binary ternary codes": 1 hit (arXiv:1606.06930).
  - "mixed alphabet" codes: 15 hits, all about linear codes over rings, MDS or quantum codes. None gives a mixed binary/ternary packing bound.
  - Three further API queries (title "ternary codes", "mixed codes" with binary and ternary, author Naszvadi) answered HTTP 429. I stopped those queries and did not retry them.
- arXiv web search (arxiv.org/search, sorted by announcement date, newest first, one request each, HTTP 200):
  - "mixed binary ternary codes": the only relevant result is again arXiv:1606.06930.
  - "football pool": the relevant results are arXiv:2504.01932 (covering, v2 June 2026) and arXiv:2210.00531.
  - "quiniela": no results.
  - "binary/ternary codes": 50 results back to 2023, among them 2025 and 2026 papers on LCD, MDS, self-orthogonal and completely regular codes. None is about mixed binary/ternary packing codes or the cell N(3,11,7).
- arXiv:2310.01883 (Naszvadi and Koniorczyk), abstract page and HTML full text, HTTP 200 for both. The paper is about MILP upper bounds for mixed Hamming packings. Its improvements are for d = 3 cells such as N(7,1,3) and N(4,3,3), and the page cites it, in an HTML comment, only for d = 3 upper bounds. The full text contains no N(3,11,...) entry and gives no lower bound for this cell.
- The page names no other recent preprint.

None of these sources gives a value above 108 for N(3,11,7).

## 4. Target repository (V3R1T4S)

- TROPHY_CASE.md on main (raw.githubusercontent.com): HTTP 200, 31306 bytes, sha256 83af764f5a6551a5a27bbb135324931659bda04e60b66a2c0e711b991b356113. It contains no "23codes", "ternary" or "N(3,11" (grep found no matches).
- known-knowns/brouwer-mixed-binary-ternary-codes/ on main (GitHub contents API): HTTP 404 Not Found. The listing of known-knowns/ (HTTP 200) has no directory for this target.
- GitHub search over the repository's pull requests (open and closed, HTTP 200 each):
  - "N(3,11,7)": 0 results.
  - "brouwer-mixed": 6 results. The open claims on this target are #1367 N(4,10,7) >= 89, #1366 N(10,4,5) >= 244, #1365 N(5,9,7) >= 78 and #1312 N(3,11,3) >= 40824. The other two are #1202 (a different target) and #393 (bank values).
  - "23codes": 4 results, the same four open claims.

No pull request claims N(3,11,7). The pending claims on neighbouring cells, if accepted, would give at most N(3,11,7) >= 89 (from N(4,10,7) >= 89, by replacing a binary place with a ternary place) or >= 78 (from N(5,9,7) >= 78, in two such steps). Both are below 109.

## Object sanity check (my own, written before and without reading verify-it-yourself/)

I wrote mycheck.py in my scratch folder from the definition. It checks words of length 14, binary alphabet in the first 3 places and ternary in the last 11, that all words are distinct, and the Hamming distance of every pair. Real output:

```
177b1d40d6a0ab8eaa854c014ed592e3e0e10608dcc00029102a750c9f9bc3b6  object/N-3-11-7-109words.txt
M = 109
pairs = 5886
distance distribution = {7: 1412, 8: 1311, 9: 1160, 10: 943, 11: 666, 12: 265, 13: 108, 14: 21}
min distance = 7
```

I did not open the claimant's checker. It was not needed for this role.

## Problems found

None that affect novelty. Limits of this review:
- The linked forum post could not be read (it timed out). Its value is recorded on the live page.
- Three arXiv API queries were refused with 429. The arXiv web search covered the same terms, and the Naszvadi and Koniorczyk paper was opened directly.
- The journal search went only as far as the sources the page cites and arXiv.

## Reasoning

- The live table, unchanged since the claimant's fetch, gives 108-288 for N(3,11,7).
- Every one-step relation from the printed neighbouring cells gives at most 108. Three of them reach exactly 108: from N(1,12,7), from 2/3 of N(2,12,7), and from the page's own note.
- No arXiv source from 2025 or 2026, no source the page names, and no claim in the target repository gives a value of 109 or more.
- M = 109 is strictly above all of these values and below the upper bound of 288.

pass: true
