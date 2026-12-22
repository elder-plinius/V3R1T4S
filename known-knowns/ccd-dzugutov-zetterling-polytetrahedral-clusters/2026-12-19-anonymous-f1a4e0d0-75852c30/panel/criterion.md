# Criterion skeptic report

context: subagent (Claude Code Agent tool, fresh context)
confirmed_scope: Partial win p1 only: the N = 195 modified-Dzugutov cluster in object/mdz_195.xyz is a numerically certified local minimum with E = -515.443740399, which is 2.167796 below the recorded Cambridge Cluster Database table row (-513.275944) and below the polished posted file, with a sigma Frank-Kasper fragment motif; global optimality, the Google Scholar clause and hence the full criterion are not confirmed.

Method: my own potential, gradient, analytic Hessian, 40-digit mpmath polish, coordination analysis and crystal alignment.
The scripts in code/ were run only as cross-checks. All 17 entries of SHA256SUMS verify. I made no network request.

## Full criterion, clause by clause

| clause | verdict | evidence |
|---|---|---|
| Exact potential of the table | met | Constants match data/Dzugutov_potential.html (modified: 3.00, 2.109, 1.65, 1.94, 0.52, 0.55, 4). |
| Calibration: ten posted files to 1e-6 | met | All 248 of 248 files in data/mDzugutov_all.tar reproduce their table rows within 1e-6. Worst is N = 32 at 9.95e-07, which includes the 6-decimal table rounding. N = 195 differs by 3.0e-07. |
| At least 1e-4 below the table row | met | Row -513.275944, object -515.4437403989936673, margin 2.167796399. |
| Live table re-fetched immediately before claiming | recorded, not independently evidenced | data/mDzugutov_table_refetch.html is byte-identical to the first copy (sha256 68d9e0fa...82c2f). The time (07:56:08Z) is the author's statement; a file copy cannot prove a fetch. I did not re-fetch. |
| Lower than any value in an arXiv search | met on titles | The two saved result pages hold 30 + 6 = 36 entries, equal to the reported total of 36. By title none is a newer table of modified-Dzugutov cluster minima; the cluster paper is the 2000 preprint behind the table. I did not read the papers. |
| Lower than any value in a Google Scholar search | NOT met | CLAIM.md says it was not searched. |
| At least 30-digit polish, gradient norm < 1e-10 | met | 40-digit polish gives gradient norm 3.1e-38; largest coordinate change 4.4e-16. |
| Double-precision Hessian: 6 near-zero modes, no negative | met | Exactly 6 modes with absolute value < 1e-6 (largest 5.0e-13), 0 below -1e-6, seventh eigenvalue 6.0718. |
| Posted file polishes at least 1e-4 higher | met | Posted N = 195 polishes to -513.2759437267491 (gradient norm 3.0e-38, 6 zero, 0 negative), 2.167796672 higher. |

The full criterion is therefore NOT met: the Google Scholar clause is open. CLAIM.md says so and does not claim it.

## Partial win p1

- Modified potential, N in 101..250: met (N = 195).
- "Certified improvement": met, by the polish, Hessian, margin and posted-file rows above. p1 does not itself restate the
  literature clause. I read "certified" as the local-minimum certificate plus the margin over the table. If p1 were read as
  importing every clause of the full criterion, the Scholar gap would block it too; that is not its plain wording.
- Structural motif reported: met, and checked.
  - Sigma match: my own sigma lattice (space-group operations, 30 sites per cell) and own alignment give 195 of 195
    one-to-one within 0.30, maximum deviation 0.160, rms 0.072 (a = 3.93). It stays 195 at a = 3.85 and a = 4.00.
  - Bond graph: 1016 object bonds (cutoff 1.45), 1016 in the matched crystal sub-cluster, 1016 in common.
  - The ideal crystal sub-cluster relaxes to -515.443740399, the same energy.
  - Null models with the same code: posted files 193..197 match sigma for only 99, 99, 100, 100, 100 atoms. The author's
    other objects at N = 212, 223, 241, 249 match 154, 164, 174, 176. A full match is not automatic.
  - A15: code/align_crystal.py gives 113 of 195, as claimed. I did not write a separate A15 alignment.
  - Coordination: 43 Z12, 32 Z14, 10 Z15, no Z13 or Z16, unchanged for cutoffs 1.40, 1.45, 1.50. Posted file: 64 Z12,
    17 Z13, 1 Z15, 13 Z16. Radius of gyration 2.8591 vs 2.9166. All as claimed.
  - Caveat: 43 is a raw neighbour count. Only 35 of those atoms have the icosahedral shell (every neighbour shares five);
    the other 8 are incomplete shells sitting on bulk Z14 sites. The 32 Z14 and 10 Z15 atoms are all true Frank-Kasper shells.
- "Icosahedral network type": satisfied. The words ask for a classification of the polytetrahedral network. Sigma is such
  a type: 35 icosahedral Z12 centres, with Z14 and Z15 centres joined by 36 six-fold (disclination) bonds over 42 atoms.
  It should not be described as a purely icosahedral cluster.

## p2

Not claimed and not shown: all posted files reproduce within 1e-6, and posted N = 195 polishes only about 3e-08 below its file energy.
I did not polish the other 247 posted files.

## Hidden quantifiers and limits

- "Local minimum" is not "global minimum"; nothing here shows that -515.4437 is the lowest energy at N = 195.
- Size of the gain: 2.17 is large, but the new energy still lies between rows 194 (-510.514675) and 196 (-516.069733), so
  it breaks no ordering of the table. Calibration on all 248 files excludes a wrong-potential artefact.
- The Hessian result is a floating-point certificate, as the criterion asks, not an interval proof.
- How the object was made, and that no public object exists at N = 195, are author statements this folder cannot verify.

Verdict: p1 is confirmed as a genuine named partial win; the full criterion is not.

pass: true
