# PREREG — hp-lattice-folding-benchmark-energies (run 2026-11-29-0341, 2D triangular)

date -u: 2026-11-29T03:49:41Z

## Honest disclosure at freeze time
No scored folding run has started. Already computed BEFORE this freeze (formalist lens, no
folding involved): the row bound B(n) on e_max(n) for n <= 100
(attempts/formalist/output/rowbound_1_100.txt): B(10)=19, B(16)=34, B(24)=55, B(25)=57,
B(42)=103, B(43)=106, B(56)=142, B(59)=150. Its proof and the lattice floors are this run's
formalist work (claim level: progress, not a bank win). The thresholds below are the bank
criterion's own (strictly below the published value; and, for a cell we already packaged,
strictly below our own packaged value so the new object supersedes the old package as
2026-11-28's -101 superseded 2026-11-27's -99). Nothing here was chosen after a scored number.

## Claim shape (bank, verbatim)
Partial win "fcc-or-tri-new-best: A new best-known energy for one of the same sequences on the
3D FCC or 2D triangular lattice where a published table (with URL) exists, strictly below the
published value."

## The published table (with URL), frozen now
- Bouroubi & Boumedine, arXiv 1907.04190 (TJEES 29(2) 2021), fetched tonight
   HTTP 200, data/bouroubi_1907_04190.html, sha256 3337c4b1... (byte-identical to the 2026-11-26/27/28 fetches).
- Thachuk, Shmygelska & Hoos 2007 Table 1 (sequences), fetched 2026-11-29T03:48:55Z HTTP 200,
  data/thachuk_fullTextXML.xml, sha256 52a88275... (byte-identical to the 2026-11-26/27/28 fetches).
- Bars (6-neighbour triangular): S1-1 -15 | S1-2 -17 | S1-3 -12 | S1-4 -24 | S1-5 -43 (GALSTS; its own
  drawing scores -36) | S1-6 -41 (E*; Fefelova -41) | S1-7 -70 (Bouroubi) / -71 (Fefelova; Bouroubi Fig 9(g) -71) |
  S1-8 -67 (Bouroubi) / -72 (Fefelova) / -75,-74 (CMA, OSSGA via Dubey 2018; lattice unverified, paywalled) |
  S1-9 -98 | S1-10 -87.
- Our packaged bests (2026-11-28): S1-6 -42, S1-9 -101, S1-10 -94. S1-8 -74 PROMISING (unpackaged).
- Unresolved NOVELTY sources recorded now: Bockenhauer et al. WABI 2008; Islam & Chetty 2013;
  Su & Tsay 2014 (all paywalled; no workaround; a human reads them by hand).

## Claim thresholds (frozen; one cell per claim; exhibit = lowest checker-VALID energy among post-freeze scored runs)
- S1-10 <= -95 (published -87; our packaged -94).  - S1-6 <= -43 (published -41; our packaged -42).
- S1-1 <= -16 (published -15; six algorithms stop at -15; floor -17).
- S1-2, S1-3, S1-4: published values EQUAL the lattice floor (-17, -12, -24; formalist) -> nothing to search; not run.
- S1-5: published -43 is ABOVE the lattice floor -40 -> unreachable on this lattice; not run.
- S1-7: published -71 = our -71 = lattice floor -> a tie; not run.
- S1-8: route (b) needs <= -76, above the lattice floor -75 -> impossible; not run.
- S1-9: our -101 = lattice floor -> optimal; nothing to search.

## Criterion semantics (frozen; unchanged from runs 2026-11-25..28)
1. EXHIBIT: a conformation file (seq + "i x y z" lines) for one S1-x sequence taken verbatim from
   Thachuk Table 1, decoded string equal character-for-character; consecutive residues are
   6-neighbour 2D-triangular unit neighbours ((+-1,0),(0,+-1),(1,1),(-1,-1)); self-avoiding;
   energy = -(H-H pairs with |i-j|>1, triangular adjacency) strictly below the frozen threshold.
2. CHECKER: python3 attempts/formalist/code/check_hp_tri.py <conf> <seqfile> (the unchanged
   2026-11-26/27/28 checker, sha256 3b40dab0...) prints VALID and the energy. Controls: the
   -101 S1-9 exhibit -> -101 (positive), a broken step and a doubled site -> INVALID (negative);
   re-run tonight before any scored run (attempts/optimizer/output/gate_v5.txt).
3. One cell per claim. Provenance = the scored run's log (seed, PID, caps, engine sha256).
4. Live re-fetch of both sources immediately before the honesty gate; if either moves,
   PENDING TABLE CHECK and the claim drops.

## Engine and runs (frozen)
- v5 = hpfold_tri4.c (v4 ILS, gated 2026-11-28) + (i) quench stall rule counted on ACCEPTED
  moves (v4 ran every quench to HPQMAX) + (ii) optional HOPKICK perturbation share. Gates
  before any scored run: G1 selftest (12 symmetries), G2 checker controls, G3 HPASSERT smoke
  (incremental == recount after every accepted move; all bonds unit steps), G4 seeded
  reproduction of the seed's energy, G5 a 45 s smoke run whose final best is checker-VALID.
  If a gate fails, v4 (unchanged binary) is used instead and the report says so.
- Scored runs: nice 10, hard time caps (timeout), 120 s checkpoints, PIDs recorded in
  attempts/optimizer/output/pids.txt; seeded from the packaged exhibits (S1-10 -94 x2 seeds,
  S1-6 -42 x1), S1-1 from random starts (short, 40 min). Peak memory of one run measured
  with /usr/bin/time -v on a 45 s smoke run before launching in parallel (rule 10).

## Scoring rule (frozen)
For each cell: lowest checker-VALID energy among post-freeze scored runs = the exhibit; a claim
is made iff energy <= threshold for exactly that cell, both sources re-fetched unchanged, and the
three-skeptic panel passes. A tie is not a claim.

## Formalist claim shape (not a bank win; label PROVED-HERE only if the proof survives step 5 and a fresh-context check)
"The maximum number of nearest-neighbour edges induced by n sites of the 2D triangular lattice is
B(n) = max over positive integer sequences (n_1..n_k), sum n, of sum_i (n_i - 1) + sum_i (2 min(n_i,n_{i+1}) - [n_i = n_{y+1}])."
Consequence: lattice floor for S1-x = -(B(#H) - #HH-bonds). Judged by: (a) a brute-force
enumeration of ALL subsets of a window for n <= 9 (exact e_max(n) by computer) matching B(n);
(b) explicit extremal sets whose edge count equals B(n) (independent counter);
(c) a fresh-context skeptic re-deriving the proof from the definition alone.

null_test: not needed because the claim shape is an explicit object (one conformation file for one
published sequence) checked by a deterministic, control-tested checker against published table
values re-fetched live, and the formalist statement is a deterministic proof with a machine-checked
DP; there is no statistical or "beats chance" component (same reasoning as runs 2026-11-25..28).
