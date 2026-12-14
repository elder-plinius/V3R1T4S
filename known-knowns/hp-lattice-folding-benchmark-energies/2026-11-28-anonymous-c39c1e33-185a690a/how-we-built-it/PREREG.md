# PREREG — hp-lattice-folding-benchmark-energies (run 2026-11-28-0341, 2D
# triangular, iterated-local-search v4), frozen before any scored run starts

date -u: 2026-11-28T04:01:39Z

## Honest disclosure at freeze time
No scored run has started. The v4 engine's GATE smoke runs (45 s each, HPASSERT=1,
attempts/constructor/output/gate_v4.txt) had ALREADY printed energies when this file
was written: S1-7 seeded from the -69 seed reached **-71** (checker VALID, 71
contacts) and S1-9 seeded from our -99 exhibit reached **-100** (checker VALID, 100
contacts). The thresholds below are not mine to tune: they are the bank criterion's
(strictly below the published value), so nothing in this file was chosen after
seeing a number except the run plan. The exhibits for any claim will come from the
scored runs started AFTER this freeze (the smoke bests are kept as gate evidence).

## Claim shape this run (bank, verbatim)
Partial win 2: "fcc-or-tri-new-best: A new best-known energy for one of the same
sequences on the 3D FCC or 2D triangular lattice where a published table (with URL)
exists, strictly below the published value."

## The published table (with URL), frozen now
- Source: S. Bouroubi and N. Boumedine, "A new hybrid genetic algorithm for protein
  structure prediction on the 2D triangular lattice", arXiv 1907.04190 (2019),
  TJEES 29(2) 499-513 (2021). Fetched as ar5iv HTML tonight 2026-11-28T03:46:15Z,
  HTTP 200, data/bouroubi_1907_04190.html, sha256 3337c4b1... (byte-identical to
  the 2026-11-26 and 2026-11-27 fetches).
- Sequences: Thachuk et al. 2007 Table 1 S1-1..S1-10, fetched tonight
  2026-11-28T03:45:55Z, HTTP 200, data/thachuk_fullTextXML.xml, sha256 52a88275...
  (byte-identical to the 2026-11-26/27 fetches; the verbatim match with the
  Bouroubi table was machine-verified 2026-11-26 by seq_match.py and carries).
- Bars to beat (2D triangular, GALSTS = their best): S1-1 (20) -15 | S1-2 (24) -17 |
  S1-3 (25) -12 | S1-4 (36) -24 | S1-5 (48) -43 | S1-6 (50) -41 (E*; GALSTS -40) |
  S1-7 (60) -70 | S1-8 (64) -67 | S1-9 (85) -98 | S1-10 (100) -87.
- Claim thresholds (frozen, one cell per claim): S1-7 <= -71; S1-8 <= -68;
  S1-9 <= -100 (our own packaged -99 of 2026-11-27 is now the best value we know;
  the claim must also be strictly below the published -98); S1-10 <= -88;
  S1-6 <= -42 (the E* ambiguity forces one below BOTH listed values).
- Unresolved NOVELTY source recorded now: Bockenhauer et al. WABI 2008 (paywalled);
  no workaround; if a near-claim arises, the NOVELTY panelist records it as
  unresolved and the human checks it by hand.

## Criterion semantics (frozen)
1. EXHIBIT: a conformation file (seq + "i x y z" lines) for one S1-x sequence taken
   verbatim from Thachuk Table 1 (re-fetched live), decoded string equal
   character-for-character; consecutive residues are 2D-triangular unit neighbours
   ((+-1,0), (0,+-1), (1,1), (-1,-1)); self-avoiding; energy = -(H-H pairs, |i-j|>1,
   triangular adjacency) strictly below the frozen bar for that cell.
2. CHECKER: python3 attempts/constructor/code/check_hp_tri.py <conf> <seqfile>
   prints VALID and the energy (the unchanged 2026-11-26/27 checker, sha256
   3b40dab0...). Controls re-run tonight (gate_v4.txt G2): positive (-99 S1-9
   exhibit -> energy=-99; -69 S1-7 seed -> energy=-69), negative (a broken step and
   a doubled site are rejected). The folder's own printed energy is never the
   scored number.
3. One cell per claim. Provenance = the scored run's log (seed file, PID, wall
   time, engine binary sha256 dfa76677..., source sha256 01c82fd3...); REPRODUCE.md
   names the deterministic checker command.
4. Live re-fetch of both sources immediately before the honesty gate; if either
   moves, PENDING TABLE CHECK and the claim drops.

## Engine and gates (frozen)
- hpfold_tri4.c = iterated local search: hop (best-of-8 big-window regrowth, window
  12..39, DFS budget 250,000 nodes, compactness-biased order) -> strict quench
  (flips, pulls, end-moves, crankshafts <= 20, PIVOTS = the 12 lattice symmetries
  about one residue applied to a head/tail arm, best-of-4 small regrowth; until
  1,500 consecutive failures or 40,000 iterations; crank+pivot sweeps every 2,048) ->
  accept the basin if <= the previous basin's energy, reheat to the best after 5
  rejected basins. Seeded runs never random-restart.
- Gates (attempts/constructor/output/gate_v4.txt), all PASS before any scored run:
  G1 the 12 symmetry matrices preserve the neighbour set + occupancy-table round
  trip; G2 checker controls; G3 HPASSERT smoke runs (incremental energy == full
  recount AND every bond a unit step AND table consistent after EVERY accepted
  move; plus HPCHECKALL after every rejected move and sweep): no failure, final
  bests checker-VALID; G4 every APPLIED pivot is checker-VALID with the engine's
  energy; G5 K-sampling reports per-completion energies. Two real bugs were caught
  by these gates and fixed BEFORE the passing run (an energy recount taken before
  the pivot coordinates were installed; a typo in the completion test that accepted
  non-adjacent last steps).
- Scored runs: seeded from the saved bests (S1-7 -69 seed a; S1-9 our -99 exhibit;
  S1-8 -64 seed; S1-10 -83 seed; S1-6 -35 seed), nice 10, hard time caps, PIDs
  recorded, 120 s checkpoints. The DNA-target cube drivers keep running at nice 19.

## Scoring rule (frozen)
- For each cell: the lowest-energy checker-VALID conformation among the post-freeze
  scored runs is the exhibit; a claim is made iff energy <= threshold for exactly
  that cell, both sources re-fetched unchanged, and the three-skeptic panel passes.
- A tie with a bar is NOT a claim. A cell is reported as "best-of-run vs bar" when
  not beaten.

null_test: not needed because the claim shape is an explicit object (one
conformation file for one published sequence) checked by a deterministic,
control-tested checker against published table values re-fetched live; there is no
statistical or "beats chance" component (same reasoning as runs 2026-11-25..27 on
this target).
