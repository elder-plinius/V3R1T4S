# Sutton-Chen clusters: audit of the 234 posted Cambridge Cluster Database point files (partial win p2)

- Target: `ccd-sutton-chen-clusters` (`known-unknowns/packings-physics/ccd-sutton-chen-clusters.md`)
- Submission id: `2026-12-28-jawfish5-gif-ac6639ae`
- Author: jawfish5-gif, with AI assistance from Grok Bot (Newton)
- Status: **CONFIRMED_PARTIAL**. Three fresh isolated skeptics (reproduce, novelty, criterion) passed this partial win; see `panel/`.

## What
> confirmed_scope: The audit table object/sc_p2_audit.csv reports the audit and re-polishing of all 234 Cambridge Cluster Database Sutton-Chen point files (12-6, 9-6 and 10-8; N = 3..80) as fetched on 2026-12-28, finding under the true parameters of each variant that exactly two files, 9-6/points/23 and 10-8/points/21, do not reproduce their table energies within 1e-4 when block 1 is read (while 10-8/points/21 does reproduce its value in blocks 6 to 8), that 10-8/points/12 has only a header format defect and reproduces its value, and that no polished block ends more than 1e-3 below its table energy, constituting partial win p2.

This is an audit (data-integrity) partial win. It is not a new minimum and does not claim any lower energy for any cluster.

Reading rules used (the table pages say: "The first line contains the values of the parameters in the Sutton-Chen potential epsilon, c, a, n and m", followed by the coordinates):
- A file is split into consecutive blocks of N + 1 non-blank lines. "Parsed" means block 1, which is what a reader loading one structure from the top of the file obtains.
- Energies use the true parameters of the variant directory (12-6: n = 12, m = 6, c = 144.41; 9-6: n = 9, m = 6, c = 39.432; 10-8: n = 10, m = 8, c = 34.408), not the file header. The header is used only to describe defects.
- Polished drops are measured against the table energy: a polished drop is the table energy minus the polished energy. It is not the change from the starting energy of the file.
- `parsed_E` and `polished_E` are the block-1 energy and the energy after analytic-gradient L-BFGS polishing of block 1. `reproduced_1e-4` is yes when |parsed_E - table_E| <= 1e-4. `drop_gt_1e-3` is yes when the lowest polished energy reached from any block of the file is more than 1e-3 below table_E.
- Energies are printed to 6 decimals; the tables give 4 decimals.

These reading rules were set after the first audit; see the disclosure in `how-we-built-it/RETROSPECTIVE.md`.

Audit summary: 2 failing files plus 1 format defect. Of the 234 posted files, reading block 1 of each file under the true parameters of its variant, exactly 2 fail to reproduce their table energy within 1e-4: `9-6/points/23` (which is the 10-8 N = 23 file) and `10-8/points/21` (block 1 of an 8-frame trajectory; blocks 6 to 8 do reproduce its table energy). `10-8/points/12` has a format defect (its block-1 header reads n = 0, m = 0) and a second block with slightly different coordinates, but both blocks reproduce its table energy. No polished block ends more than 1e-3 below its table energy. NUMERICAL.

Findings:
| file | table_E | block 1 parsed_E | block 1 polished_E | p2 reading |
|---|---|---|---|---|
| 9-6/points/23 | -5191.4317 | -5186.939496 | -5191.431656 | not reproduced within 1e-4 (difference +4.4922); flagged |
| 10-8/points/21 | -5439.9207 | -5274.698414 | -5439.920748 | block 1 not reproduced (difference +165.2223); best block (8) gives -5439.920748, which reproduces; flagged under the block-1 reading |
| 10-8/points/12 | -3005.9274 | -3005.927418 | -3005.927418 | reproduced; format defect only (26 lines, 2 blocks with slightly different coordinates, block-1 header n = 0, m = 0); not flagged by the p2 energy tests |

The other 231 files are single blocks with their own variant's header, and all reproduce within 1e-4 (largest deviation below 5e-5). Polished drops are measured against the table energy. Polishing block 1 of either flagged file reaches its table value, so neither is a drop below the table, even though the energy of each falls by more than 1e-3 from the starting energy of its block 1. No polished energy of any file, from any block, is more than 1e-3 below its table value.

## Check it yourself
From this folder, in a fresh shell (needs `sh`, coreutils, `curl`, `gcc` and `python3` with only the standard library, plus internet access for the first run):
```sh
sh verify-it-yourself/run_checks.sh
```
Expected last line: `PASS`. Rough laptop time: about a minute. The script checks `SHA256SUMS` and the pinned hashes of `object/sc_p2_audit.csv`, the frozen `how-we-built-it/PREREG.md`, and both checker sources. It downloads the six CCD files on the first run into a cache outside the package (`${V3R_CACHE:-$HOME/.cache/v3r1t4s-sc-p2}`), verifies their pinned sha256 values, and stops on any request error or mismatch. All checks and controls reuse that download. The script then compiles `verify-it-yourself/sc_p2_verify.c` into a temporary directory, calibrates the true parameters on 10 posted files per variant to 1e-4, regenerates the 234-row audit table from the cached baseline data and compares it byte for byte with `object/sc_p2_audit.csv`, asserts the properties of the 2 failing files and the 1 format defect, runs an independent pure-stdlib Python cross-check of the block-1 energies and flags, and requires the negative controls NC1 to NC9 to be rejected. Real output is in `verify-it-yourself/RECEIPTS.md`.

## Compared to
Cambridge Cluster Database, Sutton-Chen tables of Doye and Wales (New J. Chem. 1998), re-fetched with single plain requests on 2026-12-28 (HTTP 200 for all six files; byte-identical to the copies fetched earlier that day):

| variant | table page | points archive | rows / files |
|---|---|---|---|
| 12-6 | https://www-wales.ch.cam.ac.uk/~wales/CCD/jon/structures/SC/12-6/table.12-6.html | .../SC/12-6/points/all.tar | 78 / 78 |
| 9-6 | https://www-wales.ch.cam.ac.uk/~wales/CCD/jon/structures/SC/9-6/table.9-6.html | .../SC/9-6/points/all.tar | 78 / 78 |
| 10-8 | https://www-wales.ch.cam.ac.uk/~wales/CCD/jon/structures/SC/10-8/table.10-8.html | .../SC/10-8/points/all.tar | 78 / 78 |

Fetch times and sha256 values are in `the-record-we-beat/record.md` and `baselines/SOURCES.md`. The CCD pages and point files are not included in this package; the check downloads them into the external cache.

## Not claimed
- No full win and no new or lower minimum is claimed for any Sutton-Chen cluster. The search part of the run found no improvement.
- 10-8/points/12 is reported as a format defect, but it is not claimed to fail the p2 energy tests: under the true 10-8 parameters its block-1 coordinates reproduce the table value, as does its second block with slightly different coordinates.
- The flagged files are not claimed to hide a lower minimum: polishing them returns the table value.
- The earlier search observation that the posted 10-8 N = 58 table value is superseded by GrowPAL 2024 concerns the global minimum in the literature, not the posted file; the posted 10-8/points/58 file reproduces its table value and does not polish to more than 1e-3 below its table energy.

## Credits
- Jonathan P. K. Doye and David J. Wales, New J. Chem. 22, 733 (1998), arXiv:cond-mat/9711038, for the Sutton-Chen cluster minima and the posted point files.
- David J. Wales and the Cambridge Cluster Database, https://www-wales.ch.cam.ac.uk/~wales/CCD/jon/structures/SC.html, for hosting the tables and point files.
- J. P. K. Doye and D. J. Wales, the Sutton-Chen potential parameterizations as posted on the CCD potential page.
- Protocol: V3R1T4S, https://github.com/elder-plinius/V3R1T4S.
- Author: jawfish5-gif, with AI assistance from Grok Bot (Newton).
