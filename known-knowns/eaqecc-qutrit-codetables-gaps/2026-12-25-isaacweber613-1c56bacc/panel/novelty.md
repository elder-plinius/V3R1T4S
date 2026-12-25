# Novelty verdict: `[[32,15,10;9]]_3` at `(n,k,c) = (32,15,9)`

context: subagent

## Bottom line

**Novelty: pass.** The claimed `d = 10` is strictly above the live qutrit table's `d_lower = 9`
and at most its `d_upper = 14`, a margin of +1. No qutrit code at `(32,15,9)` with `d >= 10`
was found in the live table, the page's propagation closure, the repo's `known-knowns/`, its
open or closed pull requests, or the 2024-2026 literature I searched. It is a strict improvement,
not a tie.

The classical ingredient is not new: it is the repo's published `[32,19,10]_9` code, and the
claimed qutrit code is its canonical Hermitian-construction image. I treat that as a new EAQECC
cell result rather than an excluded trivial edit, because no published qutrit/EA code is edited
or propagated to obtain it, and the published classical package explicitly claims no quantum
code and does not publish the hull dimension or EA parameters. Details are below.

## Primary table fetch (one plain GET, no retries)

| field | value |
|---|---|
| URL | https://eaqecc.codetables.de/qutrit.php |
| client | Python `urllib.request`, User-Agent `V3R1T4S novelty research (one GET; contact: none)` |
| UTC | 2026-12-23T15:48:37Z to 2026-12-23T15:48:38Z |
| HTTP status | 200 |
| bytes | 628039 |
| sha256 | `37bbf731030c113e2e2e75fe7b5ed0b1d11829cfc4a5f1ad948a38b1ac7c936c` |
| page footer | `Last change: 10.07.2025` |

The fetch was byte-identical (same length and sha256) to `claim/table/qutrit.php` and to the
record in `claim/table/record.md` (fetched 2026-12-23T15:42:11Z).

The cell at `(n=32, k=15, c=9)` reads verbatim:

```
<TD NOWRAP bgcolor="#0099ff" class="EAQECC" title="increasing dimension of [[32,6,9;0]] from codetables.de">[[32,15,9-14;9]]<sub>3</sub></TD>
```

Thus `d_lower = 9`, `d_upper = 14`; the claim `d = 10` satisfies `9 < 10 <= 14`.

## Table row and neighbours

Listed row `n = 32, k = 15` (`c: d_lower-d_upper`):
`0: 6-8`, `1: 7-10`, `5: 8-12`, **`9: 9-14`**, `11: 10-15`, `13: 11-16`, `15: 12-17`,
`17: 13-18`. The nearest listed `d_lower = 10` in this row is at `c = 11`, two more ebits than
the claim, and the table rules never lower `c`.

Neighbours feeding `(32,15,9)` by the page's colour-legend rules:

| rule into (32,15,9) | best cited neighbour | gives |
|---|---|---|
| subcode | (32,16,c<=9): best listed 8 (at c=6) | 8 |
| lengthening | (31,15,9): `[[31,15,9-13;9]]` | 9 |
| puncturing | (33,15,c<=9): best listed 9 (at c=8) | 8 |
| quantum shortening | (33,14,9): `[[33,14,10-15;9]]` | 9 |
| increasing dimension | (32,14,8): `[[32,14,9-14;8]]` | 9 |
| length reduction | (33,15,8): `[[33,15,9-14;8]]` | 9 |

I parsed all 3,888 listed cells and closed them under the legend's six rules, over-generously
and repeatedly, excluding the 124 teleportation-titled cells as sources. The closure at
`(32,15,9)` is **9**. No valid table rule gives 10 in this cell.

## Repo comparison

- `TROPHY_CASE.md` (main at `f74d96a764569e8c1b6c59984784c593bca07cc4`, 2026-12-18) has no
  EAQECC/qutrit entry at all.
- `known-knowns/eaqecc-qutrit-codetables-gaps/` has 11 merged packages, for cells/codes:
  `[[14,3,8;5]]`, `[[16,4,8;4]]`, `[[28,5,15;11]]`, `[[28,7,14;11]]`, `[[33,1,31;24]]`,
  `[[33,3,20;18]]`, `[[33,7,15;12]]`, `[[33,8,16;15]]`, `[[33,9,14;12]]`, `[[34,2,24;24]]`,
  `[[35,7,16;14]]`. None is at `(32,15,9)`, and none reaches `d >= 10` there under the table
  rules (the ones with `c > 9` cannot lower `c`; the remaining small codes need many more
  logical qutrits than the rules can add at `c <= 9`).
- The repo's known-knowns qutrit list in the table's `c = 0` row and classical linear-code
  entries elsewhere do not contain another code for this cell. The relevant classical source is
  in `known-knowns/codetables-binary-linear/2026-10-28-abshalom-dayan-e9e64b4e/`, merged in PR
  #806 on 2026-11-06: object `code_q9_n32_k19_d10.json` (git-blob sha256
  `e9e64b4eef94a2fc783bf8e027b849d0d931a3641607aa98121561a77cb77965`). The claim's `G9` rows are
  exactly that published matrix.
- **Open and closed pull requests.** `gh pr list --state all` for the repo: 20 PRs match
  `qutrit`; 18 are for target `eaqecc-qutrit-codetables-gaps` (open #651, #646, #728, #739,
  #758, #759; merged #331, #363, #403, #404, #643, #645, #710, #721, #726, #727, #729; closed
  #405). None claims `(32,15,9)` or `[[32,15,10;9]]`. A PR search for `32 15` / `eaqecc 32 15`
  returns no such claim. PR #806 is classical only and its README says "No quantum or
  entanglement-assisted code is claimed here"; its text does not state the hull dimension 4 or
  any EA parameter set.

## Is it a trivial edit of a published object?

The claimed object is a deterministic image of the repo-published classical
`[32,19,10]_9` matrix `C`: `D9 = C^{perp_H}` (dimension 13), its Hermitian hull has dimension
4, and `S = phi(D9)` is the 26-row GF(3) symplectic matrix. This is standard Hermitian
construction (Luo-Ezerman-Grassl-Ling, arXiv:2207.05647, Prop. 1), not a new classical code or
new conversion method; I did not find the hull-4 EA consequence published in PR #806, in the
classical package's README/panel, or anywhere else.

Under the novelty rule, the forbidden shortcuts are deletion, restriction, a valid table
propagation rule, relabelling, symmetry, or local numerical polish of a published object,
alone or combined. The claimed EAQECC is not any of those applied to a published *qutrit/EA*
object; it is the standard construction from a separately published classical object, and it
strictly raises the target EA cell's known lower bound from 9 to 10 while staying within the
table's upper bound 14. The claim names the exact source object (the hash matches), and the
table/neighbour closure is still 9, so it beats what the listed edits give. That is a new cell
result, though not a new classical code: scope is `[[32,15,10;9]]_3` and +1 over the live
`d_lower`, not optimality or a new technique.

## Quick object consistency check

I ran the supplied `claim/checker/check_eaqecc.py object/eaqecc_32_15_10_9.json`; it printed
`PASS` with `S_rank=26`, `gram_rank=18`, `c=9`, `k=15`, `classical_d_ge_10=true`,
`witness_weight=10`, `witness_in_C=true`, `witness_not_in_hull=true`, and
`ea_distance_exact_10=true`. This is a consistency check of the claim, not an independent
reproduction; it confirms the claimed strict table improvement is not a tie or a wrong cell.

## Literature, last 24 months (2024-12-23 to 2026-12-23)

- arXiv API query `all:"entanglement-assisted" AND all:qutrit` (2026-12-23T15:51Z): 10 total
  entries. The only qutrit EA code construction paper is arXiv:2607.02170 (Li, Ezerman, Li,
  Ling, Sun; 2 Jul 2026), "Generalized Extended Codes..." whose Table V gives 14 new EA qutrit
  codes with lengths `7 <= n <= 25`; nothing at `n=32, k=15, c=9, d=10`. Its full HTML was read
  for that range and table.
- arXiv API query `all:"entanglement-assisted" AND all:"Hermitian hull"` (2026-12-23T15:51Z):
  17 total entries. Newest are 2607.03802 (twisted GRS hulls), 2607.02170, 2606.02137 (cyclic
  codes over a qubit ring), 2603.16187 (GRL codes), 2512.17128 (rational AG / MDS families),
  2507.18361 (GRS EAQMDS), and older GRS/hull papers. None gives a qutrit code at this length.
- Web search for the exact parameter string `"[[32,15,10;9]]"` / `"[[32,15,10;9]]_3"` returned
  no results. The table's own source paper arXiv:2207.05647 is already reflected in the table
  and gives at most 9 here; no newer arXiv source I found gives `d >= 10` at this cell.

Limits: I did not open paywalled journal-only tables; the repository's merged entries,
`TROPHY_CASE.md`, target `known-knowns/`, and the full open/closed PR text searches were read.
No block or challenge page occurred on the single table GET.

pass: true
