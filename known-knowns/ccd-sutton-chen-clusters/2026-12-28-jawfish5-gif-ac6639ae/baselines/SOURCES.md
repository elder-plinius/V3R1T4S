# Sources for the Sutton-Chen p2 audit

The Cambridge Cluster Database Sutton-Chen tables and posted point files were fetched with single plain requests (User-Agent "V3R1T4S-verifier") on 2026-12-28. This package contains only this metadata and the fetch script. The six files listed below are downloaded at verification time into a cache outside the package, and their contents must match these pinned sha256 values.

Base URL: https://www-wales.ch.cam.ac.uk/~wales/CCD/jon/structures/SC/

| file | url | fetched (UTC) | HTTP | Last-Modified | sha256 |
|---|---|---|---|---|---|
| table.12-6.html | https://www-wales.ch.cam.ac.uk/~wales/CCD/jon/structures/SC/12-6/table.12-6.html | 2026-12-28T23:15:03Z | 200 | Thu, 25 Jul 2024 14:44:45 GMT | d30f405535fc02a94df4817b57b34566172f9f13746dd07ee19f690d8a1b225f |
| 12-6/points/all.tar | https://www-wales.ch.cam.ac.uk/~wales/CCD/jon/structures/SC/12-6/points/all.tar | 2026-12-28T23:15:04Z | 200 | Thu, 25 Jul 2024 14:44:44 GMT | c04ef5ed5a4e942c583a62f5b2d7feea063b437cd76d41249a7dabf50bee5630 |
| table.9-6.html | https://www-wales.ch.cam.ac.uk/~wales/CCD/jon/structures/SC/9-6/table.9-6.html | 2026-12-28T23:15:05Z | 200 | Thu, 25 Jul 2024 14:44:40 GMT | 4c528a7d92090ff0b192c73110c062aae1661e837389076218dc93b0f185c138 |
| 9-6/points/all.tar | https://www-wales.ch.cam.ac.uk/~wales/CCD/jon/structures/SC/9-6/points/all.tar | 2026-12-28T23:15:06Z | 200 | Thu, 25 Jul 2024 14:44:39 GMT | dbf789d3ec82e7359de24b45f3588f961679507e2cbba21a85b096e118bd95d3 |
| table.10-8.html | https://www-wales.ch.cam.ac.uk/~wales/CCD/jon/structures/SC/10-8/table.10-8.html | 2026-12-28T23:15:08Z | 200 | Thu, 25 Jul 2024 14:44:43 GMT | d85a6071b0d9751d003544de25fb9e249d192d8df86ad1f444759db2bde8c952 |
| 10-8/points/all.tar | https://www-wales.ch.cam.ac.uk/~wales/CCD/jon/structures/SC/10-8/points/all.tar | 2026-12-28T23:15:09Z | 200 | Thu, 25 Jul 2024 14:44:41 GMT | 4f9ebbaab0deb87cb4a867209af3768c2459cba45cc649582a814bfeeb781f0c |

Each archive holds `points/3` .. `points/80` (78 files). The same six files had been fetched earlier on 2026-12-28 for the search run; the re-fetch above is byte-identical to those copies (same sha256).

To fetch and check (one plain request per missing file; stop without retrying on HTTP errors, blocked requests, challenge pages or hash mismatches):
```sh
sh baselines/fetch_baselines.sh
```

The cache directory is `${V3R_CACHE:-$HOME/.cache/v3r1t4s-sc-p2}`. It holds the six original downloads and, under `data/`, the three table pages and the extracted files `data/points/<variant>/<N>`. Cached files are verified again on every run. If a cached file differs, the script fails; remove that cache or choose another directory outside the package to start over. If CCD blocks a request or returns a challenge page, the script records this in `blocked.txt` in the cache and makes no further requests for missing files. A human must check the source before clearing that state.

Credit: Jonathan P. K. Doye and David J. Wales, New J. Chem. 22, 733 (1998), arXiv:cond-mat/9711038; hosted by the Cambridge Cluster Database (David J. Wales).

Audit summary: 2 failing files plus 1 format defect. Of the 234 posted files, reading block 1 of each file under the true parameters of its variant, exactly 2 fail to reproduce their table energy within 1e-4: `9-6/points/23` (which is the 10-8 N = 23 file) and `10-8/points/21` (block 1 of an 8-frame trajectory; blocks 6 to 8 do reproduce its table energy). `10-8/points/12` has a format defect (its block-1 header reads n = 0, m = 0) and a second block with slightly different coordinates, but both blocks reproduce its table energy. No polished block ends more than 1e-3 below its table energy. NUMERICAL.
