# Skeptic: REPRODUCE
context: written by a fresh, isolated subagent skeptic, launched separately with no prior conversation; neither an author nor a reviewer sharing context with the other skeptics
date: 2026-12-28

Written by a fresh, isolated subagent skeptic: not the same session, not role-play, and not a single shared context.

## What was checked
The p2 criterion of `known-unknowns/packings-physics/ccd-sutton-chen-clusters.md` reads: "Audit: re-polish all 3 x 78 posted point files and report any whose posted energy is not reproduced within 1e-4 or whose polished energy drops by > 1e-3."

The SHA-256 of `object/sc_p2_audit.csv` is `ac6639ae715043fe89bfcf3e7483a2262fc1553799db93e73ae3c3e8ce53ee85`, which matches `INDEX.csv` and the suffix of the submission id. PROVED-HERE.

## Live data
On 2026-12-28 I sent one plain request for each of the three table pages and each of the three `points/all.tar` archives under https://www-wales.ch.cam.ac.uk/~wales/CCD/jon/structures/SC/, identifying as `V3R1T4S-verifier`. All six requests returned HTTP 200, and their SHA-256 values equal those in `baselines/SOURCES.md`:

| variant | table SHA-256 | archive SHA-256 |
|---|---|---|
| 12-6 | `d30f405535fc02a94df4817b57b34566172f9f13746dd07ee19f690d8a1b225f` | `c04ef5ed5a4e942c583a62f5b2d7feea063b437cd76d41249a7dabf50bee5630` |
| 9-6 | `4c528a7d92090ff0b192c73110c062aae1661e837389076218dc93b0f185c138` | `dbf789d3ec82e7359de24b45f3588f961679507e2cbba21a85b096e118bd95d3` |
| 10-8 | `d85a6071b0d9751d003544de25fb9e249d192d8df86ad1f444759db2bde8c952` | `4f9ebbaab0deb87cb4a867209af3768c2459cba45cc649582a814bfeeb781f0c` |

Each archive contains N = 3..80. All three tables and all 234 point files stored in `baselines/` are byte-identical to my downloads. The package's fetch script also uses single plain requests and stops on errors. PROVED-HERE.

## Independent evaluator
Before reading any package code, I wrote a C evaluator and an L-BFGS polisher from scratch outside the package, plus a separate pure-Python energy evaluator. I did not copy or import package code. The energy is

`E = sum_i [ 1/2 sum_{j!=i} (1/r_ij)^n - c sqrt(rho_i) ]`, `rho_i = sum_{j!=i} (1/r_ij)^m`.

I took the parameters from https://www-wales.ch.cam.ac.uk/~wales/CCD/jon/structures/SC/potential.html : 12-6 uses c = 144.41, 9-6 uses c = 39.432, and 10-8 uses c = 34.408, with epsilon = a = 1. Every block was evaluated with the parameters of its variant, regardless of file headers. KNOWN.

## Exhaustive audit
I evaluated and polished every block of every file: 234 files, 242 blocks. The 10-8 table cell for N = 45 has no hyperlink; I read its value from the unlinked cell, so all 78 rows of each table were included. NUMERICAL.

| variant | N | table energy | my block-1 energy |
|---|---:|---:|---:|
| 12-6 | 3 | -1704.6905 | -1704.690505 |
| 12-6 | 13 | -10968.5082 | -10968.508212 |
| 12-6 | 40 | -37324.3708 | -37324.370820 |
| 12-6 | 80 | -78414.6271 | -78414.627118 |
| 9-6 | 3 | -480.8560 | -480.856037 |
| 9-6 | 13 | -2808.5765 | -2808.576507 |
| 9-6 | 40 | -9397.0850 | -9397.084998 |
| 9-6 | 80 | -19560.8966 | -19560.896558 |
| 10-8 | 3 | -633.7771 | -633.777103 |
| 10-8 | 13 | -3280.3843 | -3280.384264 |
| 10-8 | 40 | -10661.9303 | -10661.930308 |
| 10-8 | 80 | -21819.9952 | -21819.995203 |

Exactly two block-1 energies fail to reproduce the table within 1e-4: `9-6/points/23` and `10-8/points/21`. The other 232 agree with their tables. The largest absolute deviations among the reproduced files are 4.957e-5 (12-6, 78 of 78 reproduced), 4.979e-5 (9-6, 77 of 78) and 4.894e-5 (10-8, 77 of 78), consistent with the four-decimal rounding of the tables. NUMERICAL.

No polished block is more than 1e-3 below its table value. The most negative differences (polished minus table) are -4.844e-5 for 12-6, -4.946e-5 for 9-6 and -4.894e-5 for 10-8. Every block, including the additional blocks, finished within 1e-4 of its table energy, and the largest final gradient norm over all 242 blocks was 9.999e-9. My separate pure-Python evaluator recomputed 107 blocks and differed from the C evaluator by at most 7.28e-11. A second full run produced identical output. NUMERICAL.

## The three exceptional files

- **`9-6/points/23`:** table -5191.4317; under 9-6 parameters my energy is -5186.939496, a difference of +4.492204. The file is byte-identical to `10-8/points/23`, and its header specifies 10-8. Under 10-8 parameters its energy is -5990.738819, matching the 10-8 table value -5990.7388. Polishing under 9-6 gives -5191.431656. NUMERICAL.
- **`10-8/points/21`:** table -5439.9207; block 1 gives -5274.698414, a difference of +165.222286. Polishing block 1 gives -5439.920748. The file has 8 blocks. NUMERICAL.
- **`10-8/points/12`:** a two-block file. Block 1 has header epsilon = 1, c = 34.408, a = 1, n = 0, m = 0; block 2 has the correct 10-8 header and nearly the same coordinates. With the true 10-8 parameters both blocks give -3005.927418, matching the table value -3005.9274. This is a format defect only. NUMERICAL.

The `10-8/points/21` block energies, in order, are -5274.698414, -5354.270407, -5431.881232, -5439.706245, -5439.919970, -5439.920748, -5439.920748 and -5439.920748. Only blocks 6, 7 and 8 reproduce the table within 1e-4. The other 231 files each contain a single block with the correct header for its variant. NUMERICAL.

## Comparison with the object
All 234 rows are unique and agree with my independent results, including every table value and both flags. The largest difference between the object and my values is 4.995e-7 for parsed energies and 4.995e-7 for polished energies, which is the rounding of the object to six decimals. NUMERICAL.

## Package checks
- `sha256sum -c SHA256SUMS` in the package: exit 0, all 254 listed files OK. The manifest covers every package file except itself (before this panel file was added). PROVED-HERE.
- `timeout 200 sh verify-it-yourself/run_checks.sh`, run on a clean copy to leave the package unchanged: exit 0 after 30 s. The regenerated audit table was byte-identical to the object, the Python cross-check passed, and all negative controls NC1 through NC8 were rejected, including mutated objects and baselines with refreshed checksums. The last output line was `PASS`. NUMERICAL.

## Concerns (none blocking)
- `10-8/points/21` also has a block-1 header with n = 0, m = 0. It is already counted as an energy failure, and the object's note records this header; `10-8/points/12` is the only file whose defect is purely one of format.
- The failure of `10-8/points/21` depends on reading the first block, which is the reading the package declares. A reader taking the last block would reproduce that table value.
- The 10-8 table entry N = 45 is not a hyperlink, but its archived point file exists and reproduces the energy. This does not affect the audit.

verdict: SURVIVES
pass: true
