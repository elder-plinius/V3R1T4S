# NOVELTY verdict: brouwer-mixed-binary-ternary-codes, cell N(4,10,7)
context: fresh reviewer (new subagent context started for the NOVELTY role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-08T18:58:03Z

## Claim under review

N(4,10,7) >= 108, object object/N-4-10-7-108words.txt. `shasum -a 256` of the object: `5bced371de9179b93be1883fc09b644d4bee06b62ef364238aff359719367916` (matches the claim).

Before reading verify-it-yourself/ I wrote my own stdlib check from the definition (length 14, first 4 places in {0,1}, last 10 in {0,1,2}, distinct, all pairwise Hamming distances) and ran it with Python 3.15.2 on this machine. Output:

```
M = 108 pairs = 5778 min distance = 7 distribution {7: 1890, 8: 1458, 9: 108, 10: 1080, 11: 1134, 13: 108}
```

So M = 108. Everything below compares 108 with published and derived values. No rebuild was run; it is outside this role, and no Linux machine was used.

## 1. Live table

One curl request, started at 2026-12-08T18:55:02Z (`date -u`):

- HTTP status: 200
- Date: Tue, 08 Dec 2026 18:55:02 GMT
- Last-Modified: Tue, 08 Dec 2026 13:14:42 GMT
- Content-Length: 52065 (body 52065 bytes)
- sha256 of the body: 846761159fcca6e798ad80433cdccf757497382644f0513c2a53f4538e6af8e7

This is byte-identical to the snapshot in the-record-we-beat/RECORD.md (same Last-Modified, length and sha256).

Reading the cell: the d = 7 section has one table with header row `m\n` then columns 0 to 14. Row m = 4 has 11 cells, n = 0..10: `1 1 1 2 2 3 6 14 24-36 48-96 86-224`. So N(4,10,7) is 86-224 on the live page: lower bound 86, upper bound 224. My parser (my scratch folder, derive.py) reads the same value: `cell N(4,10,7) = (86, 224)`.

Notes naming this cell (d = 7 notes):
- "The bound N(4,10,7) ≥ 84 follows by explicit construction due to spaik, 2012-04-17." (forum link start=807)
- "The bound N(4,10,7) ≥ 86 is due to" the claimant, 2026-11-22 (no link). This is the claimant's own earlier bound, and the present table value.

Introduction: N(m,n,d) is the maximum number of words with m binary and n ternary places at mutual distance >= d; the tables were extended from m+n <= 13 to m+n <= 14; upper bounds that follow from N(m+1,n,d) <= 2N(m,n,d) or N(m,n+1,d) <= 3N(m,n,d) are not referenced. An HTML comment in the d = 3 table states the relation N(b+2,t-1,d) >= N(b,t,d). HTML comments near the d = 7 table and notes: `<!--Pucho-->`, `<!--aeb-->`, and a commented-out note that N(0,12,7) >= 54 is due to Kai Valinen (superseded by 60). None mentions N(4,10,7). The d = 7 notes also state "The bounds N(1,12,7) ≥ 108 and N(2,12,7) ≥ 162 and N(3,11,7) ≥ 108 follow from N(0,13,7) ≥ 162."

## 2. Derived bounds (from the live page's lower bounds)

Output of my script derive.py (my scratch folder), run with `/opt/homebrew/bin/python3 -I`:

```
lengthening N(3,10,7)              cell N(3,10,7) = (57, 112) -> 57
lengthening N(4,9,7)               cell N(4,9,7) = (48, 96) -> 48
shortening N(5,10,7)/2             cell N(5,10,7): outside the page tables
shortening N(4,11,7)/3             cell N(4,11,7): outside the page tables
puncturing N(5,10,8)               cell N(5,10,8): outside the page tables
puncturing N(4,11,8)               cell N(4,11,8): outside the page tables
ternary->two binary N(2,11,7)      cell N(2,11,7) = (77, 144) -> 77
binary->ternary N(5,9,7)           cell N(5,9,7) = (73, 174) -> 73
2/3 restriction N(3,11,7)          cell N(3,11,7) = (108, 288) -> 72
largest derived lower bound: 77
```

The four shortening and puncturing neighbours have m+n = 15, which is beyond the tables' range m+n <= 14, so they give nothing. The page's own relation N(b+2,t-1,d) >= N(b,t,d) is the ternary-to-two-binary step already applied (N(2,11,7) = 77). Two-step chains through the page's stated sources give no more: N(0,13,7) = 162 gives N(2,12,7) >= 162, then 2/3 gives N(3,11,7) >= 108, then 2/3 gives N(4,10,7) >= 72. The largest derived value is 77 (from N(2,11,7), credited on the page to Oscar Sanchez). 108 > 77.

## 3. Literature

- Forum post linked from the N(4,10,7) note (free1x2.com, viewtopic t=27028 start=807), one curl request at 2026-12-08T18:55:44Z: no response; curl exit 28 (timeout after 30 s), status reported as `000`, 0 bytes. Not retried. The page records that post as giving 84, which is below 86 anyway. The present bound 86 and the derived maximum 77 (N(2,11,7)) have no linked posts.
- arXiv search "mixed binary ternary codes", sorted newest first: 10 results. The 2025-2026 ones (arXiv:2509.16989; arXiv:2604.11963; a May 2026 quant-ph paper on qutrit stabilizer states) are about other subjects and give nothing for N(4,10,7). The relevant older one is arXiv:1606.06930 (Litjens, semidefinite upper bounds), which the page already uses.
- arXiv search "football pool", newest first: 13 results. The 2025-2026 ones are a Serie A forecasting paper (Aug 2026), arXiv:2504.01932 (Gijswijt and Polak, semidefinite lower bounds for covering codes, revised June 2026) and arXiv:2502.13430. None gives a packing bound for N(4,10,7).
- arXiv search "quiniela": "Sorry, your query for all: quiniela produced no results."
- arXiv search "mixed Hamming packing": 2 results. (a) arXiv:2611.27637 (Naszvadi, Tukora, Kužel, Koniorczyk, submitted 2026-11-20), QUBO benchmark instances from mixed Hamming packings. I read its full text: the instances are small, it cites the page as accessed 2026-10-14, and nothing in it concerns N(4,10,7) or any m+n = 14, d = 7 cell. (b) arXiv:2310.01883 (Naszvadi and Koniorczyk, Oct 2023). I read its full text: improved upper bounds for d = 3 and d = 4 only (for example N(7,1;3) = 26, N(4,3;3) = 28). Nothing for N(4,10,7).
- The recent preprint the page names (Jiang Chang, "An upper bound for mixed binary/ternary codes with two binary coordinates and minimum distance 3", Nov. 2026): an arXiv search for "Jiang Chang mixed binary ternary" gave "Sorry, ... produced no results." By its title and the page's note, it gives d = 3 upper bounds only.

No source I opened gives a value for N(4,10,7) above 86.

## 4. Repository check (V3R1T4S, main branch and pull requests)

- TROPHY_CASE.md (raw.githubusercontent.com, main): HTTP 200, 31306 bytes. No row for mixed binary/ternary codes; a grep for "brouwer", "binary", "ternary" and "mixed" finds only constant-weight-code rows.
- known-knowns/brouwer-mixed-binary-ternary-codes/ on main (GitHub contents API): HTTP 404 "Not Found". No such folder on main.
- GitHub issue search, `"N(4,10,7)"` in the repository: total 1, #1367 open, created 2026-12-07, "N(4,10,7) >= 89 (table 86)". This is the claimant's earlier claim, smaller than 108, which the README says this claim replaces.
- GitHub issue search, `"brouwer-mixed"`: total 10, all open claims. On neighbouring cells: #1387 N(3,11,7) >= 109 (2/3 gives 73), #1365 N(5,9,7) >= 78 (binary-to-ternary gives 78), #1388 N(2,10,7) >= 38 (not a neighbour used by any step above). Even if these pending claims are counted, the largest derived value is 78 < 108.
- GitHub issue search, `"binary/ternary" OR "binary-ternary"`: total 12, the same 10 plus two unrelated closed items (#1202, A3(15,10); #663, covering codes).

No claim in the repository, merged or pending, gives N(4,10,7) >= 108 or more.

## Problems found

None that affect novelty. Two notes:
- The forum post for the old 84 bound timed out and could not be read. The page itself gives its value (84), and it is below the present bound, so this does not leave anything the criterion needs unverified.
- The table's present lower bound 86 is the claimant's own earlier result. The criterion compares with the table value, so this does not change the comparison.

## Reasoning

M = 108 is strictly greater than:
- the live lower bound 86, with the page fetched and read in this review and byte-identical to the claimant's snapshot;
- every one-step derived value from the page: 77 at most;
- every value in the literature sources I could open: none gives more than 86;
- every claim in the repository: at most 89 on this cell and 78 derived from pending neighbours.

108 <= 224, the live upper bound. The size is new.

pass: true
