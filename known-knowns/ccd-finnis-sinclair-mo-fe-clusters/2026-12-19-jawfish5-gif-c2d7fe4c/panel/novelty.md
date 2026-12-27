# NOVELTY review: ccd-finnis-sinclair-mo-fe-clusters, Finnis-Sinclair Fe (1986 modified parameters), N = 74

context: run in a fresh independent subagent session on 2026-12-27 with access only to the isolated claim bundle (claim/) and the novelty task; no other directory of the working tree and no prior panel file was read. Public elder-plinius/V3R1T4S content was queried through the GitHub API as the novelty mandate requires.

role: NOVELTY skeptic
review_date: 2026-12-27
object: claim/object/Fe_74.txt
object_sha256: c2d7fe4cdd48fc2c5316dc60071fe528f0e5711a5bc05e3637e98db504240b74 (recomputed, matches the claim)
claimed: certified local minimum at -266.726084348286 eV, 0.027365 eV below the CCD FS_Fe N = 74 entry; not claimed to be a global minimum.

## 1. Primary table, fetched once

- URL: https://www-wales.ch.cam.ac.uk/~wales/CCD/FS_Fe/iron_fs.html
- Fetch time: 2026-12-27T17:36:32Z (10:36 AM MT), single fetch, no retry
- HTTP status: 200, 27714 bytes
- sha256 of the live page: 0f1edac7ef2bccbe49a73dcbc95886b8683995c9648e4fd7fe25eef8afab79e6 (byte-identical to the recorded copy claim/inputs/FS_Fe_iron_fs.html)
- Live N = 74 row: point group Cs, energy -266.6987191961 eV
- Live neighbouring rows: N = 73 (C1) -262.9091537033 eV; N = 75 (Cs) -270.7741400783 eV
- Claimed object energy -266.726084348286 eV is strictly lower than the live table value by 0.027365152 eV (more than 1e-4 eV).

## 2. Literature, code and repository search (last 24 months)

- arXiv API, query all:"Finnis-Sinclair" AND all:cluster, sorted by submission date, 2026-12-27T17:43:14Z, HTTP 200: 2 entries (arXiv:2509.22183, collision cascades in niobium, not clusters; arXiv:1708.00096, 2017, transition-metal cluster structures). Neither reports a Finnis-Sinclair Fe N = 74 energy.
- arXiv API, query all:iron AND all:clusters AND all:"Finnis", 2026-12-27T17:44:42Z, HTTP 200: 0 entries.
- Web searches for "Finnis-Sinclair clusters global minima iron", Finnis-Sinclair iron cluster 74 atoms, and Finnis-Sinclair iron structures lower than the Cambridge Cluster Database: the top hits are the CCD FS_Fe page itself, the 2009 paper "Global minima of transition metal clusters described by Finnis-Sinclair potentials" (doi 10.1080/14786430903270668), and 2016 differential-evolution Fe-cluster papers (doi 10.1007/s11051-016-3361-x). No source found reports a Finnis-Sinclair Fe N = 74 value below -266.6987191961 eV other than this claim.
- GitHub repository search "finnis-sinclair cluster" (api.github.com, HTTP 200): 0 repositories. GitHub code search "Finnis-Sinclair" Fe_74: 0 hits.
- elder-plinius/V3R1T4S releases (api.github.com, HTTP 200): 0 releases, so no release assets to check.
- DataCite API: two attempts timed out with no response (curl exit 28); dataset search there is incomplete.
- TROPHY_CASE.md on elder-plinius/V3R1T4S main: no mention of Finnis-Sinclair or CCD.
- known-knowns/ on main: 98 entries, none for ccd-finnis-sinclair-mo-fe-clusters (the submissions live only on PR branches).
- Pull requests, open and closed, searched for "Finnis-Sinclair", "finnis", "ccd-finnis-sinclair-mo-fe-clusters", "Fe_74", "FS_Fe", "iron cluster", and closed-only variants: only PR #1513 (this claim, excluded) and PR #365 (open, unmerged, 2026-10-17, HindsightWise/V3R1T4S branch claim/2026-10-17-zerbytheboss-f5c10011 at 8a1f41a63df5ce8c3644466f09d184da2ca8a780). PR #365 claims 11 records (Mo_75, Mo_90, Fe_86, Fe_87, Fe_90, Fe_91, Fe_92, Fe_96, Fe_97, Fe_98, Fe_100), not Fe_74. Its 196-row audit lists Fe_74 with ccd_table_energy_eV -266.6987191961 and polished_ccd_energy_eV -266.69871919610836, and the same posted point-file sha256 f4ba563383f32f5ba7872ae183f9358af0e44ad6e2b1bfa5d4982fb0a4506521. It reports no lower Fe_74 structure. No closed PR matched.

## 3. Comparison with the published structures (independent computation with claim/verify-it-yourself/fscore.py)

- Object: 74 atoms, 40-digit energy -266.726084348285669 eV, gradient 2-norm 4.04e-23, Hessian with 6 near-zero modes and 0 negative eigenvalues.
- Bundled polished posted structure claim/the-record-we-beat/Fe_74_posted_polished_40digit.txt (sha256 ff6e47f81d184b50e58ddc2f618afb894e6042e5e457a936b5c3cbc165884997): energy -266.698719196108373 eV, which is 0.027365152 eV above the object.
- CCD posted points/74 from claim/inputs/FS_Fe_points.tgz (sha256 f4ba563383f32f5ba7872ae183f9358af0e44ad6e2b1bfa5d4982fb0a4506521): as posted -266.6987191961 eV; Newton-polished -266.6987191961 eV (gradient 5.9e-14). A local numerical polish of the published structure therefore gains nothing and stays 0.027365152 eV above the object.
- Distinct basin: largest difference of sorted pair-distance spectra, object vs polished posted Fe_74, is 1.0831 A (threshold 0.01 A). Relabelling, rotation, reflection or symmetry cannot change the spectrum or the energy, so the object is not a symmetry copy of the published structure.
- Deletion from the neighbouring published cell: each of the 75 single-atom deletions of the polished CCD points/75, re-polished, gives N = 74. The lowest is -266.590796776 eV (spectrum difference 1.0011 A from the object), which is above both the CCD Fe_74 value and the object. No deletion matches the object spectrum.
- Single-atom deletions of polished CCD points/73 give N = 72, not 74 (lowest -259.074477888 eV).
- Growth from the neighbouring published cell: polished CCD points/73 plus one added atom, 219 outward placements, re-polished. The lowest result is -265.775952269 eV, and none reaches the object energy or its spectrum.
- Conclusion: no trivial edit of a published object (deletion, restriction, relabelling, symmetry, local numerical polish, alone or combined) produces the claimed object or its energy. The object is a genuinely distinct basin and is strictly lower than the published CCD Fe_74 structure, its polish, and the trivial edits of the neighbouring published cells that were tried.

## 4. Limitations

- DataCite could not be reached (timeouts), so dataset deposits there were not searched.
- The growth test from Fe_73 used 219 placements, not an exhaustive set.
- Global minimality is not claimed and was not assessed.

## Verdict

The live CCD FS_Fe N = 74 value is -266.6987191961 eV. The object at -266.726084348286 eV strictly beats it by 0.027365152 eV, beats the polished posted structure by the same margin, is a distinct basin, and no competing lower or equal Finnis-Sinclair Fe N = 74 value was found in the literature, code, TROPHY_CASE.md, known-knowns/ or the open and closed pull requests. A tie was not found.

pass: true
