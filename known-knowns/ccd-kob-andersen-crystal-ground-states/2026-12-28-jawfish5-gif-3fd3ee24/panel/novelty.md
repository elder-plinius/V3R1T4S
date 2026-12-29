# Skeptic: NOVELTY
context: fresh isolated subagent launched by the coordinator with no prior conversation; independent literature and database search
date: 2026-12-28

Scope: partial win p1 of `ccd-kob-andersen-crystal-ground-states`, a periodic 4:1 Kob-Andersen cell with N = 720 (576 A + 144 B). The p1 criterion compares against the lowest value hosted by the Cambridge Cluster Database (CCD), using Stoddard-Ford (SF) quadratic smoothing at rc = 2.5 sigma_ab and zero pressure. Energies below are per atom in units of eps_AA.

## Live CCD

- Fetched https://www-wales.ch.cam.ac.uk/CCD.html and the linked crystal files on 2026-12-28 at about 16:09 MT (23:09 UTC); all returned HTTP 200. The "Binary Lennard-Jones Crystals" section links the older Middleton et al. page and three Amsler-Goedecker files, all last modified 2011-02-28. KNOWN.
- https://www-wales.ch.cam.ac.uk/~wales/CCD/NEW_BINARY_LJ_MINIMA/BLJ_60_prim.ascii : N = 60, SF -7.4903.
- https://www-wales.ch.cam.ac.uk/~wales/CCD/NEW_BINARY_LJ_MINIMA/BLJ_256_prim.ascii : N = 256, SF -7.4281.
- https://www-wales.ch.cam.ac.uk/~wales/CCD/NEW_BINARY_LJ_MINIMA/BLJ_320_prim.ascii : N = 320, SF -7.5015. This is the lowest zero-pressure value hosted.
- All three live files are identical to the copies in `baselines/`. My own full periodic lattice sum gives SF energies -7.4903298249 (N = 60), -7.4280944895 (N = 256) and -7.5015459909 (N = 320). The same calculation on `object/BLJ_720_p1_record.ascii` gives -7.5154280847 for 576 A + 144 B. NUMERICAL.
- The improvement over BLJ320 is 0.0138820939 per atom. The p1 threshold is -7.5025459909, so the margin requirement is met. No zero-pressure SF value at or below -7.5025 per atom is listed. NUMERICAL.
- The older page https://www-wales.ch.cam.ac.uk/~tfm21/bljcryst/BLJ.html (last modified 2018-02-26) lists fixed-density 1.2 structures. Its SF (cutoff 2.5) values are -7.08 and -7.18 (N = 60), -7.20 (N = 256) and -7.33 (N = 320). Its plain KA shifted column lists numerically lower values, -7.68, -7.77, -7.87 and -7.99 respectively; those use a different potential and are not comparable to SF energies. http://www.junlilab.org/database/BLJ3.html mirrors this older table. KNOWN.
- The directory https://www-wales.ch.cam.ac.uk/~wales/CCD/NEW_BINARY_LJ_MINIMA/ also contains subdirectories 1.15/, 1.2/, 1.25/ and 1.3/, which hold finite binary clusters associated with Sicher, Mohr and Goedecker, not periodic KA crystals. KNOWN.

## Literature

- Amsler and Goedecker, J. Chem. Phys. 133, 224104 (2010), https://arxiv.org/abs/1007.2003 : same SF potential and zero pressure. The preprint reports -7.49 for a 60-atom cell with a pure-A region next to a mixed region. The lower N = 320 value is in the CCD files above. No lower same-convention value was found there. KNOWN.
- Fernández and Harrowell, Phys. Rev. E 67, 011403 (2003), https://journals.aps.org/pre/abstract/10.1103/PhysRevE.67.011403 : the lowest-energy ordered state is coexisting fcc A and CsCl AB. They identify infinitely many layered crystal structures close to this ground state and discuss the energy cost of interfaces in finite cells. Only the abstract was accessible. KNOWN.
- Fernández and Harrowell, J. Chem. Phys. 120, 9222 (2004), https://doi.org/10.1063/1.1689642 : zero-temperature lattice energies of ordered binary compounds and coexisting phases, including Ni3P and PuBr3. Only the abstract was accessible. KNOWN.
- Fernández and Harrowell, AIP Conf. Proc. 708, 496 (2004), https://arxiv.org/abs/1708.03408 : zero pressure, plain truncate-and-shift at 2.5 sigma_ij. For x_B from 0 to 0.5 the most stable state is fcc A + CsCl AB; at x_B = 0.25, PuBr3 and other compounds lie higher. For x_B = 0.2 they report an amorphous minimum of -7.92 and say every crystalline state they identified is lower. This is a published zero-pressure 4:1 value numerically below the claim, but under the plain shifted potential. KNOWN.
- Toxvaerd, Schrøder and Dyre, arXiv:0712.0377 (https://arxiv.org/abs/0712.0377), and the related 2009 work on stability of supercooled binary mixtures: crystallization of KA at density 1.2 proceeds by phase separation, and the T = 0 equilibrium phase is cited as coexisting fcc A and CsCl AB. No comparable zero-pressure SF energy was found. KNOWN.
- Pedersen, Schrøder and Dyre, Phys. Rev. Lett. 120, 165501 (2018), https://arxiv.org/abs/1803.08956 : plain truncate-and-shift at 2.5 sigma. They describe alternating layers of CsCl and pure-A fcc as already known to have low energy at T = 0, and mention Al2Cu, Fe3C and Ni3P as low-energy structures at T = 0 and p = 0. PuBr3 is stable only in a narrow composition range near 26% B. Their tabulated energies are at melting and p = 10.19, so they are not zero-pressure T = 0 values. KNOWN.
- Ingebrigtsen, Dyre, Schrøder and Royall, Phys. Rev. X 9, 031016 (2019), https://arxiv.org/abs/1804.01378 : nucleation mechanism through compositional fluctuations into A-rich regions. The abstract gives no competing crystal energy; the full-text fetch timed out. KNOWN.
- Fomin and Chtchelkatchev, J. Chem. Phys. 161, 204504 (2024), https://arxiv.org/abs/2409.00710 : USPEX search with up to 80 atoms per cell, truncated and shifted at 2.5 sigma_AA. The convex hull has no stable intermediate compound between pure A and the 1:1 composition. No comparable zero-pressure SF energy is given. KNOWN.
- Recent searches and an arXiv query for KA crystal papers, including Kumawat et al. (https://arxiv.org/abs/2611.36416, November 2026), turned up no later claim of a lower zero-pressure SF energy. KNOWN.

## Like-for-like comparison

My calculations, NUMERICAL. The KA column is the plain potential shifted to zero at 2.5 sigma_ab; finite cells were evaluated at their SF-relaxed coordinates without re-relaxing.

| Structure | SF, cutoff 2.5 sigma_ab | Plain shifted KA, cutoff 2.5 sigma_ab |
|---|---|---|
| CCD BLJ320 | -7.5015459909 | -8.2090661764 |
| Claim, N = 720 | -7.5154280847 | -8.2245190647 |
| Bulk fcc A | -6.80362371 | -7.46326204 |
| Bulk CsCl AB | -8.75686278 | -9.56784966 |
| Bulk coexistence limit, 0.6 fcc A + 0.4 CsCl AB | -7.58491934 | -8.30509709 |

The two conventions differ by roughly 0.7 per atom. Under SF, the claim beats every CCD-hosted structure. It remains 0.06949125 per atom above the SF bulk coexistence limit, which is consistent with an interface cost.

## Competing V3R1T4S claims

- `known-knowns/ccd-kob-andersen-crystal-ground-states/` contains only this submission. No other entry in `known-knowns/`, `sealed-envelopes/` or `TROPHY_CASE.md` claims this target. The existing `ccd-binary-lennard-jones-clusters` package and closed PR #799 concern finite clusters.
- The cached PR list (1565 pull requests: 613 open, 952 closed; latest update 2026-12-28 10:41 MT) contains no claim for this target. A live GitHub search for "kob-andersen" in elder-plinius/V3R1T4S returned no issues or PRs, and the live list of newest PRs showed nothing newer than the cache.

## What is and is not new

- New relative to the CCD-listed record: yes. This explicit finite periodic cell has a lower SF zero-pressure energy than any 80:20 KA crystal hosted by CCD, and I found no prior public source giving an explicit finite periodic 4:1 structure with an equal or lower energy under the same SF convention. It is not a replication, rescaling or local polish of a hosted CCD structure.
- New physics: no. Coexistence of fcc A and CsCl AB, including layered arrangements, has been the known low-energy state of this model since Fernández and Harrowell (2003). The target description itself states that such arrangements approach about -7.585 per atom and defines p1 as an improvement over the hosted CCD value. The contribution is a specific semi-coherent 2x2 fcc(100) / 3x3 CsCl(100) interface construction that realizes part of that known gain in a finite cell.
- The cell is not the global minimum, and larger versions of the same known coexistence structure are expected to have still lower energies. Nothing is claimed for the fixed-size N = 60 or N = 320 records.
- Limitations: the full texts of Fernández and Harrowell 2003 and JCP 2004 were not available, and the Ingebrigtsen et al. and Toxvaerd papers were not read in full. Those papers could contain numerical values or coordinates that were not indexed in the material I read. The search was time-bounded and cannot prove that no prior structure exists.

verdict: SURVIVES for p1 only; the N = 720 cell beats the live CCD record under the same SF convention, and no prior explicit structure with equal or lower energy was found, but the fcc A + CsCl AB physics is long known.
pass: true
