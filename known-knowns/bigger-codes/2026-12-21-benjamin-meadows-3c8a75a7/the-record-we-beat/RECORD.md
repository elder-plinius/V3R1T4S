# The record we beat: A(28,8,12)

Fetched with one plain curl request. Times are UTC.

| item | value |
|---|---|
| URL | https://aeb.win.tue.nl/codes/Andw.html |
| fetched (UTC) | 2026-12-21T22:19:50Z |
| HTTP status | 200 |
| Date header | Mon, 21 Dec 2026 22:19:50 GMT |
| Last-Modified header | Mon, 21 Dec 2026 20:43:07 GMT |
| ETag header | "20ab5-6632ae7bd20d4" |
| Content-Length header | 133813 |
| sha256 of the fetched page | c08a2b7e80945bbfd90e19de81ec8d0a4d3dc8401b814a1ab027c1ef122e9aaf |

## Extracted cell

Section "Bounds on A(n,8,w)", row n = 28, column w = 12 (the table lists w <= n/2; the mirror cell A(28,8,16) is not listed separately). The cell as it appears in the page source:

```
<td><a href="cwc/d8/a28.8.12.4962H">4962</a><sup>Pl</sup>-17008<sup>KT</sup></td>
```

Lower bound **4962** (label Pl; the page's entry for that label reads "Pliny the Liberator (elder-plinius), emails, 2026-10-13,16, with 30 new codes."), upper bound **17008** (label KT: Hyun Kwang Kim and Phan Thanh Toan, Improved Semidefinite Programming Bound on Sizes of Codes, arXiv:1212.3467). The 4968-word code of this package exceeds the lower bound by 6 words.

## Codes named in this package (none is copied into it)

| code | URL | fetched (UTC) | HTTP status | Last-Modified | Content-Length | sha256 | words shared with the object (as written; with the hosted file's coordinates reversed) |
|---|---|---|---|---|---|---|---|
| 4962 words, Pliny the Liberator (label Pl), hexadecimal rows | https://aeb.win.tue.nl/codes/cwc/d8/a28.8.12.4962H | 2026-12-21T22:19:51Z | 200 | Sat, 17 Oct 2026 05:47:12 GMT | 39705 | d228596a2b65c0af68b81a290139a442959b0d3180ef9a77e15aed0c2713eb4f | 4083; 223 |
| 4927 words, the table's earlier code for this cell (polished from the group code of Nurmela, Kaikkonen and Östergård, label Nu, by the table page's note), hexadecimal rows; the code the 4962-word code was built from | https://aeb.win.tue.nl/codes/cwc/d8/a28.8.12.4927H | 2026-12-21T22:39:48Z | 200 | Sat, 10 Apr 2010 09:35:30 GMT | 39425 | b2dc980a8b265c13f28f8bccacf3c8be8b6dfb407d41c2ba8bd95e4afceece5c | 3848 (and 3901 of the 4962-word code's words) |

Hexadecimal rows are read as 28-digit binary rows (each number's binary expansion, padded on the left to 28 digits). The start file of the search for this code (`../inputs/starts/table-cw-28-8-12-4962.txt` in how-we-built-it/logs/lineage.tsv, sha256 02553ea43f9584446414c23dc611e751cbfb6a8f037e0c115d30aae43e6c5341) is the hosted 4962H file with each hexadecimal number written as its 28-digit binary expansion, in the same order; this conversion reproduces that start file byte for byte, and it is also byte for byte this repository's file known-knowns/bigger-codes/codes/A28_8_12_4962.txt (same sha256).

The included start code how-we-built-it/start-4967words.txt (4967 words, our own) shares 4205 words with the object and 4081 with the hosted code (221 with its coordinates reversed). The 4965-word code of our earlier claim, pull request #1511 (object sha256 65045bc3a9d0524c9077a4671aa8ec9da1acb41d67c971e4e23ca7beff16e220), shares 4192 words with the object.

## Other claims and public codes for the same cell

On the main branch (commit f74d96a764569e8c1b6c59984784c593bca07cc4) the only entry for this cell is row 19 of TROPHY_CASE.md, A(28,8,12) >= 4962 (the code known-knowns/bigger-codes/codes/A28_8_12_4962.txt, the same words as the table's 4962-word code). The only pull request that names A(28,8,12) or its mirror A(28,8,16) is our own #1511 (A(28,8,12) >= 4965, open as a draft), which this claim supersedes: a search of the repository's pull requests and issues for "A(28,8,12)", "A(28,8,16)", "28,8,12" and "28,8,16" returned only #1511, and of the pull requests whose title contains "constant-weight" only #1511 names either cell (read 2026-12-21T22:19:52Z).

Echols (arXiv:2608.13906) and Lysenstøen (arXiv:2607.19550) list no value for A(28,8,12) or A(28,8,16). The public repository https://github.com/DenysPiven/constant-weight-codes holds codes/d8/a28.8.12.4965.txt (added 2026-12-21, sha256 e7283027f5e8a762323f5d00c2d3027b8628e2e29ca7b0bc04fc4d10012de5e3, hexadecimal rows), whose metadata file credits Benjamin Meadows and links pull request #1511; read as 28-digit binary rows it is the same set of 4965 words as the object of #1511, so it is the code this claim supersedes, not a third-party code. No other code for this cell was found in that repository or in https://github.com/thibaud360/constant-weight-codes, https://github.com/RafaTyro/Constant-weight-code-records or https://github.com/masoud-al/constant-weight-codes (file lists read through the GitHub API), and a Zenodo search for "A(28,8,12)" returned no record.
