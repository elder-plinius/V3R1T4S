# Skeptic report: REPRODUCE

context: subagent (Claude Code Agent tool, fresh context)

**Verdict: fail, on two supporting counts in CLAIM.md.** The headline claim (energy, margins, certified local minimum)
reproduces in full. The two alignment counts "160 of 195" and "at most 123 atoms align (241 object)" do not.

Instruction applied: write own checker from the definition before reading the author's code; verify every property; fail on any mismatch.
Checkers: my_check.py (potential, calibration, polish, Hessian, coordination), my_align.py and witness.py (rigid alignments).
They were written before code/check_independent.py and REPRODUCE.md were opened (witness.py after). They are kept in the panel working folder, not in claim/.

Definition used (data/Dzugutov_potential.html):
"V(r)=A(r^{-m}-B) exp(c/(r-a)) Theta(a-r) + B exp(d/(r-b)) Theta(b-r)"; modified row A 3.00, B 2.109, a 1.65, b 1.94, c 0.52, d 0.55, m 4.

## Reproduced

| Check | My result | Claimed |
|---|---|---|
| SHA256SUMS | all 15 files OK; object 75852c30...1e678 | same |
| Calibration, tar vs data/mDzugutov_table.html | all 248 compared (N 3..250); max difference 9.953e-07 (N 32); none above 1e-6 | - |
| Table row N 195, and refetched copy | -513.275944; the two table copies are byte-identical | same |
| Object energy, raw | -515.4437403990 | -515.443740398994 |
| Object energy, mpmath 40 digits | -515.4437403989936673336, gradient norm 5.34e-27 | same |
| Object Hessian (analytic, double) | 6 near-zero modes (max 7.90e-13), 0 negative, lowest positive 6.071819 | 6 zero, 0 negative |
| Posted N 195, raw then polished | -513.2759436961, then -513.2759437267491425979 (gradient norm 9.6e-31); 6 near-zero, 0 negative | - |
| Margin below table | 2.16779639899 | 2.167796 |
| Margin below polished posted file | 2.16779667224 | at least 1e-4 needed |
| Object coordination, cutoff 1.45 | Z12 43, Z14 32, Z15 10, no Z13, no Z16 | same |
| Posted coordination, cutoff 1.45 | Z12 64, Z13 17, Z15 1, Z16 13 | same |
| Radius of gyration, object / posted | 2.859098 / 2.916588 | 2.859 / 2.917 |
| A15 alignment within 0.30 | 113 of 195 | 113 |

- Geometry: 195 finite points, minimum distance 1.011723, one connected component.
- Hessian rows checked against finite differences: errors 2.1e-07, 6.4e-08, 1.5e-07.
- The coordination counts are cutoff-robust: no pair distance lies in 1.40..1.50 in either cluster.
- Shell topology: 35 of the 43 Z12 atoms, all 32 Z14 and all 10 Z15 have closed Frank-Kasper shells. The other 8 Z12 atoms do not.
- p2 audit, raw part: no posted file misses its table value by more than 1e-6. I polished only N 195, not the other 247.

Unsubmitted same-author objects: each has a different N from 195, so they are different clusters. Each is a local minimum (6 near-zero, 0 negative).

| N | Polished energy | Below its table row by |
|---|---|---|
| 212 | -560.7143375700027865 | 0.98259857 |
| 223 | -591.4803992171636415 | 0.962151217 |
| 241 | -642.9177779595549014 | 1.12469396 |
| 249 | -665.9371839453518221 | 3.39782695 |

## Mismatches

1. **"160 of 195 atoms fit one ideal sigma crystal within 0.30 after rigid alignment": I get 195 of 195.**
   One-to-one assignment, proper rotation (determinant 1.000000000), no scaling of the cluster.
   - Sigma cell relaxed under this potential (a 3.93454, c 2.05488): 195 matched, largest deviation 0.1683, RMS 0.0718.
   - Textbook sigma coordinates, c/a 0.5222, a = 3.850, 3.900, 3.935, 3.970, 4.020: 195 matched each time, largest deviation 0.1971 to 0.2334.
   - So the object is entirely a sigma-phase fragment. The claim's count is too low. This strengthens the sigma motif, but the printed number is wrong as stated.
   - claim/ has no alignment code and no lattice parameters, so the origin of 160 cannot be traced.
2. **"at most 123 atoms align (241 object)": I found 124.**
   One-to-one within 0.30, largest deviation 0.2928, RMS 0.1561, determinant 1.000000000, same count for the mirror image.
   - One explicit alignment refutes "at most 123". CLAIM.md gives no tolerance for this sentence; I used the 0.30 it gives for the crystals.
   - My best counts for the others: N 212 119, N 223 123, N 249 115; posted N 195 81. These are heuristic-search lower bounds, not proven maxima.
   - The difference is one atom and does not suggest ancestry.

Suggested correction: say all 195 atoms fit a sigma crystal within 0.30, replace "at most 123" with "best alignment found: 124 (241 object)", state the tolerance, and ship the alignment script.

## Author's checker (run last)

- Object: E_relaxed -515.4437403990, zero 6, neg 0, lambda7 6.0718, dmin 1.0117.
- Posted: E_relaxed -513.2759437267, zero 6, neg 0, lambda7 4.7982. Its BFGS stopped at gradient norm 1.54e-05, so it does not itself meet the 1e-10 criterion; my mpmath polish does.

## Determinism

my_check.py, my_align.py and witness.py were each run twice; outputs were byte-identical.

## Not checked

- How the object was made, and that no posted, public or other-N object was a parent: no search code or logs in claim/.
- The edit-beam bar: data/edit_beams_195.txt is one summary line. It agrees with the text (best beam -513.27594373), but the beams were not rerun.
- The listed public objects (PRs #375 and #1512, two GitHub repositories, Zenodo), and that none is at N 195: their files are not in claim/.
- Fetch times, HTTP status, whether the live table is unchanged now, and the two web searches. I made no network requests.
- arXiv: the saved feed has 30 entries and no title reports modified-Dzugutov cluster minima. I read titles only. Google Scholar was not searched, as CLAIM.md discloses.
- The quoted success criterion against its source file: not in claim/.
- Global optimality: neither claimed nor tested.

pass: false
