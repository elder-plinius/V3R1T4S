# NOVELTY verdict: constant-weight-codes, cell A(23,6,11)
context: fresh reviewer (new subagent context started for the NOVELTY role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-01T03:39:35Z

## Claim under review

A(23,6,11) >= 3647, object object/A-23-6-11-3647words.txt. `shasum -a 256` of the object: `f003e26b49fb63c67eb305b0d47c996b5a8ef5a8271455160232e60b51de89aa` (matches the claim). My own check, written from the definition before I opened anything under verify-it-yourself/ (I never opened that folder): 3647 words, all of length 23 over {0,1}, weight 11, distinct, minimum pairwise distance 6 (output: `words 3647 min distance 6`).

## 1. Brouwer's live table

One plain curl request, started 2026-12-01T03:35:45Z (`date -u`).

| item | value |
|---|---|
| HTTP status | 200 |
| Date | Tue, 01 Dec 2026 03:35:46 GMT |
| Last-Modified | Mon, 30 Nov 2026 16:59:23 GMT |
| ETag | "1feb5-6618154ef9d4e" |
| Content-Length | 130741 (file on disk 130741 bytes) |
| sha256 | eec97e7cc0cbdca4359f3cd4a1ff7134e5b1db053826167b2622ecb3fdfcb4ef |

This is byte-identical (same sha256) to the page the claimant recorded in the-record-we-beat/RECORD.md.

Cell, section "Bounds on A(n,6,w)", row n = 23, line 1036 of the page:

```
<td><a href="cwc/d6/a23.6.11.3646H">3646</a><sup>Mi</sup>-7953</td>
```

Lower bound 3646 (label Mi), upper bound 7953. The table lists w <= n/2 only, so the mirror cell A(23,6,12) is not printed separately; by complement it equals this cell.

Notes on the page naming this cell:
- "Lost codes" section: "[L] ... also showed A(23,6,11) ≥ 3539 ... Polishing the former removed one more by proving A(23,6,11) ≥ 3588."
- Reference L (Lysenstøen, arXiv:2607.19550): "After polishing, these became A(23,6,10) ≥ 2992, A(23,6,11) ≥ 3588, ...".
- Reference Mi (label of the lower bound): Moshe Milshtein, Cryptography and Communications 15 (2023) 443-453 (A(17,4,5) ≥ 444); emails 2026-10-23, 2026-10-31, and "Email 2026-11-19 with five more codes with d=6, n=21,22". The 3646 entry carries this label.

No value on the page for this cell is larger than 3646.

## 2. Published papers

- Echols, arXiv:2608.13906 (v1 only, 14 Aug 2026). I read the TeX source (Tables 1 and 2). The only n = 22-24, d = 6 row is (22,6,8) 1144 -> 1145. No (23,6,11) or (23,6,12) row. The code repository it names (github.com/williamechols/cwc-seeded-tabu-search, tree via GitHub API, HTTP 200, 140 paths, not truncated) has no file for n = 23; its only n = 22-24 files are 22_6_8_1145 and 24_10_8_39.
- Lysenstøen, arXiv:2607.19550 (v1 only, 21 Jul 2026). Abstract and HTML: A(23,6,11) ≥ 3539 (ancillary file a23.6.11.3539.txt); the table notes the polished value 3588. The repository it names (github.com/Chrislysen/solon) answered HTTP 404 to the GitHub API tree request; I did not retry. Both published values (3539, 3588) are below 3646 and are already superseded in the table, so this does not affect the comparison.
- arXiv search "constant weight codes" and "constant-weight code", sorted newest first (both returned the same list). Candidates with lower-bound values were checked in their TeX sources:
  - arXiv:2611.24958 (Iskandar, 10 Nov 2026, thirteen codes): no (23,6,11); n = 23 appears only in a citation of Lysenstøen.
  - arXiv:2610.24025 (prescribed-automorphism search, 16 Oct 2026): cells at n = 27-29 only; n = 23 appears only for an A(23,6,10) search remark and a citation.
  - arXiv:2603.00174 (Rosin, 26 Feb 2026): 24 improved cells; no (23,6,11) (its n = 23 rows are (23,8,9), (23,8,10)).
  - arXiv:2611.03682 and arXiv:2609.35051 (kissing numbers, weight-8 / d = 8 codes) and arXiv:2610.10973 (asymptotic G-invariant packings): no values for this cell (abstracts).
- Papers citing Echols (Semantic Scholar API, HTTP 200): 2611.24958, 2611.03682, 2610.24025, 2609.35051, all covered above.

Largest published value found for this cell: 3646 (the table itself).

## 3. V3R1T4S repository

- TROPHY_CASE.md on main (raw, HTTP 200, 31306 bytes, sha256 83af764f5a6551a5a27bbb135324931659bda04e60b66a2c0e711b991b356113): no A(23, ...) entry.
- known-knowns/bigger-codes/INDEX.csv on main (raw, HTTP 200, 7579 bytes, sha256 e7ed745ea3299877231732acb040b97d5e7953c04ef7a76f228856d3b92e2ff7): no row with n in 22-24 and d = 6.
- Pull requests: the unauthenticated GitHub REST pulls list answered HTTP 403 (rate limit, `x-ratelimit-remaining: 0`); I stopped for that URL. I then used GitHub pull-request search (read-only):
  - `"23,6,11"`: 1 hit, PR 393 (closed, bank freshness update), which only quotes the live table value 3588 from October; not a claim.
  - `"23,6,12"`, `"A(23,6"`, `3646`: 0 hits.
  - all PRs with "constant-weight-codes" in the title: 53 results, none for A(23,6,11) or A(23,6,12).
  - the most recent 100 PRs (list, all states, numbers 1201-1307): none for this cell.

No existing or pending claim on this cell in that repository.

## 4. Derived codes from neighbouring hosted codes

Each file downloaded once (all HTTP 200). Each was verified (weights, distinctness, all pairwise distances >= 6) by my own script (my scratch folder, derive.py); the distance check was confirmed to reject a planted distance-2 pair.

| hosted file | sha256 (prefix) | size, valid | operation | words for A(23,6,11) |
|---|---|---|---|---|
| a23.6.11.3646H | f73cb219d703 | 3646, valid | the cell's own code | 3646 |
| a22.6.11.2668H | 06e907ff7333 | 2668, valid | append a 0 column | 2668 |
| a22.6.10.2188H | 3bd4d0b98474 | 2188, valid | append a 1 column | 2188 |
| a24.6.12.5625H | 1c3510d038df | 5625, valid | keep words with 1 at the best coordinate (coord 0) | 3532 |
| a24.6.12.5625H | (same) | | keep words with 0 at the best coordinate (coord 1), then complement | 3339 |
| i24.11a (orbit file, expands to 5376 words, valid) | d4f35876a3fa | 5376, valid | keep words with 0 at the best coordinate | 2912 |

The orbit file was expanded under both bit orders; only one gives 5376 words with distance 6 (the other gives 7056 words that fail the distance check), and that one was used. Complements of the (22,6,12) and (24,6,13) mirrors give the same counts as the rows above. Largest derived value: 3532 from shortening, below the table's 3646 and below M = 3647.

## Problems found

none affecting the verdict. Two requests did not succeed and were not retried: the GitHub API tree of the Lysenstøen repository (404; the paper and the table give its values) and the unauthenticated GitHub REST pulls list (403 rate limit; covered by GitHub search and the authenticated PR list).

## Reasoning

M = 3647 is strictly greater than the live table lower bound 3646 (margin 1) and not above the upper bound 7953. No arXiv paper (Echols, Lysenstøen, or the newer 2026 papers and Echols citers) lists a value for this cell at or above 3646; the largest published value elsewhere is 3588. No claim for this cell exists in the V3R1T4S repository. The best code derivable from hosted neighbouring codes has 3532 words. So 3647 is new.

pass: true
