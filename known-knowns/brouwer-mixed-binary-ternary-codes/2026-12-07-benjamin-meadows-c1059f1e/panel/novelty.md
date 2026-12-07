# NOVELTY verdict: brouwer-mixed-binary-ternary-codes, cell N(4,10,7)
context: fresh reviewer (new subagent context started for the NOVELTY role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-07T20:55:50Z

## Claimed size M

I wrote my own check from the definition (word length 14, first 4 places in {0,1}, last 10 in {0,1,2}, distinct words, minimum pairwise Hamming distance over all pairs) before looking at anything in verify-it-yourself/, and I did not read the claimant's checker for this role. Output on object/N-4-10-7-89words.txt:

```
c1059f1e64583aa60391bd93af0a339cb085d88ffce4c6f22dbdbb894508fac2  object/N-4-10-7-89words.txt
M = 89 distinct = 89
min distance = 7
```

So M = 89, and the sha256 matches the one in the claim.

## 1. Live table

One plain curl request, started 2026-12-07T20:52:38Z:

```
HTTP/2 200
date: Mon, 07 Dec 2026 20:52:39 GMT
content-length: 51986
last-modified: Tue, 01 Dec 2026 17:15:54 GMT
sha256 c3cf993df260096b9e5babe9615460b6b58dbc8b82f66f24eaebe13a3518cdb1 (51986 bytes)
```

This is the same page as the claimant's snapshot in the-record-we-beat/RECORD.md (same Last-Modified, Content-Length and sha256).

Axes: in the d = 7 table the header cell is `m\n`, so rows are m (binary places) and columns are n (ternary places, headers 0 to 14). My parser printed row m = 4, columns n = 0 to 10: `['1', '1', '1', '2', '2', '3', '6', '14', '24-36', '48-96', '86-224']`. The cell N(4,10,7) reads **86-224**: lower bound 86, upper bound 224. The cell has no colour markup and no HTML comment.

Notes on the page that name this cell:
- "The bound N(4,10,7) ≥ 84 follows by explicit construction due to spaik, 2012-04-17." (forum link start=807)
- "The bound N(4,10,7) ≥ 86 is due to" the claimant, dated 2026-11-22 (no link).

No note or comment gives a value above 86. The only HTML comment in the d = 7 notes is an older note (N(0,12,7) ≥ 54, Kai Valinen, 2002), which the published N(0,12,7) ≥ 60 replaces. The cell comments in the d = 7 table are `<!--Pucho-->` on N(10,4,7) and `<!--aeb-->` on N(12,2,7).

Introduction: N(m,n,d) is the largest number of words with m binary and n ternary coordinates at mutual distance at least d. The tables cover m > 0, n > 0, m + n ≤ 14 (13 from the 1998 paper, plus the m + n = 14 diagonal added for the Quiniela). The relations the page states are the upper-bound relations N(m+1,n,d) ≤ 2N(m,n,d) and N(m,n+1,d) ≤ 3N(m,n,d). Its d = 3 cell comments also use `N(b+2,t-1,d) >= N(b,t,d)` and "2/3 of N(...)", which are the two relations named in the brief.

## 2. Derived bounds

The script in my scratch folder (derive.py, standard library, run with `-I`) parses the d = 7 and d = 8 tables of the saved page. Output:

```
lengthening from N(3,10,7): lower bound 57 -> 57
lengthening from N(4,9,7): lower bound 48 -> 48
shortening from N(5,10,7) /2: cell N(5,10,7) not in the page's tables (m+n=15)
shortening from N(4,11,7) /3: cell N(4,11,7) not in the page's tables (m+n=15)
puncturing from N(5,10,8): cell N(5,10,8) not in the page's tables (m+n=15)
puncturing from N(4,11,8): cell N(4,11,8) not in the page's tables (m+n=15)
N(m+2,n-1,d)>=N(m,n,d) from N(2,11,7): lower bound 77 -> 77
2/3 restriction from N(3,11,7): lower bound 108 -> 72
larger distance N(4,10,8) (N(m,n,d)>=N(m,n,d+1)): lower bound 42 -> 42
largest one-step derived value: 77
iterated closure value for N(4,10,7) over d=7/d=8 tables: 86
cells where closure exceeds printed lower bound: {}
```

The largest value one step gives is 77, from N(2,11,7) ≥ 77 via N(m+2,n-1,d) ≥ N(m,n,d). Applying all of these relations repeatedly over the d = 7 and d = 8 tables gives 86 for this cell, which is the printed lower bound, and raises no cell above its printed value. All four shortening and puncturing sources have m + n = 15, so they are outside the page's tables. M = 89 is above every derived value.

## 3. Literature

- Forum post linked from the N(4,10,7) ≥ 84 note (free1x2.com, topic 27028, start=807): one curl request at 2026-12-07T20:53:27Z ended with `curl: (28) Connection timed out after 30003 milliseconds` (HTTP code 000). Not retried. The page records that post as giving 84, which is below 86 anyway.
- Blog page for d = 7: the page links blog pages (quinielandia) only for d = 3 and d = 5. Nothing is linked for d = 7, so there was nothing to open.
- arXiv:2310.01883 (Naszvadi and Koniorczyk, "Reduction and efficient solution of MILP models of mixed Hamming packings yielding improved upper bounds"): abstract page HTTP 200, one version (v1, 3 Oct 2023). The full PDF (HTTP 200) is about upper bounds for small cells (it reports, for example, N(7,1;3) = 26 and N(4,3;3) = 28). Its text has no entry for N(4,10,7).
- arXiv API searches sorted by submission date, descending (all HTTP 200):
  - `all:"football pool"`: 2 results, 2504.01932 (2025, semidefinite lower bounds for covering codes, a covering problem rather than packing) and 2210.00531 (2022). Neither covers this packing cell.
  - `all:quiniela`: 0 results.
  - `abs:"mixed binary" AND abs:ternary AND abs:codes`: 1 result, unrelated (quantum hardware).
  - `all:mixed AND all:binary AND all:ternary AND all:codes`: 10 results. The only coding-theory hit is Litjens, "Semidefinite bounds for mixed binary/ternary codes" (2016, upper bounds, already in the table's purple entries). The 2025 and 2026 hits are unrelated (qutrit stabilizer states, quantum hardware, quantization).
  - `all:"mixed hamming"`: 4 results. Besides 2310.01883, the one relevant 2025-2026 paper is arXiv:2611.27637 (2026-11-20, Naszvadi, Tukora, Kužel, Koniorczyk, "Quadratic unconstrained binary optimization benchmark problems from mixed Hamming packings"). I opened its full HTML (HTTP 200). It builds benchmark instances with certified optima from small mixed Hamming packing cells and cites the table as accessed 2026-10-14. Its text has no "4,10" pattern, no "d = 7" and no new lower bounds.
- The page names no other recent preprint.

No source I opened gives N(4,10,7) ≥ 87 or more.

## 4. V3R1T4S repository

All requests returned HTTP 200 unless stated.
- TROPHY_CASE.md (raw, main): it has no entry for mixed binary/ternary codes, 23codes or N(4,10,7). Its Brouwer entries are for constant-weight codes.
- known-knowns/brouwer-mixed-binary-ternary-codes/ on main: the GitHub contents API answered **404**. The known-knowns/ listing on main has no folder for this target, so nothing for this cell is merged.
- Pull requests, all states: 14 pages of 100 through the API (page 15 empty), 1304 PRs numbered 1 to 1364. The only PR on this target is #1312 (open, not merged), "brouwer-mixed-binary-ternary-codes: N(3,11,3) >= 40824", which is a different cell. No PR title or body mentions N(4,10,7).
- GitHub issue search: `"N(4,10,7)"` gives total_count 0. `"brouwer-mixed"` gives total_count 1 (the same #1312).

So the repository has no existing or pending claim of 89 or more for this cell. The current table value of 86 is credited on the page to the claimant and also does not appear as a claim in the repository.

## Problems found

None that affect novelty. One limit: the forum post behind the older 84 bound timed out and was not retried. The page itself records it as 84, and the current printed bound of 86 supersedes it.

## Reasoning

M = 89 is greater than the live table's lower bound 86 (Last-Modified 2026-12-01, fetched today), greater than every value one standard step gives from neighbouring printed cells (largest 77) and than the iterated closure (86), greater than every value in the arXiv sources I found from 2023 to 2026, and greater than anything claimed in the V3R1T4S repository. It does not exceed the upper bound 224. The size is new.

pass: true
