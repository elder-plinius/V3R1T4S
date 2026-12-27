# Finnis-Sinclair iron Fe_74 (Cambridge Cluster Database): a lower certified local minimum

Credit: jawfish5-gif, with AI assistance from Grok Bot (Newton).

Status: CONFIRMED_SOLUTION

Original discovery date: 2026-12-19. Prospective replication and fresh panel date: 2026-12-27.

confirmed_scope: object/Fe_74.txt is a certified local minimum of the Finnis-Sinclair Fe potential with the 1986 modified parameters, with energy -266.726084348286 eV, which is 0.027365 eV below the CCD FS_Fe N = 74 table entry -266.6987191961 eV and below the polished posted structure, and it is not claimed to be a global minimum.

## What
object/Fe_74.txt is a certified local minimum of the Finnis-Sinclair Fe potential with the 1986 modified parameters, with energy -266.726084348286 eV, which is 0.027365 eV below the CCD FS_Fe N = 74 table entry -266.6987191961 eV and below the polished posted structure, and it is not claimed to be a global minimum.

## Check it yourself
`sh verify-it-yourself/run_checks.sh` (Python 3 with numpy; a few seconds on a laptop). Expected last line: `PASS`.
With `V3R1T4S_FS_FE_POINTS` set to the unpacked CCD FS_Fe points directory (or points.tgz), it also calibrates the
potential on 10 posted Fe point files and polishes the posted Fe_74 structure. With `V3R1T4S_FS_FE_TABLE` set to a
copy of the CCD FS_Fe table page, it re-reads the Fe_74 row.
The file object/Fe_74.txt holds 74 lines of x y z in Angstrom (25 significant digits).
Its sha256 is c2d7fe4cdd48fc2c5316dc60071fe528f0e5711a5bc05e3637e98db504240b74.

## Compared to
| table | cell | value | URL | fetched (UTC) |
|---|---|---|---|---|
| Cambridge Cluster Database, Finnis-Sinclair Fe (Elliott, Shibuta, Wales 2009; 1986 modified Fe parameters) | N = 74 | -266.6987191961 eV (Cs) | https://www-wales.ch.cam.ac.uk/~wales/CCD/FS_Fe/iron_fs.html | 2026-12-19T16:36:11Z (HTTP 200, sha256 0f1edac7...79e6; same bytes at 16:10:56Z and 16:27:39Z) |

New value: -266.726084348285669 eV, 0.027365152 eV lower than the table entry (the win margin is 1e-4 eV; about 274 times
the margin). The posted N = 74 point file (sha256 f4ba5633...6521) has energy -266.698719196069 eV as published and
polishes to -266.698719196108373 eV, which is 0.027365152 eV above the new structure. The new structure is in a different
basin: the largest difference between the sorted pair-distance spectra of the two structures is 1.0831 A. The posted
structure has Cs symmetry (one mirror plane); the new structure has no symmetry element (C1).

Other reports checked for Fe_74 (details in the-record-we-beat/PRIOR_ART.md):
- V3R1T4S PR #365 (opened 17 Oct 2026, open): claims Mo_75, Mo_90, Fe_86, Fe_87, Fe_90, Fe_91, Fe_92, Fe_96, Fe_97,
  Fe_98, Fe_100; no claim on Fe_74. GitHub search for "finnis" or "sinclair" returns only PR #365.
- Y. Yang, X. Xu, C. He, Y. Wang, Y. Wen, Comput. Mater. Sci. 149 (2018) 416-423, Table 2: Fe_74 = -266.6987 eV (Cs).
- Y. Yang et al., J. Chem. Inf. Model. 63 (2023) 6727, supporting information Table S6: Fe_74 = -266.6987 eV (Cs).
- T.-D. Liu et al., J. Nanopart. Res. 18 (2016) 77: the abstract reports lower-energy FS Fe structures only for N = 83
  and 84; the full text is paywalled and was not seen.
- arXiv:1708.00096 (force-biased Monte Carlo, FS Fe): N = 5 to 60 only.

## Not claimed
- Not a global minimum: a lower certified local minimum (putative global minimum) only.
- No claim about real iron: the energy is for one empirical many-body model potential.
- No claim about any other size, or about molybdenum.
- The prior-art check is the set of sources listed above and in the-record-we-beat/PRIOR_ART.md, not an exhaustive
  literature crawl. The Liu et al. 2016 full text was not accessible.
- Original discovery and packaging date: 2026-12-19. That packaging run had no PREREG.md, and its three panel checks were written by standalone scripts in that single packaging session. Those original panel files are archived unchanged in how-we-built-it/panel-history-2026-12-19/.
- Prospective replication and fresh three-skeptic panel date: 2026-12-27. The files now in panel/ are those fresh independent reviews (reproduce, novelty and criterion, each pass: true). See panel/gate.md.

## Credits
- J. A. Elliott, Y. Shibuta and D. J. Wales, "Global minima of transition metal clusters described by Finnis-Sinclair
  potentials: a comparison with semi-empirical molecular orbital theory", Phil. Mag. 89, 3311-3332 (2009),
  doi:10.1080/14786430903270668; and the Cambridge Cluster Database (D. J. Wales et al.), https://www-wales.ch.cam.ac.uk/CCD.html
- M. W. Finnis and J. E. Sinclair, Phil. Mag. A 50, 45 (1984); Phil. Mag. A 53, 161 (1986) (the potential and the modified
  iron parameters).
- Basin hopping: D. J. Wales and J. P. K. Doye, J. Phys. Chem. A 101, 5111 (1997).
- Zerbytheboss / HindsightWise, V3R1T4S PR #365 (17 Oct 2026), checked as an earlier community claim on this target.
- Y. Yang et al. (2018), Y. Yang et al. (2023) and T.-D. Liu et al. (2016), checked as published FS Fe cluster studies.
- numpy.
