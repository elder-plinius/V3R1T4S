# NOVELTY skeptic: game-of-sloanes-complex-line-packings, (d, n) = (5, 34)

context: claude-code Agent subagent

Object: `object/5x34_lfrg.txt`, sha256 `a86cf4608e18eb4a571a02b7e8099cadb36b6f3b8b7cd80e066ad38b1e0696a1`.

## 1. Live table (one honest request, no retry)

- URL: `https://raw.githubusercontent.com/gnikylime/GameofSloanes/main/README.md`
- Time: 2026-12-01T20:36:10Z, HTTP 200, User-Agent naming V3R1T4S, single request.
- sha256 of the fetched README: `699dbe7157363e568d11e019a0ea98178ec9f52f8834e900587c162801b0502d`
  (identical to the claim's snapshot of 20:08:52Z; same etag `b9321dfa...646b4c`).
- Row (5, 34), verbatim values: Best Coherence `0.49721217`, lower bound `0.46732302`, creator `jrr`, notes cell
  empty (not marked optimal). Neighbours: (5, 33) `0.49101569`; (5, 35), (5, 36), (5, 37) `0.49998890`.
- Latest commit of the table repository: e43ad02 (2026-04-28); nothing merged since.

## 2. Recomputed values (mpmath at 40-digit working precision, after normalising each vector)

The digits below are those of each file's decimal strings, not extra precision of the packings.

| file | coherence | pairs within 1e-8 |
|---|---|---|
| `5x34_lfrg.txt` (claim) | 0.4969525386302549736378294 | 249 |
| `5x34_owhs.txt` (owhs, gnikylime/GameofSloanes PR #18, sha256 `2442069e...cd91`) | 0.4969730491572736209770215 | 249 |
| `5x34_jrr.txt` (table, sha256 `11e29cbe...4d68`) | 0.4972121723059345480241713 | 249 |

Claim is below the table by 2.60e-4 and below the best public file it compared, from an open pull request (owhs, gnikylime/GameofSloanes #18), by 2.05e-5, both far above the 1e-8
resolution; it is above the lower bound.

## 3. Search for prior art

- gnikylime/GameofSloanes pull requests, all 22 (open and closed), file lists read through the GitHub API on
  2026-12-01: the only (5, 34) files are `5x34_owhs.txt` (#18, open) and `5x34_lfrg.txt` (#22, open, opened
  2026-12-01T20:12:20Z by the claim's own contributor; its file has the same sha256 as the claim's object, so it is
  the same object, not prior art). #21 (kelvinfkr, updated 2026-12-01) has no (5, 34) file.
- Forks of gnikylime/GameofSloanes pushed in the last 24 months (lefrager-lab, kelvinfkr, TheBenMeadows, arhancanli,
  owhs, JosiahPark, HowieHwong, djma, dustinmixon, tretoef-estrella, ...): default branches hold only the table's
  `5x34_jrr.txt` for this cell.
- TheBenMeadows/packing-records (main, pushed 2026-12-01, and tag/release v1.7.0, no release assets): no 5x34
  file; its `tables/game_of_sloanes.tsv` lists (5, 34) at `0.49721217`.
- elder-plinius/V3R1T4S: `TROPHY_CASE.md` (HTTP 200) has no Game of Sloanes (5, 34) entry; `known-knowns/game-of-sloanes-complex-line-packings/`
  on main holds only 3x34 and other cells; pull requests matching "sloanes" (34 open, 2 closed/merged) contain no
  (5, 34) claim; the only (5, 34) file is the working file `5x34.txt` in #1147 (coherence = table value).
- Literature/web search (last 24 months, two queries, one arXiv-targeted): nothing reporting a (5, 34) complex
  packing below the values above. arXiv:2504.21084 (genetic algorithm for maximally orthogonal frames, 2025) shows
  overlap figures and compares with the Game of Sloanes table; its text gives no (5, 34) value below the table.

## 4. Trivial edits of published objects

- Deletion from neighbouring cells (every 34-subset tried): best 34-subset coherence of each published (5, 35) /
  (5, 36) / (5, 38) file: 5x35_ARC 0.498512, 5x35_owhs 0.498659, 5x35_yhua 0.498940, 5x35_grai 0.498953,
  5x35_djma 0.498954, 5x35_sol 0.499438, 5x35_AUTO 0.499989, 5x36_bmea (V3R1T4S #1183) 0.499201, 5x36_grai 0.499317,
  5x36_djma 0.499318, 5x36_sol 0.499438, 5x36_AUTO 0.499989, 5x38 (packing-records) 0.499981. All far above
  0.4969525.
- Relabelling, phases, unitary symmetry: preserve coherence, so cannot produce a different value from owhs or jrr.
- Seeded object: the claim names its seed (`5x34_owhs.txt`, owhs, PR #18) in README.md and HOW_WE_FOUND_IT.md. Local
  polish alone of the seed: I ran the package's `how-we-built-it/slsqp_polish.py` on the owhs file (band 0.02 and
  0.05): no change, 0.4969730491572737. The contributor's own control reports 0.4969730090 at best. The claim's
  value is 2.05e-5 lower than either. The overlap matrix of the claim differs from the seed's (same labelling) by up
  to 0.060 (mean 0.0074): a nearby but distinct configuration reached by repeated perturbation and re-polish, not a
  polish of the seed.
- Deletion combined with polish: the best 34-subset of 5x35_ARC, 5x35_owhs, 5x35_yhua, 5x35_grai, 5x35_djma,
  5x36_bmea, 5x36_grai, and the files 5x34_jrr and 5x34_owhs, each polished by the package's `gos_polish.cpp`
  (modes `fine` and `full`), then (for the best ones) `slsqp_polish.py`. Before -> best after:
  5x35_ARC 0.498512 -> 0.497559 (full); 5x35_owhs 0.498659 -> 0.498140; 5x35_yhua 0.498940 -> 0.498415;
  5x35_grai 0.498953 -> 0.498414; 5x35_djma 0.498954 -> 0.498414; 5x36_bmea 0.499201 -> 0.498328;
  5x36_grai 0.499317 -> 0.498138; 5x34_jrr 0.497212 -> 0.497212 (no gain); 5x34_owhs 0.496973 -> 0.496973 (no gain,
  gos_polish ends slightly higher at 0.496978). Lowest of all: 0.4975589, above the claim by 6.1e-4.

## Verdict

The object strictly beats the live table value (0.49721217) and every published (5, 34) packing found (best:
owhs 0.4969730492) by 2.05e-5 > 1e-8, beats what deletion from neighbouring cells, symmetry or local polish of the
seed give, and credits its seed. Caveat for readers: it is a refinement of owhs's published packing, and the same
file is also submitted by its contributor as gnikylime/GameofSloanes PR #22.

pass: true
