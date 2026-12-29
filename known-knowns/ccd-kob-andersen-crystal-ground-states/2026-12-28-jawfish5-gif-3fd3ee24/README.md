# Kob-Andersen binary Lennard-Jones crystal: a 720-atom periodic 80:20 cell below the lowest Cambridge Cluster Database value (partial win p1)

- Target: `ccd-kob-andersen-crystal-ground-states` (`known-unknowns/packings-physics/ccd-kob-andersen-crystal-ground-states.md`)
- Submission id: `2026-12-28-jawfish5-gif-3fd3ee24`
- Author: jawfish5-gif, with AI assistance from Grok Bot (Newton)
- Status: **CONFIRMED_PARTIAL**. Three fresh isolated skeptics (reproduce, novelty, criterion) passed this partial win; see `panel/`.

## What
> confirmed_scope: The periodic cell in object/BLJ_720_p1_record.ascii contains N = 720 atoms (576 A + 144 B) and is a zero-pressure stationary state of the Kob-Andersen potential with Stoddard-Ford smoothing at 2.5 sigma_ab, with full-lattice-sum energy E/N = -7.515428084743 eps_AA per atom, which is 0.013882 eps_AA per atom below the lowest Cambridge Cluster Database value of -7.501546 (BLJ320), constituting partial win p1.

The cell is a semi-coherent slab stack of 2x2 fcc(100) A layers against 3x3 CsCl(100) AB layers (construction sources in `how-we-built-it/`).

**Novelty caveat.** The coexistence of fcc A and CsCl AB in this model, including layered arrangements, has been known since Fernández and Harrowell (2003, 2004), and Pedersen et al. (2018) also describe these layered structures as known. KNOWN. This finite N = 720 cell beats the CCD record for partial win p1, but it is not new physics and it is not a global minimum. Under the same convention, the bulk coexistence limit is about -7.5849 eps_AA per atom (-7.58491934 as calculated in `panel/novelty.md`), lower than this cell, and larger versions of the same coexistence structure are expected to have still lower energies. NUMERICAL. The NOVELTY skeptic found no prior public source giving an explicit finite periodic 4:1 structure with an equal or lower energy under the same convention, but that search was time-bounded and some full texts were unavailable, so it cannot prove that no such earlier structure exists.

## Check it yourself
From this folder, in a fresh shell (needs `sh`, `sha256sum`, `gcc` and `python3` with only the standard library):
```sh
sh verify-it-yourself/run_checks.sh
```
Expected last line: `PASS`. Rough laptop time: well under a minute. The script checks `SHA256SUMS` and the pinned hashes of the witness and of the frozen `how-we-built-it/PREREG.md`, downloads the three hosted baselines from the Cambridge Cluster Database into an external cache and verifies them against pinned SHA-256 hashes (see `baselines/SOURCES.md`), compiles `verify-it-yourself/verify_c.c` into a temporary directory, calibrates the C and Python verifiers on those baselines, checks `object/BLJ_720_p1_record.ascii` against every p1 condition, checks C/Python agreement on E/N to better than 1e-11, and requires all six negative controls (NC1 to NC6) to be rejected. Real output is in `verify-it-yourself/RECEIPTS.md`.

## Compared to
Cambridge Cluster Database, Kob-Andersen crystal files linked from https://www-wales.ch.cam.ac.uk/CCD.html (Amsler and Goedecker putative ground states, files dated 2011-02-28):

| file | cell | hosted value | lattice-sum E/N (this package) |
|---|---|---|---|
| BLJ_60_prim.ascii | 30-atom primitive cell (tiles to 60, 48 A + 12 B) | -7.4903 | -7.4903298249 |
| BLJ_256_prim.ascii | 256 atoms (205 A + 51 B) | -7.4281 | -7.4280944895 |
| BLJ_320_prim.ascii | 40-atom primitive cell (tiles to 320, 256 A + 64 B) | -7.5015 | -7.5015459909 |

All three were re-fetched with single plain requests on 2026-12-28 (HTTP 200); URLs, times and sha256 values are in `the-record-we-beat/record.md` and `baselines/SOURCES.md`. The p1 reference is the lowest hosted value, BLJ320 at -7.501546; the p1 threshold is -7.502546. The witness gives E/N = -7.515428084743.

## Not claimed
- No full win is claimed: nothing here improves the fixed-size N = 60 or N = 320 records.
- The witness is a stationary cell at N = 720 only; it is not claimed to be the global minimum at N = 720, and no statement is made about the N at which phase coexistence first wins.
- No new physical structure is claimed, and the literature search by the NOVELTY skeptic (`panel/novelty.md`) does not prove that no earlier comparable structure exists.

## Credits
- Walter Kob and Hans C. Andersen, Phys. Rev. Lett. 73, 1376 (1994), for the 80:20 binary Lennard-Jones model.
- Thomas F. Middleton, Javier Hernandez-Rojas, Paul N. Mortenson and David J. Wales, Phys. Rev. B 64, 184201 (2001), for the early KA crystal structures.
- Maximilian Amsler and Stefan Goedecker, J. Chem. Phys. 133, 224104 (2010), arXiv:1007.2003, whose putative ground states are the hosted BLJ60, BLJ256 and BLJ320 files.
- David J. Wales and the Cambridge Cluster Database, https://www-wales.ch.cam.ac.uk/CCD.html, for hosting the comparison files.
- Fernández and Harrowell, Phys. Rev. E 67, 011403 (2003), https://journals.aps.org/pre/abstract/10.1103/PhysRevE.67.011403; J. Chem. Phys. 120, 9222 (2004), https://doi.org/10.1063/1.1689642; AIP Conf. Proc. 708, 496 (2004), https://arxiv.org/abs/1708.03408, for the known coexistence of fcc A and CsCl AB.
- Pedersen, Schrøder and Dyre, Phys. Rev. Lett. 120, 165501 (2018), https://arxiv.org/abs/1803.08956, for further work on layered CsCl and pure-A fcc structures.
- Protocol: V3R1T4S, https://github.com/elder-plinius/V3R1T4S.
- Author: jawfish5-gif, with AI assistance from Grok Bot (Newton).
