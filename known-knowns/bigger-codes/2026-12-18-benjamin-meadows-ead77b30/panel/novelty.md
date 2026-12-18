# NOVELTY verdict: constant-weight-codes, cell A(26,8,12)
context: fresh reviewer (new subagent context started for the NOVELTY role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-18T17:42:13Z

## Summary

The claimed size M = 3140 for A(26,8,12) (and so for A(26,8,14)) is strictly greater than the table's lower bound 3108, than every value in the named papers and in every newer arXiv paper I found, than every public code I found for the cell, and than every value I could derive trivially from hosted codes. It is below the upper bound 6741. I found no claim on this cell or its mirror in the V3R1T4S repository. The package's statements about earlier work agree with what I found.

I wrote my own checks from the definition (my scratch folder: mycheck.py, sha256 8e1fddeb...c8dd0; addable.c, sha256 f5243ada...613e0d). I did not read or run the claimant's checker in verify-it-yourself/.

## 1. Brouwer's table

One curl request at 2026-12-18T17:35:29Z (local `date -u` just before the request):

- HTTP status 200
- Date: Fri, 18 Dec 2026 17:35:32 GMT
- Last-Modified: Fri, 18 Dec 2026 15:22:49 GMT
- Content-Length: 133747 (133747 bytes received)
- sha256 e7450c8398f353d85f226b2d157167e0a1e7eb29542253a388bb5b9e9d1bdfe2. This is the same page version (same sha256, Last-Modified and ETag "20a73-662ea14b47885") that the-record-we-beat/RECORD.md records.

The section "Bounds on A(n,8,w)", rows n = 24 to 27, columns w = 11 to 13, as the page source gives them:

| n | w=11 | w=12 | w=13 |
|---|---|---|---|
| 24 | 1378 R - 2142 S | 2576 G | (column not listed, w > n/2) |
| 25 | 1722 E - 3422 S | 2610 R - 4087 S | (not listed) |
| 26 | 2049 Mea - 5208 KT | **3108 Šim - 6741 S** | 3588 sb - 7080 S |
| 27 | 2515 Fra - 7754 KT | 3399 Fra - 10460 KT | 4094 Nu - 11897 KKT |

The cell itself is `<td><a href="cwc/d8/a26.8.12.3108H">3108</a><sup>Šim</sup>-6741<sup>S</sup></td>`. The table lists only w <= n/2, so the mirror cell A(26,8,14) is the same entry (3108 to 6741) and has no separate value. The Comments under the d=8 table say nothing about A(26,8,12) or A(26,8,14). A search of the whole page for "26,8,12" and "26,8,14" found nothing.

The labels' reference entries:

- Šim: "Filip Šimerda, emails 2026-12-06, shows A(24,10,9) ≥ 60, and email 2026-12-07 with 7 new codes."
- S: Alexander Schrijver, New code upper bounds from the Terwilliger algebra and semidefinite programming, IEEE Trans. Inform. Theory 51 (2005) 2859-2866.

## 2. arXiv

- arXiv:2608.13906 (Echols, submitted 14 Aug 2026): the PDF (HTTP 200) has no row for (26,8,12) or (26,8,14) in Table 1. Its nearby d=8 rows are (26,8,7) 264, (26,8,9) 890, (26,8,11) 2042 and (27,8,12) 3337.
- arXiv:2607.19550 (Lysenstøen, submitted 21 Jul 2026): the PDF (HTTP 200) gives no value for any d=8 cell with n = 26.
- I ran two arXiv API searches (HTTP 200), on "constant-weight" and on "constant weight codes" plus "lower bounds", sorted by date. The 2025-2026 lower-bound papers they returned, plus one the table cites, were 2611.24958, 2610.24025, 2603.00174 and 2609.35051. I fetched each PDF (HTTP 200) and searched its text. None gives a value for A(26,8,12) or A(26,8,14). The only n = 26, d = 8 rows in any of them are in 2603.00174: (26,8,7), (26,8,8) and (26,8,11).

## 3. Other public sources

- https://github.com/DenysPiven/constant-weight-codes (tree d416d4f5..., not truncated, 177 entries under codes/): no code for (26,8,12) or (26,8,14). The only n = 26, d = 8 code is a26.8.9.891. All 4 of its pull requests (any state) are on other cells. It has no issues labelled "claim". Its site data (data/table.json) gives this cell as lo 3108, hi 6741, Šim / S, and data/records.json has no record for it.
  - The repository holds A(27,8,12) codes of 3400, 3401 and 3425 words. I downloaded each once, and my checker confirmed each code (weight 12, distinct words, minimum distance 8). Shortening any of them on a zero coordinate gives at most 2947, 2946 and 2922 words for A(26,8,12).
- https://github.com/thibaud360/constant-weight-codes (94 entries): no (26,8,12) file. Its d=8 records are A_27_8_11_2515, A_27_8_12_3399, A_28_8_10_2168, A_28_8_11_3842 and A_28_8_9_1428.
- https://github.com/verifyhash/coding-theory-records (742 entries). Release folders: 166-record-hso-crss-codes-wave4, 170-record-lcd-codes-gf3-gf4-wave5, 181-record-octonary-quantum-gf64-hso, 184-record-ternary-quantum-gf9-hso-wave2, 185-record-constant-weight-code-a28-8-11-3879, 186-record-quaternary-quantum-gf16-hso-wave2, 188-record-septenary-quantum-gf49-qmds-wave2, 191-record-binary-linear-codes-gf2-wave3, 192-record-octonary-quantum-gf64-hso-wave2, 193-record-quinary-quantum-gf25-hso-wave2, 194-record-septenary-quantum-gf49-hso-wave3, 195-record-octonary-quantum-gf64-hso-wave3, 212-record-ternary-quaternary-quantum-gf9-gf16-hso-wave3, 216-record-binary-linear-codes-gf2-wave4, 226-record-quinary-quantum-gf25-hso-wave3, 227-record-septenary-quantum-gf49-elliptic-wave4, 231-record-octonary-quantum-gf64-elliptic-wave4, 232-beyond-elliptic-quantum-almost-mds-closures, 235-record-genus2-quantum-gf49-gf64-hso, 241-record-binary-qubit-quantum-gf4-hso-wave5, 243-record-genus3-and-beyond-elliptic-quantum-hso-gf16-gf64, 262-record-qubit-qutrit-small-c-eaqecc-codes, 268-record-ternary-quaternary-quantum-gf9-gf16-cyclic-hso, 283-record-high-distance-qubit-qutrit-eaqecc-codes and 360-eaqecc-qubit-22-6-8-c6. The only constant-weight release is A(28,8,11), and no path names (26,8,12).
- GitHub user masoud-al (27 public repositories): constant-weight-codes (a fork, 121 entries) has one n = 26, d = 8 code, a26.8.9.891. V3R1T4S (a fork, tree 064591b5..., 13396 entries) has no path naming (26,8,12) or (26,8,14). The other repositories are unrelated.
- Zenodo: one search, `"constant weight" AND "26,8,12"`, returned total 0 (HTTP 200). Two earlier requests were rejected with HTTP 400 because the page size was above 25; they returned no results.
- GitHub code search for "A(26,8,12)" had 1 hit, drakestapleton/omega-principia experiments/brouwer_cwc_records/records/brouwer_cwc_multi_d_wave1_records.json. It mentions the cell only as a reference value "A(26,8,12)=2495" and a shortening "max_sub0": 2869 of its A(27,8,12) 3396-word code. It holds no A(26,8,12) code above 3108. The GitHub repository search (HTTP 200, 1014 results, first 50 read) showed no repository for this cell apart from those listed above.
- None of these sources holds a code with more than 3108 words for this cell, so step 3 left no such code to check.

## 4. V3R1T4S repository (elder-plinius/V3R1T4S)

- main is at commit f74d96a764569e8c1b6c59984784c593bca07cc4 (2026-12-18T13:00:04Z), the commit the package names. TROPHY_CASE.md (HTTP 200, 31306 bytes) has no row for A(26,8,12) or A(26,8,14). Its only n = 26 or 27, d = 8 rows are A(27,8,10) ≥ 1737 and A(27,8,11) ≥ 2421.
- The main tree has 15527 entries, not truncated. known-knowns/constant-weight-codes/ has 322 entries and known-knowns/bigger-codes/ has 1060. No path in the repository names (26,8,12), (26,8,14), or any a26.8 / A_26_8 file.
- GitHub pull-request searches for "A(26,8,12)" and "A(26,8,14)" in the repository each returned total_count 0.
- I read all pull requests through the pulls API (15 pages of 100, state=all: 1449 pull requests, 563 open, highest number 1509). I searched every title and body for 26,8,12 / 26,8,14 / 26-8-12 / 26.8.12 and similar forms. Nothing matched.
- So the package's statement that no pull request and no TROPHY_CASE.md row names the cell or its mirror holds. Its credits (Filip Šimerda's 3108-word code as the start code and the table's lower bound, Schrijver for the upper bound 6741) match the page.

## 5. Local lists

- known_bars.tsv: the largest value it lists for 26-8-12 or 26-8-14 is 3074 (a26.8.12.3074H, read 2026-11-26). The live table's 3108 has superseded it.
- known_hashes.tsv: it has 245 rows for 26-8-12 or 26-8-14, and the largest M among them is 3074.
- The object's canonical hash, by the list's definition, is 3a3d3c324c56f040c5ebc85f3120f8e5694fdf057beba3877aa488abeeb2e59c. It is not listed.

## 6. Derived codes

My checker run on the object (sha256 ead77b30...64d8e3): M=3140, all weights 12, all distinct, minimum distance 8.

(a) Neighbouring cells:

- a25.8.11.1722H (sha256 91777ed1...371148) checks as a (25,8,11) code of 1722 words. Appending a 1 gives a 1722-word A(26,8,12) code.
- a25.8.12.2610H (sha256 c1de7078973495fd005e975d5af348fe6f982c180dbf14dfe3a9b13c26e21d70) checks as 2610 words. Appending a 0 gives 2610.
- The union of the two lengthenings is not a code: the minimum cross distance at length 25 is 1, so the union's minimum distance is 2.
- The A(27,8,12) and A(27,8,13) lower bounds (3399 and 4094) are above 3140, so in principle shortening could help, and I downloaded both codes.
  - a27.8.12.3399H (sha256 c28284644ef5b64a914b064ab62e77e257a30db4b307e00c20eae3bfbd4c86f9) checks as a (27,8,12) code of 3399 words. At most 3000 of its words have a 0 in any one coordinate, so the best shortening gives 3000.
  - i27.13 is an orbit file with 3 generators and 6 representatives. Expanded with each representative's character j read as coordinate 26-j, it gives 4094 words of weight 13 with minimum distance 8. Reading the representatives left to right gives 36432 words at distance 2, so that reading is wrong. At most 2047 words have a 1 in any one coordinate, so the best shortening gives 2047.

(b) The table's 3108-word code (a26.8.12.3108H, sha256 b83c891f...db67ece). Converted to binary rows, it hashes to 365f7616...6cc57, the start-file hash in RECORD.md. My checker confirms 3108 words of weight 12, distinct, minimum distance 8. My C program enumerated all 9657700 weight-12 words of length 26 on a Linux x86-64 machine. Its output was `code_words=3108 enumerated=9657700 in_code=3108 addable=0`: no word can be added, so the table's code does not trivially give 3140 or more. I tested the counter by deleting one word from the code; it then reported `addable=1`, and that word was the one deleted. The same enumeration on the object gave `code_words=3140 enumerated=9657700 in_code=3140 addable=0`, so the object is also maximal.

(c) Other trivial routes:

- Complement: A(26,8,14) is the same table entry.
- The larger public A(27,8,12) codes (3400, 3401, 3425) shorten to at most 2947.
- Lengthening from n = 25 gives at most 2610, and combining both lengthenings fails.
- Permuting coordinates does not change the size.

No trivial derivation reaches 3108, let alone 3140.

## Problems found

None that affect novelty.

- Minor: known_bars.tsv and known_hashes.tsv are stale for this cell (top value 3074, while the table shows 3108). This changes nothing here.
- The orbit file i27.13 stores its representatives with coordinates reversed relative to the generators. I handled that as described in 6(a).

## Reasoning

The highest value I found or derived for A(26,8,12) or A(26,8,14) from any published or hosted source is the table's 3108. No claim in the V3R1T4S repository names the cell. 3140 > 3108 by 32 words, and 3140 <= 6741, the table's upper bound. The object is a valid code by my own check, and its hash is not among known codes.

pass: true
