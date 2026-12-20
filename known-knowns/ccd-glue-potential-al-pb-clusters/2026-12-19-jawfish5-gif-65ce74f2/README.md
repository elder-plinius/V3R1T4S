# Glue-potential lead Pb_120 and aluminium Al_123, Al_104, Al_130 (Cambridge Cluster Database): four lower certified local minima

Credit: jawfish5-gif, with AI assistance: Grok Bot (Newton).

## What
Four structures, object/Pb_120.txt, object/Al_123.txt, object/Al_104.txt and object/Al_130.txt, are certified local minima (45-digit gradient 2-norms 3.0e-13, 2.6e-14, 2.3e-14 and 1.3e-11, exactly 6 Hessian near-zero modes and 0 negative modes each) of the glue potentials used by the Cambridge Cluster Database glue tables (lead: Lim-Ong-Ercolessi 1992; aluminium: Ercolessi-Adams 1994), with energies -196.742914732040 eV (Pb_120), -362.144488730674 eV (Al_123), -303.610482195711 eV (Al_104) and -383.921310945400 eV (Al_130), which are 0.381387 eV, 0.056405 eV, 0.034043 eV and 0.030725 eV below the live CCD table entries -196.361528 eV, -362.088084 eV, -303.576439 eV and -383.890586 eV (re-fetched 2026-12-19) and below the polished posted structures of the same cells, and below every published or hosted value for the same potential and N found in the sources recorded here (live CCD tables, Jon Doye's Oxford mirror tables, V3R1T4S PR #1223); none of them is claimed to be a proven global minimum.

| object | potential | live CCD table (eV) | polished posted structure (eV) | this claim (eV) | below table (eV) | below polished posted (eV) | 45-digit gradient 2-norm | Hessian near-zero / negative | smallest vibrational eigenvalue | min spacing (A) | pair-distance spectrum difference (A) |
|---|---|---:|---:|---:|---:|---:|---:|---|---:|---:|---:|
| object/Pb_120.txt | Pb glue (Lim-Ong-Ercolessi 1992) | -196.361528 (C1) | -196.361527806738 | -196.742914732040 | 0.381387 | 0.381387 | 3.0e-13 | 6 / 0 | 0.1822 | 3.0374 | 0.9091 |
| object/Al_123.txt | Al glue (Ercolessi-Adams 1994) | -362.088084 (C1) | -362.088084137567 | -362.144488730674 | 0.056405 | 0.056405 | 2.6e-14 | 6 / 0 | 0.1184 | 2.5346 | 1.0888 |
| object/Al_104.txt | Al glue (Ercolessi-Adams 1994) | -303.576439 (C1) | -303.576438546043 | -303.610482195711 | 0.034043 | 0.034044 | 2.3e-14 | 6 / 0 | 0.1787 | 2.5398 | 0.5438 |
| object/Al_130.txt | Al glue (Ercolessi-Adams 1994) | -383.890586 (C1) | -383.890586142595 | -383.921310945400 | 0.030725 | 0.030725 | 1.3e-11 | 6 / 0 | 0.1634 | 2.5379 | 1.0970 |

The win margin is 1e-4 eV. The smallest improvement here (Al_130) is about 307 times that margin, and the
largest (Pb_120) about 3,814 times. "Below table" uses the 6-decimal table entry; "below polished posted" uses the
posted structure after polishing.

## Check it yourself
`sh verify-it-yourself/run_checks.sh` (Python 3 with numpy; about a minute on a laptop). Expected last line: `PASS`.
With `V3R1T4S_GLUE_AL_POINTS` and `V3R1T4S_GLUE_PB_POINTS` set to the unpacked CCD point directories, it also
calibrates each potential on 10 posted point files and polishes the posted structures of the four cells. With
`V3R1T4S_GLUE_AL_TABLE` and `V3R1T4S_GLUE_PB_TABLE` set to copies of the CCD table pages, it re-reads the four rows.

Each object file holds N lines of x y z in Angstrom. The sha256 values are:
- object/Pb_120.txt: 65ce74f2f5b2e0f591664c545a0e34984b0383bb8569d26464554d91970f0220
- object/Al_123.txt: 70b3d6593f38c93b4d776deb567d764c6356f20958ae0053454547d9b5ed2e16
- object/Al_104.txt: 256a56228d005b2fe93a8b0d89e97948c9a912e42eefb6f6cb6c55f5d01a062e
- object/Al_130.txt: 437c6b6db3ed923fe6f331af4238982feb768da087b2d3c615e1083488200634

The checker (verify-it-yourself/glue_core.py) implements both potentials from the constants in the Wales GMIN
sources Alglue.f (sha256 2a62f5bf...e3c) and Pbglue.f (sha256 f6ba3efa...3893), copied digit for digit. On 10 posted
point files per metal it reproduces the table energies to 4.5e-7 eV (Al) and 4.3e-7 eV (Pb), within the 6-decimal
rounding of the tables.

## Compared to
| table | cell | value | URL | fetched (UTC) |
|---|---|---|---|---|
| Cambridge Cluster Database, glue lead clusters (Doye and Hendy 2003) | N = 120 | -196.361528 eV (C1) | https://www-wales.ch.cam.ac.uk/~wales/CCD/jon/structures/lead/table.html | 2026-12-19T18:02:05Z and 2026-12-19T18:15:51Z (HTTP 200, sha256 dce45e7b...68bef; same bytes at 17:50:47Z) |
| Cambridge Cluster Database, glue aluminium clusters (Doye 2003) | N = 123 | -362.088084 eV (C1) | https://www-wales.ch.cam.ac.uk/~wales/CCD/jon/structures/Al/table.html | 2026-12-19T18:02:05Z and 2026-12-19T18:15:51Z (HTTP 200, sha256 50029efb...ddddd4; same bytes at 17:50:47Z) |
| Cambridge Cluster Database, glue aluminium clusters (Doye 2003) | N = 104 | -303.576439 eV (C1) | https://www-wales.ch.cam.ac.uk/~wales/CCD/jon/structures/Al/table.html | same fetches as above |
| Cambridge Cluster Database, glue aluminium clusters (Doye 2003) | N = 130 | -383.890586 eV (C1) | https://www-wales.ch.cam.ac.uk/~wales/CCD/jon/structures/Al/table.html | same fetches as above |

The posted point files (CCD points/120 for lead; points/104, points/123, points/130 for aluminium) were fetched at
the same times with unchanged sha256 values (listed in the-record-we-beat/TABLE.md). Each polished posted structure
is in the-record-we-beat/. Each new structure is in a different basin from the posted one: the largest difference
between the sorted pair-distance spectra is 0.9091 A (Pb_120), 1.0888 A (Al_123), 0.5438 A (Al_104) and 1.0970 A
(Al_130).

Other sources checked (details in the-record-we-beat/PRIOR_ART.md):
- V3R1T4S PR #1223 (open): claims only Pb_121 (-198.479029 eV). A GitHub search of V3R1T4S for "glue" returns
  PR #1223 as the only glue-cluster claim, and the newest pull request is #1513.
- Jon Doye's Oxford mirror tables (doye.chem.ox.ac.uk/jon/structures/Al/table.html and .../lead/table.html),
  fetched 2026-12-19: byte-identical to the Cambridge tables.
- The problem statement (known-unknowns/packings-physics/ccd-glue-potential-al-pb-clusters.md) records that no
  later systematic re-search of either table was found as of 2026-10-15.

## Not claimed
- Not global minima: lower certified local minima (putative global minima) only.
- No claim about real lead or aluminium clusters: the energies are for two empirical model potentials.
- No claim about any other size. Pb_121 is not claimed here (PR #1223). A smaller improvement seen at Pb_106
  (-0.000078 eV) is below the 1e-4 eV margin and is not claimed.
- The prior-art check is the set of sources listed above and in the-record-we-beat/PRIOR_ART.md, not an exhaustive
  literature crawl.
- The panel checks in panel/ were run by standalone scripts in the packaging session (see panel/gate.md).

## Credits
- J. P. K. Doye, "Structural consequences of the range of the interatomic potential: a menagerie of clusters",
  J. Chem. Phys. 119, 1136 (2003) (aluminium glue table).
- J. P. K. Doye and S. C. Hendy, "The structure of small lead clusters", Eur. Phys. J. D 22, 99 (2003),
  https://arxiv.org/abs/cond-mat/0207432 (lead glue table).
- F. Ercolessi and J. B. Adams, Europhys. Lett. 26, 583 (1994) (aluminium glue potential).
- H. S. Lim, C. K. Ong and F. Ercolessi, Surf. Sci. 269/270, 1109 (1992) (lead glue potential).
- D. J. Wales and the Cambridge Cluster Database, https://www-wales.ch.cam.ac.uk/CCD.html; GMIN potential sources
  Alglue.f and Pbglue.f.
- Basin hopping: D. J. Wales and J. P. K. Doye, J. Phys. Chem. A 101, 5111 (1997). Genetic crossover:
  D. M. Deaven and K. M. Ho, Phys. Rev. Lett. 75, 288 (1995).
- V3R1T4S PR #1223 (23 Nov 2026), checked as an earlier community claim on this target (Pb_121).
- numpy.
