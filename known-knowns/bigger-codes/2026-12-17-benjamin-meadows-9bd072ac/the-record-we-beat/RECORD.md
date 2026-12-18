# The record we beat: A(28,8,11)

Fetched with one plain curl request. Times are UTC.

| item | value |
|---|---|
| URL | https://aeb.win.tue.nl/codes/Andw.html |
| fetched (UTC) | 2026-12-18T11:00:09Z |
| HTTP status | 200 |
| Date header | Fri, 18 Dec 2026 11:00:12 GMT |
| Last-Modified header | Thu, 17 Dec 2026 22:40:03 GMT |
| ETag header | "20a63-662dc1287beb2" |
| Content-Length header | 133731 |
| sha256 of the fetched page | f008e756501e139ec2053876a3982811dc96ed840f9e9e69646e90023fc2d325 |

Earlier readings: at 2026-12-16T15:52:57Z (Last-Modified Tue, 15 Dec 2026 22:19:01 GMT, sha256 of the page 5b47b3a63b23403c67a223d057ec05523286c47c21368cb4e589dc1b1983beda) and at 2026-12-15T01:24:07Z (Last-Modified Sun, 13 Dec 2026 21:22:48 GMT, sha256 of the page 0732e366413fd984c2373c35e1cb0a4c98d205b5e319e1845c3d7c24b054d39d) the cell read the same.

## Extracted cell

Section "Bounds on A(n,8,w)", row n = 28, column w = 11 (the table lists w <= n/2; the mirror cell A(28,8,17) is not listed separately). The cell as it appears in the page source:

```
<td><a href="cwc/d8/a28.8.11.3842H">3842</a><sup>Fra</sup>-11896<sup>KT</sup></td>
```

Lower bound **3842** (label Fra; the page's entry for that label reads "Fra: Thibaud Francony, email 2026-12-07, with 4 new codes."), upper bound **11896** (label KT: Hyun Kwang Kim and Phan Thanh Toan, Improved Semidefinite Programming Bound on Sizes of Codes, arXiv:1212.3467). The 3888-word code of this package exceeds the lower bound by 46 words.

## The largest public code we know of: VerifyHash's 3879-word code (the start code)

| item | value |
|---|---|
| release | "New Record Constant-Weight Binary Code: A(28, 8, 11) >= 3879", version 1.2.0, by VerifyHash, MIT licence |
| GitHub | https://github.com/verifyhash/coding-theory-records/tree/main/releases/185-record-constant-weight-code-a28-8-11-3879 (file codes/a28_8_11_3879.txt) |
| Zenodo | https://doi.org/10.5281/zenodo.25165278 (record created 2026-12-13T19:47:51Z; concept DOI 10.5281/zenodo.25155890) |
| sha256 of codes/a28_8_11_3879.txt | 360fc647558158741e4ca6e43cb8765f2dac989ce60d997ab4119672b0dc943a (as listed in the release's SHA256SUMS; the same for the raw download read at 2026-12-18T11:00:13Z) |
| words | 3879, length 28, weight 11, minimum distance 8 (verify-it-yourself/check_cw.py) |

Its README states that the code is invariant under a permutation group of order 192 acting on coordinates 0 to 23, with 44 orbits, that it is maximal, and that it improves the table's lower bound 3842 (Francony); it names no earlier code it was built from. At 2026-12-18T11:00:13Z a Zenodo search for "A(28, 8, 11)" returned only this record, the release folder of the repository holds no larger code for this cell, and the code was not in the table. It is included in this package as how-we-built-it/start-3879words.txt. The object shares 3702 of its 3888 words with it.

## Hosted codes compared

| code | URL | fetched (UTC) | HTTP | Last-Modified | Content-Length | sha256 | shared with the object |
|---|---|---|---|---|---|---|---|
| 3842 words (label Fra), the table's code | https://aeb.win.tue.nl/codes/cwc/d8/a28.8.11.3842H | 2026-12-15T01:29:07Z | 200 | Tue, 08 Dec 2026 16:09:31 GMT | 111418 | 039d51791dcb337c4bd77f0497c920e782674db4962461ccb8f465ed95c24d35 | 1 (2 with the coordinate order of one file reversed) |
| 3832 words (label Cha), the table's earlier code | https://aeb.win.tue.nl/codes/cwc/d8/a28.8.11.3832H | 2026-12-15T01:29:10Z | 200 | Tue, 10 Nov 2026 12:58:39 GMT | 30665 | fd0a1aa4d38c3c609df058d68968f9f61dd52a6df8a14aee3052424660fdf741 | 2 (1 reversed) |
| 2688 words (label g) | https://aeb.win.tue.nl/codes/cwc/d8/i28.11 | 2026-12-15T01:29:09Z | 200 | Mon, 19 Apr 2010 00:40:13 GMT | 199 | 0cb72c84e49197be7e837c8ed884d0887c27090432d20cce14e910c20d4ec5a9 | 1 (2 reversed) |

The 3842-word file is plain 0/1 rows; the 3832-word file is hexadecimal rows, read as 28-digit binary expansions; i28.11 is two generating permutations and orbit representatives, expanded to 2688 words. None of them is used in the construction or copied into this package. The 3879-word start code shares 1 word with the 3842-word code (2 reversed), 2 with the 3832-word code (1 reversed) and 1 with i28.11 (2 reversed). These counts compare the files as written; they do not test equivalence under coordinate permutations.

## Other claims on the same cell in this repository

Read through the GitHub API at 2026-12-18T11:00:13Z:

- Pull request #1369, "[claim] constant-weight-codes: A(28,8,11) >= 3838 (table 3832)", by Benjamin Meadows, opened 2026-12-08T03:54:48Z, open (draft, not merged). 3838 words. The object has 50 more words and shares 2 words with it (2 reversed).
- Pull request #440, "[claim] constant-weight-codes: A(28,8,11) >= 3802 (table 3791)", by calgulbenkian, opened 2026-10-18T18:18:55Z, closed 2026-11-15T21:25:21Z, not merged.
- TROPHY_CASE.md row 18 on the main branch: "A(28,8,11) ≥ 3785 (explicit code)", from the repository's first release of 2026-10-12, file known-knowns/bigger-codes/codes/A28_8_11_3785.txt (3785 words). The object shares 1 word with it (2 reversed).

GitHub searches of the repository's pull requests for "28,8,11" returned only #1369 and #440, and a search for each of the numbers 3879 to 3889 found no claim on this cell. The 3887-word code that is the start of stage 2 here (how-we-built-it/stage1-3887words.txt) was not claimed in this repository; the object has 1 more word and shares 3811 words with it.
