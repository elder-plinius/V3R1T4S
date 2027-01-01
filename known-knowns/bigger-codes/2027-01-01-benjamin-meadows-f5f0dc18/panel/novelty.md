# NOVELTY verdict: constant-weight-codes, cell A(25,6,11)

context: fresh subagent started for the NOVELTY role only; saw only the claim sheet, the package and public pages
verdict_utc: Fri Jan  1 12:26:06 UTC 2027

## Table fetch

One plain request, `curl -sS -D <headers> -o <file> -w '%{http_code}'`, default User-Agent, no retry.

| item | value |
|---|---|
| URL | https://aeb.win.tue.nl/codes/Andw.html |
| request started (date -u) | Fri Jan  1 12:19:55 UTC 2027 |
| HTTP status | 200 |
| Date header | Fri, 01 Jan 2027 12:19:56 GMT |
| Last-Modified header | Tue, 29 Dec 2026 18:43:25 GMT |
| ETag header | "20dd9-663ca2a60bd9b" |
| Content-Length header | 134617 |
| sha256 of page | cef981d8ded2d2444e625c9f0a1cbc010db4782a8d43f75e1d7debe6ba07cd55 |

Same Last-Modified, ETag and sha256 as the package's the-record-we-beat/RECORD.md (fetched 5 minutes earlier).

Cell: section "Bounds on A(n,6,w)", row n = 25, 9th cell = column w = 11 (header row n\w, 4, 5, ..., 14), as in source:

```
<td><a href="cwc/d6/a25.6.11.8867H">8867</a><sup>Mea</sup>-24630</td>
```

Lower bound 8867 (label Mea), upper bound 24630. The table lists w <= n/2 only, so this single cell also covers the mirror A(25,6,14). Neighbouring cells on the same page: A(25,6,10) 6600, A(25,6,12) 9915, A(24,6,11) 5376, A(26,6,11) 13926, A(26,6,12) 15754.

Hosted code file, fetched once: https://aeb.win.tue.nl/codes/cwc/d6/a25.6.11.8867H at Fri Jan  1 12:20:07 UTC 2027, HTTP 200, Last-Modified Mon, 28 Dec 2026 08:17:39 GMT, sha256 7505f1ffa6509c4371baf8af9e1627a1e51295b4225e776fb3a0a7b6c4650708. As a set of 8867 words it is identical to the object of PR #1567 (measured).

## Repository claims (elder-plinius/V3R1T4S, read-only via gh, 2027-01-01 about 12:20 to 12:25 UTC)

Searched: PR search for "25,6,11", "25-6-11", "25,6,14", "8894", "8896", "8900", "8905"; `gh pr list --state all --search constant-weight-codes --limit 400` filtered to titles A(25,6,11|14); issue search "25,6,11"; TROPHY_CASE.md on main (commit f74d96a764569e8c1b6c59984784c593bca07cc4); known-knowns/constant-weight-codes/ (11 entries, none for this cell); the full tree of main for paths containing 25.6.11 / 25_6_11 / 25-6-11 / 25.6.14; releases (the repository has none).

| PR | value | state |
|---|---|---|
| #1624 | 8894 | open, draft (object sha256 5207e6d2..., downloaded) |
| #1612 | 8892 | closed, not merged (object sha256 2703d801..., downloaded) |
| #1567 | 8867 | open, draft (object sha256 a63cb391..., downloaded; equals the table's hosted code) |
| #1545 | 8847 | closed |
| #1371 | 8761 | closed |
| #567 | 8734 | closed |
| #437 | 8720 | closed |

TROPHY_CASE.md: A(25,6,11) >= 8718 (file known-knowns/bigger-codes/codes/A25_6_11_8718.txt, downloaded). No claim of 8895 or more on this cell or its mirror was found in the repository.

## Literature and web search

Tool: `seek search` (web), the arXiv API (one query: abstracts containing "constant-weight" or "constant weight code", newest 40, back to 2026-10-07), arXiv HTML of the named papers, `gh search code`, `gh search repos`.

- arXiv:2607.19550 (Lysenstoen): cells A(23,6,10), A(24,6,10) and, per the table note, polished A(23,6,10), A(23,6,11), A(24,6,8), ... No (25,6,11) value.
- arXiv:2608.13906 (Echols, 124 cells): the HTML table has no row with (n,d) = (25,6). No value for this cell.
- arXiv:2610.24025 (Dzoba): A(27..29,6,w) cells and A(24,6,12); not this cell.
- arXiv:2611.24958 (thirteen cyclic-orbit codes): abstract lists d=4 and A(29,6,5) cells; no sign of this cell. arXiv:2611.00173 is an upper bound for A(19,6,8). Nothing newer (through 2612.48149, 2026-12-30) mentions A(25,6,11) in its abstract.
- Cairn Commons claim C-264 (https://cairn-commons.com/claims/C-264), machine-checked 2026-12-28: A(25,6,11) >= 8863, seeded from the table's former 8847 code.
- DenysPiven/constant-weight-codes (repository tree, no releases): codes/d6 holds a25.6.11 files of 8734, 8761, 8867 and 8894 words; the 8894 entry is a copy of PR #1624. Its issue #53 (closed) reports a best of 8761.
- Musab-Banat/constant-weight-codes-records: A(25,6,11) >= 8818 (December 2026, against the old 8817).
- OMEGA record page (https://www.omegaprotocol.org/record/): lists the cell at 8867 as read 2026-12-29.
- Zenodo 10.5281/zenodo.23570164 (October 2026) and antoine-olivier/research results.csv: 8720 / 8733, superseded.
- ekrenzke/constant-weight-codes upper-bounds/25-6-11: an upper bound A(25,6,11) <= 24588, far above 8905 (no conflict).
- gh code search "A(25,6,11)" and "a25.6.11": otherwise only mirrors of Brouwer's page and the contributor's own repositories (packing-records holds the 8867 code).

Largest competing value found anywhere: 8894 (PR #1624, open draft, not in the table).

## Overlap measurements

All measured here, sets of words compared as integers (hex words of Brouwer's and the PR files read most significant bit first, bit 24 = coordinate 0; the package's 0/1 rows read character i = coordinate i). The object was loaded from pkg/object/A-25-6-11-8905words.txt (sha256 f5f0dc18d4403cd36770d6e7ca41b495edb0fb9dda6dd04636020aa39284d747).

| published code | words | shared with object | shared after coordinate reversal | object words not in it |
|---|---|---|---|---|
| table a25.6.11.8867H = PR #1567 | 8867 | 7638 | 22 | 1267 |
| PR #1612 | 8892 | 7627 | 27 | 1278 |
| PR #1624 | 8894 | 7627 | 29 | 1278 |
| TROPHY_CASE 8718 | 8718 | 26 | 0 | 8879 |

For comparison, PR #1624 shares 8310 of its words with the 8867 code; the object shares 7638, so it sits further from the common parent than the current best competitor does. The overlaps in the package's README (7638 with 8867, 7627 with 8894, 22 reversed) match these measurements.

Maximality (own script: marks every weight-11 word within distance 4 of a codeword in a 2^25 bitmap; mutation check: the same script on PR #1624 minus one word reports exactly 1 addable word, and on its first 8000 words reports 954): the 8867 table code, the 8892 code and the 8894 code each admit 0 further words. So no deletion, restriction, relabelling, symmetry or add-a-word propagation applied to any of them reaches more than 8894 words. The object also admits 0 further words.

Neighbouring-cell restriction: shortening the two public A(26,6,11) codes (PR #1613, 13928 words; PR #1547, 13926 words) on any coordinate set to 0 gives at most 8707 words, and at most 28 of those are words of the object. The A(26,6,12) table code (15754) was not downloaded; a shortening of it would need a coordinate with more than 8905 ones (over 56 percent of the words against an average of 46 percent), which is not measured here.

Independent validity check (own script, same neighbourhood method, mutation-checked on a planted distance-2 pair): 8905 distinct words, all weight 11, length 25, 0 pairs at distance 2 or 4, so minimum distance >= 6.

## Reasoning

1. Strictly beats everything known: 8905 is greater than 8867 (table, today), 8894 (PR #1624, the largest competing value found), 8892, 8863, 8818 and all older values. Not a tie. Below the upper bound 24630 (and below the 24588 claim).
2. Not a trivial edit: the object has 1267 words outside the table code and 1278 outside the 8894 code, and all three public codes of 8867 to 8894 words are maximal, so the listed trivial edits cannot produce 8905 from them. Restrictions of the public length-26 codes reach only 8707.
3. Seeds named: how-we-built-it/COMMANDS.md names its inputs (an 8882-word code grown from the 8867-word code of PR #1567, which is the table's code; the 8125-word invariant stage of #1567; an 8880-word code; a length-26 13928-word code) and states that no word of PRs #1612 or #1624 was an input. The measured overlaps are consistent with that (7627 with #1624 against 8310 between #1624 and the 8867 code). The result beats what trivial edits of the named published seed give (8867) by 38.
4. Open points that do not change the verdict: the length-26 seed is listed as the contributor's own 13928-word code, the same size as the public PR #1613 code of another author; its truncated hash (ca772b80...) did not match PR #1613's file under the two encodings tried, and it is not in the recorded chain of the object. The intermediate files and the start codes are not in the package, and the binary used in step 6 was built from a source that was not kept; replay is the reproduction skeptic's question, not novelty's.

pass: true
