# NOVELTY skeptic review: modified-Dzugutov N = 138

context: fresh independent Grok Bot (Newton) skeptic subagent session launched separately from discovery and packaging on 2026-12-18 (read-only audit of the bundle)

# Skeptic 3 (novelty) review: modified-Dzugutov N = 138, E = -353.652112900508

Bundle: `known-knowns/ccd-dzugutov-zetterling-polytetrahedral-clusters/2026-12-18-jawfish5-gif-42d9442c` (read only; nothing in the bundle was edited).
Review run: 18 Dec 2026, 19:53–19:56 UTC (12:53–12:56 PM MST). Reviewer: Skeptic 3 (`novelty`), fresh context.

## Verdict: CONFIRMED

I found no live public source that lists a modified-Dzugutov N = 138 structure below the Cambridge Cluster Database (CCD) value of -353.530975. So -353.652112900508 (0.121138 below the table) looks novel as of this check. This is a best-effort search, not an exhaustive one (see Limits).

## What the bundle says

- `the-record-we-beat/TABLE.md`: the live CCD modified-Dzugutov table, fetched 2026-12-18T19:12:49Z, sha256 68d9e0fa...2c2f, Last-Modified 25 Jul 2024 14:43:56 GMT. The N = 138 cell is -353.530975 (C1). The posted points file recomputes to -353.530975423400 and polishes to -353.530975473714.
- `the-record-we-beat/PRIOR_ART.md` (checked about 19:00–19:15 UTC): lists Nguyen's dataset (Zenodo 10.5281/zenodo.24760234, GitHub commit 7d9294e, 42 mDzugutov sizes, no 138), V3R1T4S PR #375 (mDzugutov improvements at 74, 134, 177, 241; its audit row for mDzugutov_138 matches the table), Olivier's Zenodo 10.5281/zenodo.23775350 (mDzugutov 74, 134, 177, 186), DataCite, arXiv, and the absence of an accepted known-knowns entry. It does **not** mention a fourth public source that I found (Quantavane, below). That source does not cover N = 138.

## Independent live checks

1. **CCD live table.** `https://www-wales.ch.cam.ac.uk/~wales/CCD/jon/structures/mDzugutov/table.html`, fetched 18 Dec 2026 about 19:54 UTC: HTTP 200, Last-Modified Thu, 25 Jul 2024 14:43:56 GMT, sha256 `68d9e0face9713fba7cb3cf45d447a0c26ea5a6e9a3c72436419dbcb3ac82c2f` (same as the bundle). Row N = 138 reads `-353.530975 C1`. The Dzugutov status page (Last-Modified 23 Feb 2026) still only invites improvements by email and lists none.
2. **V3R1T4S PRs and issues.** GitHub search API, `repo:elder-plinius/V3R1T4S dzugutov`: 1 hit, PR #375 (open, opened 2026-10-18T05:19:58Z, last updated 2026-11-07T04:47:11Z). Searches for `mDzugutov`, `quantavane`, `Canli`, `Nguyen` and `Olivier` turned up no other Dzugutov claim. A search for `138` returned only unrelated PRs. In PR #375's object JSON (`dzugutov_zetterling_20_records_and_502_audit.json`, at the PR head), the 20 new records are mDzugutov 74, 134, 177, 241 plus Z1/Z2 sizes. Its audit row `mDzugutov_138` records `recomputed_raw_energy -353.5309754233996`, which matches the table, so it is not an improvement. None of the 7 PR comments mentions 138.
3. **`https://v3r1t4s.org/data.json`** (built 2026-12-18T13:00:55Z, commit f74d96a76456): `ccd-dzugutov-zetterling-polytetrahedral-clusters` appears only in the open `ku` (known-unknowns) list. The `feed` (383 entries), `board`, `news` and `counts` contain no Dzugutov result, so no accepted result exists. The public repo's `known-knowns/` listing has no directory for this target (HTTP 404).
4. **Nguyen, GitHub `Thanh-Van-2001/cluster-minima-2026`.** The default branch is `master`, not `main` (the `commits/main` query returns 422). Latest `master` is `7d9294e7dc`, committed 2026-12-02T19:55:31Z ("Add the Zenodo DOI"). The repo was last pushed 2026-12-02T19:55:33Z, and it has 2 commits, 1 branch, tag v1.0, 0 forks and 0 issues. The tree at `master` has 42 `xyz/mDzugutov_*.xyz` files, including 136, 137 and 142, and **no 138**. `minima.csv` has 42 mDzugutov rows with the same sizes and no 138. `overlap.csv` has no 138 row.
5. **Nguyen, Zenodo.** The Zenodo API returned HTTP 403 to this box, so I checked DataCite instead. `10.5281/zenodo.24760234` and `.24760235` are both version v1.0, created 2026-12-02T19:44:47Z and updated 2026-12-02T19:44:48Z. No later version is registered.
6. **Olivier, Zenodo `10.5281/zenodo.23775350`** (DataCite description, created 2026-10-29): modified-Dzugutov sizes 74, 134, 177 and 186 only. No 138.
7. **Additional source not in the bundle: `arhancanli/quantavane-cluster-records`** (created and pushed 2026-12-12T13:23Z, single commit 81cddaf). It claims seven lower-energy CCD structures: modified Dzugutov **204, 205, 206** and Gupta Na 307, 359, 360, 365. `records.tsv` lists only those. A clone of the repo has no occurrence of "138". It does not affect N = 138, but the bundle's prior-art note should cite it for completeness.
8. **arXiv API** (`https://export.arxiv.org/api/query`): `all:Dzugutov` gives 36 results, the newest being 2611.32273 (24 Nov 2026, microphase separation). `all:"modified Dzugutov"` gives 1 result (2511.18879, glass dynamics). `all:Dzugutov AND all:minima` gives 4 results, all from 2000–2008. `all:"353.530975"` gives 0 results. None of these is a table of cluster minima newer than the CCD.
9. **DataCite** searches for `dzugutov`, `putative global minima clusters` and `Cambridge Cluster Database minima`: the only cluster-minimum datasets for modified Dzugutov are Nguyen (2–3 Dec 2026) and Olivier (29 Oct 2026). The CLSS dataset (Zenodo 23466236) does not mention Dzugutov.
10. **Web search** for `"353.530975"`, `"mDzugutov" 138`, `"modified Dzugutov" 138 cluster` and `Dzugutov cluster global minima 2026 lower energy` returned only irrelevant pages or the 2000 Doye–Wales paper. No competing N = 138 structure turned up.

## Limits

- Zenodo's own API returned 403, so Zenodo version history was checked through DataCite metadata only.
- GitHub code search needs authentication and was not used. Repository search was used instead.
- Unpublished results, such as anything emailed to the CCD keepers but not posted, cannot be ruled out.
- Google Scholar was not crawled directly.

## Recommendation

Novelty is confirmed. Before submission, add `arhancanli/quantavane-cluster-records` (12 Dec 2026; mDzugutov 204–206) to `PRIOR_ART.md` so the prior-art list is complete. Changing SHA256SUMS would follow from that edit, so it is the bundle owner's call. I did not edit the bundle.

pass: true
