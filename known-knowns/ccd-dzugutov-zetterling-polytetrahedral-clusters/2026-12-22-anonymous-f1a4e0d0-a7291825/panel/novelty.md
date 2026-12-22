# Novelty Review: modified-Dzugutov N = 223

context: subagent (fresh self context)

## Verdict Summary

`object/mdz_223.xyz` (sha256 `a7291825c0ac403c3798b6ccd57f41b54d054eb9bd97d9924eed871c04482e8e`) achieves energy `-593.9241448883` (`-593.924144888255` in `CLAIM.md`), strictly beating the live Cambridge Cluster Database (CCD) `N = 223` table entry (`-590.518248`) by `3.405897`, the lowest known public `N = 223` structure (`data/tv_223.xyz`, `-590.7858464717`) by `3.138298`, and all tested trivial edits of posted, public, and neighbouring-cell objects by at least `0.754513` in our independent checks (`0.511200` including `CLAIM.md`'s 180 s lattice-search bars in `data/edit_bars_223.txt`).

Google Scholar was **not** searched (no programmatic access); accordingly, only the disclosed partial win `p1` (`N in 101..250`), not the full criterion, is supported.

## 1. Live Primary Table and Status Page Checks

Each primary URL was fetched once directly (`User-Agent: V3R1T4S-research-agent (curl)`), with no retries:

- **Status page**: `https://www-wales.ch.cam.ac.uk/~wales/CCD/jon/structures/Dzugutov.html`
  - UTC fetch time: `2026-12-22T12:46:35Z`
  - HTTP status: `200` (`Last-Modified: Mon, 23 Feb 2026 08:30:18 GMT`)
  - sha256: `80789f7bb6b5b54307f9bb53a025ec3c54430fcb30bdcd272cfba8921b7367ad` (byte-identical to `data/Dzugutov.html`)
- **Table page**: `https://www-wales.ch.cam.ac.uk/~wales/CCD/jon/structures/mDzugutov/table.html`
  - UTC fetch time: `2026-12-22T12:46:36Z`
  - HTTP status: `200` (`Last-Modified: Thu, 25 Jul 2024 14:43:56 GMT`)
  - sha256: `68d9e0face9713fba7cb3cf45d447a0c26ea5a6e9a3c72436419dbcb3ac82c2f` (byte-identical to `data/mDzugutov_table.html` and `data/mDzugutov_table_refetch.html`)
  - Live `N = 223` row value: `-590.518248` (point group `C_1`)
- **Posted `N = 223` point file** (`data/mDzugutov_all.tar`, member `223`):
  - Raw energy: `-590.5182477602` (`|g| = 9.97e-4`)
  - Relaxed energy (L-BFGS-B): `-590.5182477878` (`|g| = 4.08e-6`; polishing lowers energy by `2.76e-8 < 1e-4`, so it does not polish lower by `> 1e-4`).

## 2. Literature, Code, Releases, PRs, and Repository Knowledge

- **arXiv API** (`search_query=all:Dzugutov`, fetched `2026-12-22T12:46:50Z`, HTTP `200`, 36 entries): 3 papers appear in the last 24 months (`arXiv:2611.32273v1` on `2026-11-24`, `arXiv:2511.18879v2` on `2025-11-24` updated `2026-01-13`, `arXiv:2412.03726v1` on `2024-12-04`). None report finite modified-Dzugutov cluster minima or `N = 223`.
- **Google Scholar**: Not searched (no programmatic access). `CLAIM.md` discloses this and claims only partial win `p1` (`N in 101..250`), not the full criterion.
- **Zenodo API** (`q=dzugutov`, fetched `2026-12-22T12:47:43Z`, HTTP `200`, 4 records total):
  - `10.15802/stp2014/23779` (`2014-04-25`): unrelated materials PDF.
  - `10.5281/zenodo.23775350` (`2026-10-29`): modified-Dzugutov `N = 74, 134, 177, 186` (no `223`).
  - `10.5281/zenodo.24760235` (`2026-12-02`, archive `cluster-minima-2026-v1.0.zip`): includes modified-Dzugutov `N = 222` (`data/tv_222.xyz`, `-588.5149298343`) and `N = 223` (`data/tv_223.xyz`, `-590.7858464717`). Claimed `object/mdz_223.xyz` beats `data/tv_223.xyz` by `3.138298`.
  - `10.5281/zenodo.25502317` (`2026-12-21`): modified-Dzugutov `N = 74, 97, 98, 99, 103, 134, 177, 188, 241` (no `223`).
- **GitHub repositories and releases** (`q=dzugutov`, fetched `2026-12-22T12:46:54Z` and `12:47:46Z`, HTTP `200`, 2 repositories):
  - `cluster-minima-2026` (updated `2026-12-02`): 1 release (`v1.0`) with `0` additional release assets; repository tree contains 42 `mDzugutov_*.xyz` files including `222` and `223` (matching Zenodo `10.5281/zenodo.24760235`).
  - `quantavane-cluster-records` (updated `2026-12-12`): `0` releases; tree contains `mdz_204`, `mdz_205`, `mdz_206`.
- **Target repository PRs and releases** (`elder-plinius/V3R1T4S`, fetched `2026-12-22T12:46:54Z`–`12:47:49Z`, HTTP `200`):
  - Releases: `0` (`[]`).
  - Open PRs matching `dzugutov` / `polytetrahedral`: `#375` (mDz `74, 134, 177, 241`), `#1512` (mDz `138`), `#1525` (mDz `195`, copy in `data/public_same_author_195.xyz`), `#1524` (mDz `231`, copy in `data/public_same_author_231.xyz`), `#1530` (mDz `246`, copy in `data/public_same_author_246.xyz`).
  - Closed PRs: none matching `dzugutov`, `mDz`, or `polytetrahedral`. No open or closed PR exists for modified-Dzugutov `N = 223`.
- **Repository knowledge** (`TROPHY_CASE.md` and `known-knowns/`):
  - `TROPHY_CASE.md` contains 53 rows across unrelated problem families (degree-diameter graphs, constant-weight codes, matrix multiplication, Lehmer's totient problem, VNN-COMP 2026, RobustBench CIFAR-100, cipher commitments) and zero Dzugutov cluster entries. `known-knowns/` is not present in the checkout.

## 3. Structural Comparison and Independent Trivial-Edit Tests

### Structural Motif and Row Weakness
- `object/mdz_223.xyz` is a Frank-Kasper A15 square-tiling packing (`Z12: 47, Z13: 0, Z14: 47, Z15: 8, Z16: 0`, `Rg = 2.987`, `190/223` atoms matched to bulk A15 within `0.30` via `code/align_crystal.py`, `6` columns forming `2` edge-sharing squares and `0` triangles via `code/tile_id.py`).
- By contrast, both posted `223` (`Z12: 75, Z13: 20, Z14: 1, Z15: 1, Z16: 16`, `Rg = 3.048`) and `data/tv_223.xyz` (`Z12: 74, Z13: 20, Z14: 2, Z15: 0, Z16: 16`, `Rg = 3.056`) sit in a different packing basin. Thus the published `N = 223` row is weak relative to A15-derived clusters, though naive spherical bulk-A15 carves (5 shift centers x 3 scales, `N = 223`) relax only to `-585.9863533986`, well above `-593.9241448883`.

### Trivial-Edit Reachability to `N = 223` (Independent Runs vs Claimed `-593.9241448883`)
All energies below were evaluated and relaxed independently with L-BFGS-B (`gtol <= 1e-6`, final bests `1e-9..1e-10`) under the CCD modified-Dzugutov potential:

1. **Posted CCD neighbours (`data/mDzugutov_all.tar`) and public `N = 222..223` (`data/tv_222.xyz`, `data/tv_223.xyz`)**:
   - Posted `223` relaxed: `-590.5182477878` (`+3.405897` above claim)
   - `data/tv_223.xyz` relaxed: `-590.7858464717` (`+3.138298` above claim)
   - Posted `224` (`-593.2278706726`): exhaustive all `224` single-atom deletions + relax: best `-590.5182477878` (`+3.405897` above claim)
   - Posted `225` (`-596.1716932438`): beam-8 (top 25 high-energy atoms/step) 2-atom deletions: best `-590.0075606173` (`+3.916584` above claim)
   - Posted `226` (`-599.2091069674`): beam-8 (top 25 high-energy atoms/step) 3-atom deletions: best `-590.0075606173` (`+3.916584` above claim)
   - Posted `222` (`-588.3668809687`): 150 surface-site 1-atom additions + relax: best `-588.9483482359` (`+4.975797` above claim)
   - `data/tv_222.xyz` (`-588.5149298343`): 150 surface-site 1-atom additions + relax: best `-589.3176583140` (`+4.606487` above claim)
   - `data/tv_223.xyz`: 1-atom relocation (top 10 high-energy deletions x 25 outer sites): best `-589.3176583140` (`+4.606487` above claim)

2. **Open PR neighbours (`data/public_same_author_195.xyz` [PR #1525], `231` [PR #1524], `246` [PR #1530])**:
   - `data/public_same_author_231.xyz` (`-616.7714560237`, `5` columns, `1` triangle, `1` square; `169/223` overlap within `0.30` with `object/mdz_223.xyz`):
     - Radial COM 223-cut + relax: `-592.5500206960`
     - Best atom-centered 223-ball cut (over all 231 centers) + relax: `-593.1696316780` (`+0.754513` above claim)
     - Greedy highest-atom-energy 8 deletions + relax: `-591.9408869665`
     - One-shot drop 8 highest-atom-energy + relax: `-591.9393473291`
     - Beam-5 (top 12 high-energy atoms/step) 8 deletions: `-592.0987700126`
   - `data/public_same_author_246.xyz` (`-658.3523668105`, `9` columns, `0` triangles, `4` squares; `210/223` overlap within `0.30` with `object/mdz_223.xyz`):
     - Note on the `210/223` overlap: both structures are A15 square-tiling packings (`4` squares in `246` vs `2` squares in `mdz_223.xyz`). Under rigid superposition of `object/mdz_223.xyz` onto `data/public_same_author_246.xyz`, nearest-neighbor mapping yields `219` unique indices with maximum pair distance `1.057`, confirming `object/mdz_223.xyz` is not a pure deletion subset of `data/public_same_author_246.xyz`.
     - Radial COM 223-cut + relax: `-588.8791423999`
     - Best atom-centered 223-ball cut (over all 246 centers) + relax: `-592.3245807326` (`+1.599564` above claim)
     - Best planar half-space 223-cut (100 Fibonacci directions) + relax: `-591.5333154169`
     - Greedy highest-atom-energy 23 deletions + relax: `-590.0181626778`
     - One-shot drop 23 highest-atom-energy + relax: `-586.1068413778`
     - Beam-5 (top 12 high-energy atoms/step) 23 deletions: `-590.8734651076`
   - `data/public_same_author_195.xyz` (`-515.4437403990`, `4` columns, `2` triangles, `0` squares):
     - Greedy 28-atom surface growth: `-531.7248238796`

3. **Disclosed unsubmitted / unpanelled objects (`data/unsubmitted_same_author_*`)**:
   - `data/unsubmitted_same_author_mdz_223.xyz` (`N = 223`): `-591.4803992172` (`+2.443746` above claim).
   - Best atom-centered 223-ball cuts and greedy deletions from `data/unsubmitted_same_author_mdz_241.xyz` (`-590.9194768557`), `data/unsubmitted_same_author_mdz_249.xyz` (`-589.5499727749`), `data/unsubmitted_same_author_unpanelled_241` (`-591.4420074684`), and `data/unsubmitted_same_author_unpanelled_249` (`-591.3566041038`) all remain `>= 2.48` above `-593.9241448883`.

No tested trivial edit from any posted, public, or disclosed object reaches `-593.9241448883`; the closest independent trivial cut is `+0.754513` higher (and `CLAIM.md` / `data/edit_bars_223.txt` also disclose 180 s lattice searches seeded from subset cuts reaching at best `-593.41294448`, still `+0.511200` higher).

pass: true
