# CRITERION verdict: constant-weight-codes, cell A(26,6,11)
context: fresh reviewer (new subagent context started for the CRITERION role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-19T20:48:53Z

## 1. Bank entry

Fetched once at 2026-12-19T20:43:59Z: https://raw.githubusercontent.com/elder-plinius/V3R1T4S/main/bank/targets.json, HTTP 200, sha256 7c3942f228807b3bd1eae1b636f557aca64344161137e8bda5566081a6b846a2. One entry with id constant-weight-codes. A program in my scratch folder compared its fields with the text quoted in the brief, character by character:

```
entries found: 1
success_criterion identical: True 582 582
verification_method identical: True 413 413
```

## 2. My own all-pairs check

I wrote this check from the verification method before reading verify-it-yourself/. It stores each word as a Python int, asserts popcount == 11 and that all words are distinct, then computes popcount(x ^ y) for every pair. Run with python3 -I on object/A-26-6-11-12750words.txt (8.4 s):

```
sha256 1c261257b10c18104e7aa3b1d2f1bf5f83d5b68b0ac7b59ad938b4fb89dc6ab6
M 12750 pairs 81274875 min distance 6
distribution 6:988744 8:4597773 10:14742335 12:24523645 14:22068550 16:11173632 18:2820059 20:346329 22:13808
OK
```

Every line has length 26 and contains only 0 and 1. The distance distribution is the same as the one in RUN_IT_YOURSELF.md and verify-it-yourself/RECEIPTS.md. Complementing every word keeps all distances, so A(26,6,15) >= 12750 also holds.

## 3. Table cell, papers, repository claims

Andw.html, fetched once with curl at 2026-12-19T20:44:02Z: HTTP 200, Last-Modified Sat, 19 Dec 2026 14:10:04 GMT, Content-Length 133775, ETag "20a8f-662fd2e65c301", sha256 b8be30a89af2dc1690d91407935b800d234400475881efe62bf1b2f3a9dae07d. These values are identical to the ones in the-record-we-beat/RECORD.md. Under "Bounds on A(n,6,w)", row n = 26, the eighth cell is in the w = 11 column (row 26 reads 52, 260, 910, 2600, 3604, 5998, 9025, then this cell):

```
<td><a href="cwc/d6/a26.6.11.12724H">12724</a><sup>Ali</sup>-42017<sup>Mo</sup></td>
```

- The lower bound is 12724 (label Ali: "Masoud Alipour, email 2026-12-10 with 4 new codes.").
- The upper bound is 42017 (label Mo: Mounits, Etzion and Litsyn, Advances of Math. in Communications 1 (2007) 173-195, "A(26,6,11) ≤ 42017").
- 12724 < 12750 <= 42017, and d = 6 is even.
- The table lists only w <= n/2 (row 26 ends at w = 13), so the mirror cell A(26,6,15) is this same cell. The package considers it.

Papers:
- Echols, arXiv:2608.13906 (HTML, HTTP 200): I parsed every table row and found no row (26,6,11). Its n = 26 rows are (26,8,7), (26,10,8), (26,10,13), (26,8,9) and (26,8,11).
- Lysenstoen, arXiv:2607.19550 (HTML, HTTP 200): it covers only cells with n = 23 and 24, and no (26,6,11) appears.
- The package's statement that the two papers "list no value for this cell above 12504" is therefore true. They list no value for the cell at all.
- Newer arXiv papers: I queried the arXiv API (abstracts containing "constant weight codes", newest first, 25 results) and read the tables of the two newer lower-bound papers, 2610.24025 and 2611.24958. Neither has a (26,6,11) entry. 2611.00173 is an upper-bound paper on A(19,6,8). I found no arXiv value for the cell at or above 12750.

Pull requests, from one search request to the GitHub API at 2026-12-19T20:44:48Z (HTTP 200, 11 results; none of the ten numbers missing):

| PR | size (title) | state |
|---|---|---|
| #1276 | 12335 | closed, not merged |
| #1316 | 12504 | closed, not merged |
| #1364 | 12544 | closed 2026-12-10, not merged |
| #1384 | 12723 | closed 2026-12-10, not merged |
| #1396 | 12724 | open, draft |
| #1425 | 12726 | merged 2026-12-14T13:41:56Z |
| #1439 | 12727 | closed 2026-12-17T23:33:44Z, not merged |
| #1445 | 12728 | closed 2026-12-13T17:26:56Z |
| #1448 | 12729 | closed 2026-12-14T05:19:06Z |
| #1460 | 12741 | merged 2026-12-16T13:06:03Z |

12750 is above every one of these sizes. The opening times, closing times, authors and states in README.md and RECORD.md agree with the API. I checked #1396's opening time with the pulls API: it gives 09:13:53Z, the time the package states, while the search API gave 09:13:54Z.

The closing comments agree with the package's account:
- #1439: "Closing: superseded by #1460 (A(26,6,11) >= 12741)."
- #1364 and #1384: "Superseded by #1396 (a larger code for the same cell)."

TROPHY_CASE.md on main (HTTP 200), row 12, reads "A(26,6,11) ≥ 12222". This matches the package.

## 4. Package statements

Shared-word counts, from my own script. Hexadecimal words were read as 26-digit binary, padded on the left. Each file was downloaded once. Every count I could check agrees with the package:

| compared code | package says | my count |
|---|---|---|
| how-we-built-it/start-12741words.txt (#1460) | 12220 | 12220 |
| a26.6.11.12504H (HTTP 200; sha256 3a9312aa…c130; Last-Modified and Content-Length as in RECORD.md) | 9961 | 9961 |
| a26.6.11.12724H (HTTP 200; sha256 b83cad4c…d59b) | 9032 | 9032 |
| #1396 object (the same set of words as 12724H, checked) | 9032 | 9032 |
| #1425 object | 11812 | 11812 |
| #1445 object | 11819 | 11819 |
| #1448 object | 11913 | 11913 |
| #1439 object, files as written | 26 | 26 |
| #1439 object, coordinates reversed | 8982 | 8982 |

- #1364's observation: the word 0x001F003F has weight 11, is not in the 12504-word code, and is at minimum distance 6 from it, so it can be added. #1364's README (pinned commit) states this observation and describes the ruin-and-recreate method. The package credits both accurately.
- #1439's README describes an iterated local search started from the table's 12724-word code. The package credits this accurately.
- Start code: the main-branch object of #1460 is byte-identical to how-we-built-it/start-12741words.txt (sha256 5c2342dc…d207). The package contains no other third-party code: the 12504-word, 12724-word and 8733-word codes are referenced by URL only.
- #1460's README, downloaded at the pinned URL in COMMANDS.md, gives the chain that this package summarises: 12504H, built from the 8733-word A(25,6,11) code of Jiang Chang (label Cha) lengthened by a 0 coordinate, then 12508, 12717, 12726/12728, 12729, 12734 and 12741.
- The pinned #1460 rebuild log ends with "equals the object, byte for byte" and "PASS".
- rr.cpp and cwlib.hpp of #1460 at the pinned commit have the same sha256 as this package's copies (dcfb8fcc…e215 and fb12f3d5…5b5b).
- The 8733-word A(25,6,11) code: the URL now answers HTTP 404, and the Wayback Machine availability API returned no snapshot. The table now shows A(25,6,11) >= 8761 (label Piv), as RECORD.md says. #1460's README records that the code was still served on 2026-12-13. The package's count of 8390 shared words with that code lengthened by a 0 coordinate can therefore not be rechecked from public pages. It is an ancestry and credit detail, not part of the criterion.
- Piven's public constant-weight-codes repository: its A(26,6,11) files go up to 12741. The 12741 file, read with its coordinates reversed, has exactly the 12741 words of #1460. Its JSON credits Benjamin Meadows and links #1460. Nothing for the cell is larger. This matches README.md.

Code and logs, check (c):
- rr.cpp and cwlib.hpp:
  - The ruin removes between 3% and 12% of the code, capped at 2e7/ball words.
  - The ball is 1 + 11·15 + 55·105 = 5941.
  - The pattern ruin uses 1 to 8 coordinates (`1 + rng() % min(8, n)`).
  - The ILS runs `--iters` iterations.
  - The result is kept when `I.size() >= R.size()`.
  - `--rounds` only bounds the loop and appears in the header and in the RESULT line.
  - The code is sorted after reading, text after `#` is ignored, and the program reads no clock and uses no threads.
  - This is what COMMANDS.md states.
- Ruin sizes: the logged R values range from 384 to 1463, within 3% to 12% of the code.
- Logs: each original log ends with the RESULT line that COMMANDS.md quotes. My script found that every "start", "IMPROVE" and "round" line of each stage of logs/rebuild-run.log equals the original log's lines up to that stage's last round: 79, 122, 73 and 177 lines, all equal.
- Seeds, rounds, IMPROVE rounds and sizes, and the stage sha256 values agree among README.md, RUN_IT_YOURSELF.md, COMMANDS.md, rebuild.sh, RECEIPTS.md and the logs.

Run times, check (b): 924m26.874s + 0m50.384s = 55517.3 CPU s (about 15.4 h). The run went from 05:04:57Z to 20:32:46Z (about 15.5 h of wall time). README.md, RUN_IT_YOURSELF.md, RECEIPTS.md and COMMANDS.md all agree with logs/rebuild-run.log. RECEIPTS.md records the 11.8 s checker run (11.77 s real). The compiler version and "nice 10" are not recorded in any log. These are unverifiable side details.

Wording and scope:
- The first paragraph under "## What" claims exactly what my checks establish. It states plainly that 12750 exceeds the table's 12724 and every claim on the cell in the repository, the largest being #1460's 12741.
- "What the rebuild replays" says plainly that stages 7 to 10 are replayed and stages 1 to 6 are not.
- The credits cover the table (Brouwer, with the page as source), the label holders, #1364, #1384, #1396, #1439 and #1460, the method sources and the ancestry of the start code.
- A grep found no "solved", "first ever", "breakthrough" or "world record". The only "Record breaking" is the title of the cited Schrimpf et al. paper.
- Check (d): HOW_WE_FOUND_IT.md is labelled as contributor text, and its extra runs are stated to be outside the claim. "It is to be sent to A. E. Brouwer" is a future action outside the package, not a promised addition to the package.
- Check (e): no file names an AI system or company, a host name or a local absolute path.

## Problems found

None material. Minor points:
1. The 8390 shared-word count with the lengthened 8733-word code cannot be rechecked, because the file is no longer served and has no archive snapshot.
2. The two papers' "no value above 12504" is true, but they give no value for this cell at all.
3. COMMANDS.md does not mention two details of the program:
   - the pattern ruin can return fewer than 3% of the code if no draw reaches that size (never seen in the logs);
   - the ILS undo also triggers when its log passes 200000 entries.

## Reasoning

The object is an explicit list of 12750 distinct weight-11 words of length 26 with minimum distance 6 (d even). 12750 is strictly above the table's live lower bound 12724 for A(26,6,11) = A(26,6,15). It is not above the upper bound 42017. It is above every arXiv value for the cell: none exists in Echols, in Lysenstoen or in the newer papers I checked. Every statement of fact I could check against the object, the logs, the source code and the live pages is true. Nothing the criterion needs is unverifiable.

pass: true
