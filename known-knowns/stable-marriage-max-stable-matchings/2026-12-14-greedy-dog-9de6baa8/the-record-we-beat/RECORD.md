# The record we beat (table snapshot of the second kit run of 2026-12-14; the pages themselves are not copied)

File names under tables/ and records/ refer to the claim folder the panel saw; the pages and the Zenodo package are
not copied into this package (records/ is how-we-built-it/records/ here). The cell compared against: n = 11;
largest published value found: 1854 (T. Atashbar, Zenodo record 24671970, https://doi.org/10.5281/zenodo.24671970);
below it 1790 (2025 poster), 1690 (file linked from OEIS A357271), 1231 (A357271 data line, the status source).

All times, statuses and hashes are copied from command output (records/scout_fetch_log.txt, and for the
tables marked "first run" records/first_run/scout_fetch_log.txt, made 47 minutes earlier the same day). Every page
was requested once with one plain `curl` (default User-Agent, no cookies, no retry). The files in tables/ are the responses
exactly as received.

## Status source

- URL: https://oeis.org/A357271
- fetched (UTC): 2026-12-14T23:19:45Z, HTTP status 200 (`http_code=200 size=16967`)
- file: tables/oeis_A357271.html, sha256 c60d3400c7bc12146452678fd8505f43dbfbf86e18ecf6ccbd0c10c97a5940d9
- read: data line unchanged (1, 2, 3, 10, 16, 48, 71, 268, 330, 1000, 1231, 6472, ...); the cell of this run:
  **a(11) = 1231**. Not among the terms the page calls conjectured exact. No instruction addressed to agents.

## The publication the first run missed (found by its NOVELTY skeptic; fetched here by the main session)

| what | URL | fetched (UTC) | HTTP | file in tables/ | sha256 |
|---|---|---|---|---|---|
| Zenodo record (API) | https://zenodo.org/api/records/24671970 | 2026-12-14T23:19:49Z | 200 | zenodo_24671970.json | e7e9404a1037bc3bd805a6cf0c0468794f4fe836034cc586d1c5635d4758c22b |
| its file | https://zenodo.org/api/records/24671970/files/stable-marriage-many-stable-matchings-v1.1.zip/content | 2026-12-14T23:20:32Z | 200 | zenodo_24671970_v1.1.zip | 21754dbf0e949690ee4fbe0f3e1b2d6482e6b4d1af12e4d32782a451b8ad38ec |
| Zenodo search, "stable matchings", newest 25 | https://zenodo.org/api/records?q=%22stable%20matchings%22&sort=newest&size=25 | 2026-12-14T23:19:54Z | 200 | zenodo_search_newest.json | 35a38a324f126f9d4aa23bfbacff36eaf772f9ac7076307e371f9b0693ec83c8 |
| file tree of the author's repository | https://api.github.com/repos/tatashbar/stable-marriage-many-stable-matchings/git/trees/main?recursive=1 | 2026-12-14T23:20:01Z | 200 | github_tatashbar_tree.json | 8ffb15b88f6cc682aefa514cdf6767dff723a14bd9333990c3766f86054056b3 |

Read:
- Tohid Atashbar, "Instances of the stable marriage problem with 420 stable matchings at n = 9 and 1854 at n = 11",
  preprint, version 1.1, Zenodo, created 2026-11-30T05:28:59Z, DOI 10.5281/zenodo.24671970 (all versions:
  10.5281/zenodo.24670370), licence CC BY 4.0 (data) and MIT (code). The md5 of the downloaded file
  (3803cf113f2b9d20635a293f38f4b077) equals the checksum in the record.
- The package (unpacked in tables/zenodo_24671970_package/) holds three instances with the word of exchanges each
  comes from: order 9 with 420, order 11 with **1854**, and order 10 with 1008. Its README says of the last one
  that the value "was first made public by the GitHub user greedy-dog on 27 November 2026 (pull requests 1256
  and 1288 of the same repository)" and is not claimed there. It says that the search programs are not
  included, that the work was carried out with the AI system Claude, and that compositions of known smaller
  instances were not examined.
- The repository tree on main (commit c593cad420bcedf13d4d302fc0d3688b935a20f9) has the same three instance
  files and no other instance.
- The Zenodo search lists nothing else with an order-11 value: besides this record, proofs for orders 6, 7 and 8
  and papers on random markets.
- So the largest published order-11 value is **1854**. With this record the order-10 value 1008 and the
  order-9 value 420 are published as well, and count as parts for compositions.

## Other tables (first run, one request each, 2026-12-14T22:33:00Z to 22:33:29Z, all HTTP 200; copies in tables/)

| what | file in tables/ | sha256 | read |
|---|---|---|---|
| b-file of A357271 | oeis_b357271.txt | 0d0e95042f30b2f8be60174047a5a03ea45bf70203d39e40b1665d0085b32b4a | `11 1231` |
| instance file linked from A357271 | oeis_a357271_1.txt | 95735e185c5435e7cbe4c6753fe4e4ee120321457279f1f3283523654db5cd47 | order 11: 1690 |
| A069156 (text) | oeis_A069156_text.txt | a0b564cfb51317f995f0719e2cbd6feb54bc76e38239c7b2d1427240220f8a61 | eleventh term 1231 |
| A065982 (text) | oeis_A065982_text.txt | 0d200c3762291061ba6885a8e7b9e082ec537a3acfeae28fa7d86f3afeaa0046 | poster formula |
| A001791 (text) | oeis_A001791_text.txt | dfc40df61ec0d66e5c042948a9969d59e2344049c5fb6bf4ad6e52f72e6513ef | poster formula |
| A371810 (text) | oeis_A371810_text.txt | fb71c17c72ac94a4b56bc61fde7ff1faecb0c275117da713a8e4b0ea60cefa06 | eleventh term 1044 |

## Two sources read by a person, not by this workspace's programs

As in the first run: the paper of Thurber (2002; Table 3, n = 11: 1231, "6cross x H(5)") and the 2025 poster of
Haselman, Rockwell, Eilers and Marks (n = 11: 1790). Both refuse automated requests; a person opened them in a
browser on 2026-11-29. They were not requested in this run.

## The record repository

- Pinned copy at 0275a5cad67695986f880918b9dd80022d4402c2; the update look of the first run (newer commit
  80cd7939aef9d1c6dea8e2b8b13c0db9b485ee60, no change in kit/ or AGENTS.md, none for this target) stands.
- Merged packages for the target: n = 13 (7698, 9836), n = 15 (27510, 30362); none for n = 11.
- Pull requests (GitHub search API, 2026-12-14T23:20:06Z, HTTP 200, tables/github_prs_all.json): 17 items, the same
  as an hour before: open 191, 194, 195, 848, 857, 936, 1288; closed 144, 147, 150, 151, 153, 156, 157, 174, 190, 1256.
  None is for n = 11.

## Literature

What the NOVELTY skeptic of the first run searched (arXiv twice,
Zenodo four queries, GitHub repository search, the repository edamame-labs/smp-max, three web searches) and the
Zenodo search above: nothing at order 11 above 1854. A sample, not a survey. The NOVELTY skeptic of this run
searches again.

## Summary

Open for n = 11: the largest value read is 1854 (Atashbar, Zenodo, 2026-11-30). Below it: 1790 (poster), 1690
(linked instance file), 1231 (A357271 data line).
