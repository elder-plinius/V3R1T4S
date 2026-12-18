# NOVELTY verdict: constant-weight-codes, cell A(25,4,6)
context: fresh reviewer (new subagent context started for the NOVELTY role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-15T03:33:38Z

## Scope and method

Claim: A(25,4,6) >= 7956, object object/A-25-4-6-7956words.txt. My job was to check whether 7956 is above every published value for this cell, every value that follows trivially from published values or hosted codes, and every claim on this cell in the repository.

An earlier run of this same review was cut off by a network failure before it wrote a verdict. I reused some of its downloads (the table page, three hosted codes, the three pull-request objects, and some GitHub listings). Before using each one I checked it as described below. I wrote every script and drew every conclusion again myself. My checker (check.py in my scratch folder) was written from the definition before I looked at the claimant's checker, and I never opened verify-it-yourself/. The checker reads each word as an integer with bit j = character j. A hex row is read as the 25-digit binary expansion, leftmost digit = character 0. It checks the weight of every word, that all words are distinct, and the minimum distance over all pairs. As a second, independent test of d >= 4 at constant weight, it checks that no two words share a 5-subset. I tested it on planted bugs: a word moved to distance 2 from another gave a minimum distance of 2 and failed the subset test; a duplicated word failed the distinctness test. On the object it counted 31644990 pairs.

## 1. Brouwer's table

The page was fetched with one plain curl request at 2026-12-15T01:38:45Z by the earlier run; its saved headers and body are in my scratch folder:

- HTTP/2 200, Date: Tue, 15 Dec 2026 01:38:46 GMT, Last-Modified: Sun, 13 Dec 2026 21:22:48 GMT, Content-Length: 133358, ETag "208ee-6628a86df06be"
- sha256 of the body: 0732e366413fd984c2373c35e1cb0a4c98d205b5e319e1845c3d7c24b054d39d (133358 bytes, matching Content-Length). This equals the sha256, Last-Modified and ETag in the-record-we-beat/RECORD.md.

Section "Bounds on A(n,4,w)" begins: "For now, lower bounds only. Optimum values are indicated by a dot." Rows n = 23 to 27, columns w = 5, 6, 7:

| n | w=5 | w=6 | w=7 |
|---|---|---|---|
| 23 | 1771. (s) | 5313. (s) | 11696 (p) |
| 24 | 1932 (Ali, code a24.4.5.1932H) | 7084. (g, code i24.6) | 15656 (EB) |
| 25 | 2380 (BHLÖ, code i25.5) | **7954 (Ali, code a25.4.6.7954H)** | 21226 (Ra) |
| 26 | 2822 (Bo, code a26.4.5.2822H) | 10010 (p, no code) | 27050 (p, no code) |
| 27 | 3456 (BHLÖ, code i27.5) | 12580 (Ha, code a27.4.6.12580H) | 35874 (p) |

The cell in the source is `<td><a href="cwc/d4/a25.4.6.7954H">7954</a><sup>Ali</sup></td>`. No upper bound is printed. The table lists only w <= n/2 (row 25 has entries for w = 3 to 12), so the mirror cell A(25,4,19) has no entry of its own; by complement it equals A(25,4,6). The only label in the cell is "Ali: Masoud Alipour, email 2026-12-10 with 4 new codes." The page's only other mention of n = 25, d = 4 is a commented-out list (label BE) that names A(25,4,8) and A(25,4,10), not w = 6. The previous table code, label Ad ("Peter Adel, email 2026-11-09 with 13 new codes."), is still hosted as a25.4.6.7800H.

Johnson bound, which I recomputed with A(m,4,2) = floor(m/2) and A(m,4,w) <= floor(m/w * A(m-1,4,w-1)): 8379. 7956 <= 8379.

## 2. arXiv

I checked these papers in their full text (pdftotext of the arXiv PDFs):

- Echols, arXiv:2608.13906. I parsed Table 1 into 124 rows, which matches the paper's count of 124. Its distances are 6, 8, 10, 12 and 14, with no d = 4 rows. Its n = 25 cells are (25,10,12) and (25,8,11). It gives no value for A(25,4,6) or A(25,4,19).
- Lysenstoen, arXiv:2607.19550: no A(n,4,w) cell anywhere in the text. No value for this cell.
- Newer papers. I ran two arXiv API searches. One was from the earlier run (60 results). My own, sorted by submission date, returned HTTP 200 with 40 results at 2026-12-15T03:26:59Z. I checked the relevant 2026 papers:
  - Adel, arXiv:2611.24958, Table 1 row "25 4 6 7,787 7,800 ... 8,379". So 7800, the previous table value.
  - Rosin, arXiv:2603.00174 (2026-02-26): no (25,4,6) row.
  - arXiv:2610.24025 (prescribed-automorphism search): no d = 4, n = 25 cell.
  - arXiv:2612.10234: no d = 4, n = 25 cell.
  - The rest are on other topics (upper bounds, Steiner systems, other metrics).
  
  The largest published value I found is 7800 (Adel).

## 3. Other public sources

- https://github.com/DenysPiven/constant-weight-codes. The codes/d4 listing (fetched 2026-12-15T03:27:33Z, HTTP 200) holds a25.4.6.7891, a25.4.6.7951 and a25.4.6.7954. The 7954 file has the same sha256 (14236bae...) as the object of pull request #1394 and the same canonical word-set hash as the table's 7954H code. The repository has 4 pull requests (state=all); its #4, "Raise A(25,4,6) to 7954", was merged 2026-12-09. The site https://denyspiven.github.io/constant-weight-codes/ (data files read by the earlier run; site Last-Modified Mon, 14 Dec 2026 15:25:10 GMT) lists records 7891, 7951 and 7954 for the cell, and a table entry lo 7954, hi 8379.
- Masoud Alipour's GitHub repositories (https://github.com/masoud-al). I refreshed the repository list and the branches of the V3R1T4S fork at 2026-12-15T03:28:07Z (HTTP 200). The fork's claim branches are for A(27,6,9), A(24,4,5), A(25,4,6) (14236bae = #1394, 7954 words), A(26,6,11), A(26,6,12) and A(27,6,9). The constant-weight-codes fork has a branch record-a25-4-6-7954, and its codes/d4 on main holds 7891 and 7951 for this cell. Nothing above 7954.
- https://github.com/verifyhash/coding-theory-records. Tree fetched, 730 entries, not truncated. Its only constant-weight release is 185-record-constant-weight-code-a28-8-11-3879. Nothing for this cell.
- Zenodo search for "A(25,4,6)" OR "A(25,4,19)" OR "a25.4.6": HTTP 200, 0 hits (the earlier run's search for "A(25,4,6)" also gave 0). A Zenodo search for verifyhash constant-weight records returned only the A(28,8,11) record.
- GitHub repository search for "A(25,4,6)": HTTP 200, total_count 0. The repository search for "constant weight codes" returned 50 repositories. I read the descriptions of the relevant ones. The only d = 4 collection that is not about w = 5 is Calera-Labs/bt011 (A(n,4,w) for 7 <= w <= 15, so not w = 6). thibaud360/constant-weight-codes has records only for d = 8 and d = 10. None holds an A(25,4,6) code.
- GitHub code search: HTTP 401 "Requires authentication" (one request; not retried). So no code search was possible. The repository searches and the direct reads above stand in for it. The success criterion does not require a code search.

## 4. Claims in https://github.com/elder-plinius/V3R1T4S

I searched the repository's pull requests, one request per query, at 2026-12-15T03:29:21Z:

- "A(25,4,6)": 4 results. #1394 (open), #1375 (closed), #1357 (A(24,4,5), a different cell) and #1348 (merged).
- "A(25,4,19)": 3 results, #1394, #1375 and #1348.

The 100 most recently created pull requests (#1402 to #1501, created up to 2026-12-15T01:41:05Z) contain no other claim on this cell. On main, I checked the INDEX.csv of every claim folder in known-knowns/bigger-codes and known-knowns/constant-weight-codes. Only #1348's folder (7891) names this cell. The legacy known-knowns/bigger-codes/codes folder has no A25_4_6 file, and TROPHY_CASE.md has no A(25,4,6) entry.

The pull-request objects were downloaded once from each head commit by the earlier run. For each one, the git blob id (recomputed in Python) equals the blob id in the pull-request files list, and the head commits are still current:

| PR | state (re-read 2026-12-15) | author | opened / closed | words | my check | shared with object | shared, coordinates reversed |
|---|---|---|---|---|---|---|---|
| #1394 | open | Masoud Alipour | 2026-12-09T09:12:58Z | 7954 | valid (weight 6, distinct, min distance 4) | 7504 | 6720 |
| #1375 | closed, not merged | Denys Piven | 2026-12-08T07:18:24Z / 2026-12-10T08:53:51Z | 7951 | valid | 6740 | 7376 |
| #1348 | merged 2026-12-05T13:15:12Z | Benjamin Meadows | 2026-12-04T15:06:14Z | 7891 | valid | 6737 | 7214 |

The table's hosted code a25.4.6.7954H was downloaded by the earlier run: HTTP 200, Last-Modified Thu, 10 Dec 2026 15:34:08 GMT, sha256 82ca0052...563f. It is valid, has 7954 words, and is the same word set as #1394 (equal canonical hashes). It shares 7504 words with the object. The older table code a25.4.6.7800H, which I fetched myself (HTTP 200, sha256 b5884b82...7a9e), is valid with 7800 words and shares 6477 with the object.

The package's credits match all of this: authors, dates, sizes, states, the shared-word counts 7504, 6740/7376, 6737 and 6477, and the provenance statements. #1394's body credits Denys Piven's 7951 code as its start and says "Benjamin Meadows supplied the 7891-word code on which Denys Piven built". #1375 names #1348 as its start code. The included how-we-built-it/start-own-7891words.txt has the same sha256 (644da944...) as #1348's object.

## 5. Local lists

- known_bars.tsv, cell 25-4-6: 7800 (the hosted 7800H) and 7891 (#1348). Largest: 7891.
- known_hashes.tsv, cell 25-4-6: 7800, 7954 (hash 85f0297c..., equal to my hash of the hosted 7954H code), 7891 and 7892. Largest: 7954. There are no entries for 25-4-19.
- The object's canonical hash, afb3b7198d4abea1737ff565367ebc03938133d5e27cb360d56520e34f5c7bf4, is not listed in either file.

## 6. Derived codes

(a) Neighbouring cells:
- A(24,4,6), hosted i24.6 (an orbit file). Expanded with the last character as point 0, it gives a valid 7084-word code; the other orientation gives an invalid 12144-word set. The 7084 words cover all 42504 = C(24,5) five-subsets, so the code is a Steiner system S(5,6,24). Appending a 0 gives an A(25,4,6) code of 7084 words.
- A(24,4,5), hosted a24.4.5.1932H (valid, 1932 words). Appending a 1 gives 1932 words.
- Union of both lengthenings. A conflict is a weight-5 word contained in a weight-6 word, and a maximum matching between the two sets is the number of such words. Every one of the 1932 words lies in a word of the 7084 code, so the largest code inside the union has 7084 + 1932 - 1932 = 7084 words. This holds for any relative placement, because the Steiner system covers every weight-5 word.
- A(26,4,6) = 10010 (p) and A(26,4,7) = 27050 (p) have no linked codes, so exact shortening cannot be computed. The page values imply only averaging bounds through the best coordinate: 10010 * 20/26 = 7700 (keep words with a 0) and 27050 * 7/26 = 7282.7, so 7283 (keep words with a 1). Both are below 7956. As stated on the page, these values give only the bound A(25,4,6) >= A(26,...) shortened, which is no stronger than this.

(b) The table's 7954-word code: exactly 0 weight-6 words can be added at distance >= 4 from all of its words. I counted over all C(25,6) = 177100 weight-6 words in Python, which took under a second. So no trivial 7955 or 7956 follows from it.

(c) Other trivial derivations. Addable weight-6 words for the other codes: 7800H: 0. #1375 (7951): 0. #1348 (7891): 1, so 7892, which is the 7892 entry in known_hashes. The object itself (7956): 0, so it is maximal. Complement and coordinate reversal do not change the size. Lengthening from n = 24 was covered in (a). No trivial derivation reaches 7955.

None of the exhaustive counts was slow enough to need the remote Linux x86-64 machine, so I did not use it.

## Problems found

None that affect novelty. One note: GitHub code search was unavailable without authentication (HTTP 401), so a hosted A(25,4,6) file that no repository search, listing or paper surfaces cannot be ruled out. The success criterion does not require that search.

## Reasoning

Values and claims found for A(25,4,6) and A(25,4,19):

- table 7954 (Ali), with its hosted code
- papers: 7800 (Adel), nothing in Echols or Lysenstoen
- other public sources: 7954 at most
- repository claims: 7954 (#1394, open), 7951 (#1375, closed), 7891 (#1348, merged)
- local lists: 7954 at most
- trivial derivations: 7954 at most (the table code is maximal), 7084 from n = 24, at most the averaging bounds 7700 and 7283 from n = 26

The object is a valid 7956-word code. 7956 is strictly above every one of these values and below the Johnson bound 8379, which I recomputed; the d = 4 section prints no upper bound for this cell.

pass: true
