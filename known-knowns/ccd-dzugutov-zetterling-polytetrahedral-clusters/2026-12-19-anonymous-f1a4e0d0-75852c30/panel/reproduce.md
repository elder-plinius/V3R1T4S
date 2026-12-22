# REPRODUCE skeptic: modified Dzugutov, N = 195

context: subagent (Claude Code Agent tool, fresh context)

Order of work: read CLAIM.md, REPRODUCE.md and the data files; wrote and ran my own energy/Hessian/mpmath checker and my own
alignment code; only then opened code/check_independent.py and code/align_crystal.py, and ran them last.

Definition used (data/Dzugutov_potential.html): "V(r)=A(r^{-m}-B) \exp( c/(r-a) ) \Theta(a-r) + B \exp( d/(r-b) ) \Theta(b-r)",
modified row A 3.00, B 2.109, a 1.65, b 1.94, c 0.52, d 0.55, m 4. E is the sum over pairs.

## Verified
1. SHA256SUMS: 17 of 17 files OK, before and after the work. The object hash equals the one in CLAIM.md. The two table copies have
   the same hash.
2. Calibration: 248 posted files, 248 table rows, none missing. Max |E(file) - table| = 9.95e-07 (N 32); 0 files above 1e-6.
   Finite-difference tests of my derivatives: relative error 2.5e-07 (gradient), 1.8e-08 (Hessian).
3. Object object/mdz_195.xyz: 195 atoms, minimum distance 1.0117. Raw E -515.443740398993, |g| 2.307e-13.
   mpmath polish (40 digits): E = -515.4437403989936673336, |g| = 9.2231e-28. Largest coordinate change from the file 2.2e-16.
4. Hessian (analytic, double): 6 modes with |lambda| < 1e-6 (largest 4.3e-13), 0 negative, 7th eigenvalue 6.0718.
5. Posted N = 195 file: raw E -513.275943696121, |g| 2.284e-03. mpmath polish: E = -513.2759437267491425979, |g| 1.0777e-27,
   6 near-zero modes, 0 negative.
6. Margins: 2.16779639899 below the row (-513.275944); 2.16779667224 below the polished posted file. Both far exceed 1e-4.
7. Coordination, cutoff 1.45. Object: {6:28, 7:6, 8:4, 9:48, 10:20, 11:4, 12:43, 14:32, 15:10}: 43 Z12, 32 Z14, 10 Z15, no Z13 or
   Z16, as claimed. Posted: {6:14, 8:50, 9:34, 10:2, 12:64, 13:17, 15:1, 16:13}: as claimed. Cutoffs 1.40, 1.50 and 1.55 give
   the same counts; the object has no pair distance between 1.3006 and 1.7419.
8. Radius of gyration: 2.8591 (object), 2.9166 (posted). Claimed 2.859 and 2.917.
9. Crystal match, own code (atom-triple seeds, Kabsch refinement, optimal one-to-one assignment within 0.30):
   - sigma, with cell and sites relaxed by me under this potential (a 3.9345, c 2.0549): 195 of 195, largest deviation 0.151.
   - sigma, textbook sites in that cell: 195 of 195, largest deviation 0.151.
   - A15, relaxed (a 2.0352): 113 of 195.
   - The posted file against sigma: best found 106.
10. Four unsubmitted objects (data/unsubmitted_same_author_*): N 212, 223, 241, 249 are present. E = -560.714337570, -591.480399217,
    -642.917777960, -665.937183945, each with 6 zero and 0 negative modes. Best match I found with the object: 119, 123, 124, 116 atoms
    (mirror images give the same). The maximum, 124 at N 241, equals the claimed figure. Like the author's, mine are lower bounds.
11. Author's scripts, run last. code/check_independent.py: object E -515.4437403990, zero 6, neg 0; posted E -513.2759437267,
    |g| 1.54e-05, as REPRODUCE.md says. code/align_crystal.py: sigma 195 of 195 (largest deviation 0.163), A15 113 of 195; the same on
    a second run.
12. Determinism: second runs of my checker and of my alignment code gave byte-identical output (timing line excluded).
13. arXiv copies: totalResults 36; 30 entries plus 6. By title, none announces new modified-Dzugutov cluster minima; the only
    cluster-optimization title is the database authors' own paper of 2000.

## Caveats (none changes the verdict)
- A15 113 is for the equilibrium lattice constant only. With the A15 lattice scaled by 0.98 or 0.99 I find 117. CLAIM.md does not label
  113 as a lower bound or as tied to one lattice constant. The contrast with 195 of 195 for sigma stands.
- The coordination figures are raw neighbour counts. Of the object's 43 Z12 atoms, 35 have a closed 12-vertex Frank-Kasper shell; all
  32 Z14 and 10 Z15 do. In the posted file, 63 of 64 Z12 and 13 of 13 Z16 do, but none of the 17 Z13 or the Z15.
- The claim has no proof and no exhaustive search, so there were no proof steps to re-derive. Global optimality is not claimed.

## Not checked (cannot be checked from the folder)
- How the object was made, and that no posted, public or other-N object was a parent.
- The edit-beam bars. data/edit_beams_195.txt records best -513.27594373 over 13 beams, consistent with the claim, but it names only 4 of
  them and the beam code is not included. I did not rerun them.
- The other public objects listed (pull requests, GitHub, Zenodo) and that none is at N = 195; the two general web searches.
- Fetch times, HTTP codes and whether the live table still shows this row. I checked only the saved copies, and made no network request.
- Google Scholar: the author says it was not searched, so the full criterion is not met or claimed. This verdict covers the stated
  partial win p1 and the numerical claim only.

pass: true
