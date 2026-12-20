# Criterion skeptic report: modified Dzugutov, N = 195

context: subagent (Claude Code Agent tool, fresh context)

Verdict: partial win p1 is confirmed. The full success criterion is NOT confirmed, because its literature-search clause is only partly evidenced. p2 is neither claimed nor found.

Method: own code for the energy, analytic gradient and analytic Hessian, plus a 45-digit mpmath polish. Files in claim/ only, no web access. All 15 entries in SHA256SUMS verify.

## Success criterion, clause by clause

1. Exact potential of the table: MET. Constants in data/Dzugutov_potential.html (A 3.00, B 2.109, a 1.65, b 1.94, c 0.52, d 0.55, m 4) are the ones used.
2. Calibration on ten posted files to 1e-6: MET and exceeded. 248 of 248 files in data/mDzugutov_all.tar match data/mDzugutov_table.html within 1e-6; largest deviation 9.95e-7 (the table is rounded to 6 decimals).
3. At least 1e-4 below the table row: MET. Row N = 195 is -513.275944; object/mdz_195.xyz gives -515.443740398994. Margin 2.16779640.
4. Live table re-fetched immediately before claiming: MET on the record supplied. data/mDzugutov_table_refetch.html is byte-identical to the first copy (sha256 68d9e0fa...). The fetch time 2026-12-19T07:56:08Z and HTTP 200 are stated in CLAIM.md only; I did not re-fetch.
5. Lower than any value found by an arXiv/Google Scholar search: NOT FULLY EVIDENCED.
   - data/arxiv_search_dzugutov.xml reports totalResults 36 but holds only 30 entries. The six oldest were not retrieved, and CLAIM.md does not say so.
   - The two papers the status page cites for these clusters (Doye, Wales and Simdyankin 2001; Doye and Wales 2001) are not among the 30.
   - No title among the 30 announces new modified-Dzugutov cluster minima. I read titles and two abstracts, not full papers.
   - Google Scholar was not searched (CLAIM.md says this). The two web searches have no saved evidence.
   - No competing lower value is known from the folder. The public repositories listed in CLAIM.md are said to have nothing at N = 195; I could not check that.
6. At least 30-digit polish, gradient norm < 1e-10: MET. At 45 digits E = -515.443740398993667333642143312, |g| = 6.28e-42. As given, in double precision, |g| = 2.30e-13.
7. Double-precision Hessian, exactly 6 near-zero modes and no negative eigenvalue: MET. Six modes with |lambda| <= 2.9e-13, seventh eigenvalue 6.0718, none below -1e-6. Two of the six zero modes have rounding-level negative signs (-2.9e-13, -1.5e-13), which is inside the criterion's zero band. code/check_independent.py agrees (6 zero, 0 negative).
8. Posted point file polishes at least 1e-4 higher: MET. Posted 195 goes from -513.275943696121 to -513.275943726749 (|g| 6.94e-42, 6 zero modes, 0 negative), which is 2.16779667 above the object.

## Partial wins

p1: MET.
- Potential and range: modified Dzugutov, N = 195 is in 101..250.
- Certified improvement: clauses 2, 3, 6, 7 and 8 above.
- Structural motif reported: yes, and recomputed below. The motif is a Frank-Kasper network rather than an icosahedral one; p1 asks for the motif to be reported, not for a particular motif.

p2: not applicable. No posted file misses its table value by more than 1e-6, and the posted N = 195 file polishes only 3.1e-8 lower. I polished no other posted file for p2.

## Motif recomputed

- Coordination at cutoff 1.45: object 43 Z12, 32 Z14, 10 Z15, no Z13 or Z16. Posted: 64 Z12, 17 Z13, 1 Z15, 13 Z16. Both match CLAIM.md. Counts are identical for cutoffs 1.40 to 1.60.
- Caveat: only 35 of the object's 43 twelve-coordinated atoms have the icosahedral neighbour shell; the other 8 do not. All 32 Z14 and all 10 Z15 have the Frank-Kasper shell.
- Radius of gyration: 2.8591 against 2.9166. Matches.
- Rigid fit to ideal crystals, atoms within 0.30 (random-start search, so lower bounds): object sigma 160, Z phase 125, A15 115, C15 85. CLAIM.md says 160 for sigma and 113 for A15. "Sigma-type" is supported for 160 atoms; 35 atoms do not fit.
- Posted structure: C15 195 of 195, sigma 92. The two structures are different motifs.

## Null models

- Units or rounding artefact: excluded, since the same code reproduces all 248 rows and the margin is about 2e6 times the largest deviation.
- Unphysical overlap or fragments: minimum pair distance 1.0117 (posted 1.0289), and no pair distance between about 1.35 and 1.70.
- Anomalously weak table row: no. Against a smooth four-term fit to N >= 101 (rms 0.686), the row sits at +0.010 and the object at -2.158, beyond the lowest posted residual, -1.703.
- Subsumed by a neighbouring cluster: not found. My narrow deletion (4 weakest atoms tried per step, relaxed) from posted N = 196..215 and the four unsubmitted objects reaches at best -513.275944, the row itself. Best from an unsubmitted object: -510.375033. This agrees with data/edit_beams_195.txt. I ran no growth from smaller sizes, and the public objects at 186, 204, 205 and 206 are not in the folder.

## Wording limits

- CLAIM.md's "claimed: the main success criterion" is wider than the evidence, because of clause 5.
- Global optimality is not shown and must not be implied.
- The search history ("no posted, public or other-N object was a parent") is not evidenced in the folder beyond the statement itself.

confirmed_scope: Partial win p1 only: the 195-atom coordinates in object/mdz_195.xyz are a certified local minimum (45-digit gradient norm 6.3e-42, exactly 6 zero Hessian modes, no negative mode) of the modified Dzugutov potential with energy -515.443740399, which is 2.167796 below the Cambridge Cluster Database table row for N = 195 (-513.275944) as recorded on 2026-12-19, with a Frank-Kasper motif of mainly sigma-phase type (43 Z12, 32 Z14, 10 Z15; 160 of 195 atoms within 0.30 of one ideal sigma crystal), and with no claim of global optimality or of a complete literature search.

pass: true
