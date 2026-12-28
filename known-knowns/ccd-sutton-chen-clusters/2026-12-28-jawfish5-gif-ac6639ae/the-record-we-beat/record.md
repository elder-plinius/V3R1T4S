# The record audited

This is an audit (data-integrity) partial win, not a record improvement. The "record" is the set of posted Cambridge Cluster Database Sutton-Chen point files and their table energies.

status_source: https://www-wales.ch.cam.ac.uk/~wales/CCD/jon/structures/SC.html

Tables and archives re-fetched with single plain requests (User-Agent "V3R1T4S-verifier"):

| url | fetched (UTC) | HTTP | sha256 |
|---|---|---|---|
| https://www-wales.ch.cam.ac.uk/~wales/CCD/jon/structures/SC/12-6/table.12-6.html | 2026-12-28T23:15:03Z | 200 | d30f405535fc02a94df4817b57b34566172f9f13746dd07ee19f690d8a1b225f |
| https://www-wales.ch.cam.ac.uk/~wales/CCD/jon/structures/SC/12-6/points/all.tar | 2026-12-28T23:15:04Z | 200 | c04ef5ed5a4e942c583a62f5b2d7feea063b437cd76d41249a7dabf50bee5630 |
| https://www-wales.ch.cam.ac.uk/~wales/CCD/jon/structures/SC/9-6/table.9-6.html | 2026-12-28T23:15:05Z | 200 | 4c528a7d92090ff0b192c73110c062aae1661e837389076218dc93b0f185c138 |
| https://www-wales.ch.cam.ac.uk/~wales/CCD/jon/structures/SC/9-6/points/all.tar | 2026-12-28T23:15:06Z | 200 | dbf789d3ec82e7359de24b45f3588f961679507e2cbba21a85b096e118bd95d3 |
| https://www-wales.ch.cam.ac.uk/~wales/CCD/jon/structures/SC/10-8/table.10-8.html | 2026-12-28T23:15:08Z | 200 | d85a6071b0d9751d003544de25fb9e249d192d8df86ad1f444759db2bde8c952 |
| https://www-wales.ch.cam.ac.uk/~wales/CCD/jon/structures/SC/10-8/points/all.tar | 2026-12-28T23:15:09Z | 200 | 4f9ebbaab0deb87cb4a867209af3768c2459cba45cc649582a814bfeeb781f0c |

Each table lists 78 rows, N = 3..80. The 10-8 table row for N = 45 is not linked to its point file, but `points/45` is present in the 10-8 archive and reproduces the table value.

Partial win p2 (target text): "Audit: re-polish all 3 x 78 posted point files and report any whose posted energy is not reproduced within 1e-4 or whose polished energy drops by > 1e-3."

Extracted cells for the files discussed (table energy):
- 9-6 N = 23: -5191.4317
- 10-8 N = 12: -3005.9274
- 10-8 N = 21: -5439.9207
- 10-8 N = 23 (for comparison): -5990.7388

Audit result in `object/sc_p2_audit.csv` (sha256 ac6639ae715043fe89bfcf3e7483a2262fc1553799db93e73ae3c3e8ce53ee85): reading block 1 of each file with the true variant parameters, 9-6 N = 23 and 10-8 N = 21 are not reproduced within 1e-4; no file's polished energy, from any block, is more than 1e-3 below its table value (polished drops are measured against the table energy).

Audit summary: 2 failing files plus 1 format defect. Of the 234 posted files, reading block 1 of each file under the true parameters of its variant, exactly 2 fail to reproduce their table energy within 1e-4: `9-6/points/23` (which is the 10-8 N = 23 file) and `10-8/points/21` (block 1 of an 8-frame trajectory; blocks 6 to 8 do reproduce its table energy). `10-8/points/12` has a format defect (its block-1 header reads n = 0, m = 0) and a second block with slightly different coordinates, but both blocks reproduce its table energy. No polished block ends more than 1e-3 below its table energy. NUMERICAL.
