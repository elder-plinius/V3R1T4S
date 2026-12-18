# The record we beat: A(28,8,12)

Fetched with one plain curl request. Times are UTC.

| item | value |
|---|---|
| URL | https://aeb.win.tue.nl/codes/Andw.html |
| fetched (UTC) | 2026-12-18T17:33:23Z |
| HTTP status | 200 |
| Date header | Fri, 18 Dec 2026 17:33:24 GMT |
| Last-Modified header | Fri, 18 Dec 2026 15:22:49 GMT |
| ETag header | "20a73-662ea14b47885" |
| Content-Length header | 133747 |
| sha256 of the fetched page | e7450c8398f353d85f226b2d157167e0a1e7eb29542253a388bb5b9e9d1bdfe2 |

## Extracted cell

Section "Bounds on A(n,8,w)", row n = 28, column w = 12 (the table lists w <= n/2; the mirror cell A(28,8,16) is not listed separately). The cell as it appears in the page source:

```
<td><a href="cwc/d8/a28.8.12.4962H">4962</a><sup>Pl</sup>-17008<sup>KT</sup></td>
```

Lower bound **4962** (label Pl; the page's entry for that label reads "Pl: Pliny the Liberator (elder-plinius), emails, 2026-10-13,16, with 30 new codes."), upper bound **17008** (label KT: Hyun Kwang Kim and Phan Thanh Toan, Improved Semidefinite Programming Bound on Sizes of Codes, arXiv:1212.3467). The 4965-word code of this package exceeds the lower bound by 3 words.

## Codes named in this package (none is copied into it)

| code | URL | fetched (UTC) | HTTP status | Last-Modified | Content-Length | sha256 | words shared with the object (as written; with the hosted file's coordinates reversed) |
|---|---|---|---|---|---|---|---|
| 4962 words, Pliny the Liberator (label Pl), hexadecimal rows | https://aeb.win.tue.nl/codes/cwc/d8/a28.8.12.4962H | 2026-12-18T17:33:25Z | 200 | Sat, 17 Oct 2026 05:47:12 GMT | 39705 | d228596a2b65c0af68b81a290139a442959b0d3180ef9a77e15aed0c2713eb4f | 4131; 224 |

Hexadecimal rows are read as 28-digit binary rows (each number's binary expansion, padded on the left to 28 digits). The start file of the search for this code (`../inputs/starts/table-cw-28-8-12-4962.txt` in how-we-built-it/COMMANDS.md, sha256 02553ea43f9584446414c23dc611e751cbfb6a8f037e0c115d30aae43e6c5341) is the hosted 4962H file with each hexadecimal number written as its 28-digit binary expansion, in the same order; this conversion reproduces that start file byte for byte, and it is also byte for byte this repository's file known-knowns/bigger-codes/codes/A28_8_12_4962.txt (same sha256).

The included start code how-we-built-it/start-4964words.txt (4964 words, our own) shares 4339 words with the object and 4159 with the hosted code (227 with its coordinates reversed).

## Other claims and public codes for the same cell

The only entry in this repository for this cell is row 19 of TROPHY_CASE.md, A(28,8,12) >= 4962 (the code known-knowns/bigger-codes/codes/A28_8_12_4962.txt, the same words as the table's 4962-word code); the object has 3 words more. No pull request names this cell or its mirror cell A(28,8,16): a search of the repository's pull requests and issues for "A(28,8,12)", "A(28,8,16)" and "28,8,12" returned none, and none of the 140 pull requests whose title contains "constant-weight" names either cell. Main branch read at commit f74d96a764569e8c1b6c59984784c593bca07cc4.

Echols (arXiv:2608.13906) and Lysenstøen (arXiv:2607.19550) list no value for A(28,8,12) or A(28,8,16). No code for this cell was found in the public repositories https://github.com/DenysPiven/constant-weight-codes, https://github.com/thibaud360/constant-weight-codes, https://github.com/RafaTyro/Constant-weight-code-records or https://github.com/masoud-al/constant-weight-codes (file lists read through the GitHub API), and a Zenodo search for the cell returned no record (read 2026-12-18T17:33:26Z).
