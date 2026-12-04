# cage-upper-bounds: [2,11;6]-mixed graph on 450 vertices, below the Table 1 bound 480 (partial win p2)

## What

Under the forward-arc cycle convention that the source paper's table uses, the object is a connected [2,11;6]-mixed graph on 450 vertices (every vertex 11 edges, 2 in-arcs, 2 out-arcs, girth exactly 6), which is a partial win p2 against the listed upper bound 480 for [2,11;6] in arXiv 2506.20003 Table 1, and not a cage record.

The object is `object/mixed_z2_r11_g6_N450.json` (sha256 2c7b60282a1cf2cb4de947f8aa0554577cc57874f1d7c547ce6f1a90e05d8fb6). The sentence above is quoted word for word from `panel/gate.md`.

## Check it yourself

From this package folder, run:

```sh
sh verify-it-yourself/run_checks.sh
```

- **Requirements**: `python3` 3.8 or later, standard library only.
- **Rough laptop time**: about 28 seconds (measured on the packager's laptop).
- **Expected last line**: `ALL CHECKS PASS`

The script first checks every file in `object/` against `SHA256SUMS`, then runs the standalone checker and a negative control.

## Compared to

| Source | Cell | Listed value | Ours | URL | UTC fetch time |
|---|---|---|---|---|---|
| arXiv:2506.20003, Table 1 (New upper bounds on the order of mixed cages of girth 6) | [2,11;6] upper bound | 480 | **450** | https://arxiv.org/html/2506.20003 | 2026-10-19T05:27:04Z |
| arXiv:2506.20003, Table 1, lower bound (starred: conditional on a conjecture) | [2,11;6] lower bound | 275* | 450 is above it | https://arxiv.org/html/2506.20003 | 2026-10-19T05:27:04Z |
| arXiv:2401.14768, On Mixed Cages of Girth 6 (source of the 196 entry for [2,7;6]; checked for newer values) | [2,11;6] | no newer value | **450** | https://arxiv.org/html/2401.14768 | 2026-10-19T05:33:30Z |
| arXiv:2610.14110, New mixed cages, bounds and computational results (newest mixed-cage paper found; its girth-6 tables stop at 7 edges, Table 6; its Table 2 row am2 gives 4*11^2 - 4 = 480, the same bar; its row jj4 does not apply, since it would need q = 14, which is not a prime power; its Theorem 3.1 gives the lower bound EB(11,2,6) = 272) | [2,11;6] upper and lower bounds | upper bound 480, lower bound 272 | **450** | https://arxiv.org/html/2610.14110 | 2026-11-28T00:46:19Z |
| Contributor's own closed pull request 105 (same graph), closed unmerged 2026-10-14 | [2,11;6] | n/a (own earlier filing) | **450** | https://github.com/elder-plinius/V3R1T4S/pull/105 | 2026-10-19T04:30:31Z |
| V3R1T4S known-knowns listing (no cage-upper-bounds directory, no merged package) | [2,11;6] | none | **450** | https://github.com/elder-plinius/V3R1T4S | 2026-10-19T05:27:03Z |

The panel's novelty skeptic fetched every source itself (its report is `panel/novelty.md`); the first fetch of the source table and its page sha256 are in `the-record-we-beat/`.

## Not claimed

- This is a partial win p2 only: a graph that beats a live entry of the mixed-cage table. It is not a cage record, and it is not a claim about the cage problem for ordinary regular graphs.
- Girth 6 holds under the forward-arc cycle convention (a cycle may traverse an edge in either direction and an arc only from its tail to its head). Under the direction-blind convention (every arc treated as an undirected adjacency) the girth of the same object is 4, as the checker prints. The panel found that the source table itself uses the forward-arc convention: several of its listed values are impossible under the direction-blind reading (for example 196 is below the Moore bound 222 for an 11-regular girth-6 graph). The paper's Preliminaries do not state the convention outright; the panel inferred it from the table and the proofs.
- The table's lower bound for [2,11;6] (275*) is marked as conditional on a conjecture; 450 lies above it, and nothing is claimed about the lower bound.
- Google Scholar and the Dynamic Cage Survey were not searched. For [2,11;6] the newest paper found (arXiv:2610.14110) gives girth-6 tables only up to 7 edges (Table 6); the bound am2 of its Table 2, 4*11^2 - 4 = 480, the same bar as Table 1 of arXiv:2506.20003; no bound from its row jj4, which would need q = 14, not a prime power; and the lower bound EB(11,2,6) = 272 from its Theorem 3.1. So nothing in that paper is at or below 450.
- Not peer reviewed. It was checked by a three-skeptic panel (panel/) and by the standalone checker shipped here.

## Filing history

This is a refile of the contributor's pull request 105 (the same graph: same S, A0, A1, M; the JSON differs only in list order), closed unmerged on 2026-10-14 in the bulk close of about thirty early PRs during a handoff, not for a defect.

Edited 2026-11-28 at the maintainer's request on the pull request: the entry for arXiv:2610.14110 first said that the paper treats girth 3 and 4 and has no girth-6 entry for these parameters. That was incomplete and is corrected above (re-read from https://arxiv.org/html/2610.14110 on 2026-11-28T00:46:19Z, HTTP 200, sha256 66d6b557684e2238719df361105cbde59861adff3241042df5f16beb47c3fa35; the fetch time in the row is now that of this re-read). The panel's novelty report, `panel/novelty.md`, says the same in two places, which are left as written: the Newer literature item ("I searched its text for the order 450 and for girth 6 entries with 2 arcs and 11 edges and found none"; line 21 as filed) and the Newer sources line ("none with girth 6, 2 arcs and 11 edges"; line 32 as filed). Read both as corrected here: for [2,11;6] the paper gives girth-6 tables only up to 7 edges (Table 6), the bound am2 of 480 (the same bar), no bound from jj4 (q = 14 is not a prime power) and the lower bound EB(11,2,6) = 272 (Theorem 3.1), so nothing in it is at or below 450. The saved excerpt of arXiv:2506.20003 was removed from `the-record-we-beat/`. The object and the checks are unchanged.

## Credits

- **arXiv:2506.20003**, *New upper bounds on the order of mixed cages of girth 6* (https://arxiv.org/html/2506.20003): Table 1, the comparison table and the definitions used; authors are on the arXiv page.
- **arXiv:2401.14768**, *On Mixed Cages of Girth 6* (https://arxiv.org/html/2401.14768): the source of the earlier upper bound for [2,7;6].
- Contributor credit: `calgulbenkian`. The search was run by Gemini (Argon) for the contributor.
