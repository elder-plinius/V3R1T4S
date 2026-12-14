# PREREG.v2 — hp-lattice-folding-benchmark-energies (run 2026-11-28-0341)

date -u: 2026-11-28T04:17:20Z

Why a v2: the contrarian lens decoded the bar paper's OWN Figure 9
conformations from the PSTricks source embedded in the fetched ar5iv HTML
(attempts/contrarian/output/decode_figs.txt, decode_figs_checker.txt). Six of
the nine decodable sub-figures score exactly their table values under the
checker's convention (S1-1 -15, S1-2 -17, S1-4 -24, S1-6 -40, S1-9 -98,
S1-10 -87), which confirms lattice and convention. Three do not:
- S1-7 (Fig 9(g)): the paper's own drawing is a VALID conformation with
  **-71** (checker: 71 contacts), one below its table value -70. A -71 exhibit
  of ours would TIE a published object, and "a tie is not a record".
- S1-8 (Fig 9(h)): the drawing scores -63 (table -67): the table value stays
  the bar.
- S1-5 (Fig 9(e)): the drawing scores -36 (table -43): the table value -43
  stays the bar; independently, the lattice bound e_max(25) - 17 consecutive
  H-H bonds makes -43 unreachable (HEURISTIC estimate ~-40..-41), so no S1-5
  claim is expected.

## Change (a tightening only; nothing is loosened)
- S1-7 claim threshold: <= **-72** (was <= -71 in PREREG.md). The current
  scored run v4_s1_7_a stands at -70 (tie with the table; not a claim).
- All other thresholds, the engine, the gates, the scoring rule and the
  null_test line are unchanged from PREREG.md (2026-11-28T04:01:39Z), which
  stays on record unedited.
- Exhibits for S1-7 must come from post-v2 scored runs (the second-wave runs
  seeded from the -69 seed c and from the gate-smoke -71 conformation).

null_test: not needed because the claim shape is an explicit object (one
conformation file for one published sequence) checked by a deterministic,
control-tested checker against published table values re-fetched live; there is no
statistical or "beats chance" component (unchanged from PREREG.md).
