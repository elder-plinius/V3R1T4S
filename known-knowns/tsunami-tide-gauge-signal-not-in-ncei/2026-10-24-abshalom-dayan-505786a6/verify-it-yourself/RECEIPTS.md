# Receipts

Run on the author's machine (macOS, Python 3.14.7), 2026-12-27T17:37:40Z, from this folder:

    $ sh verify-it-yourself/run_checks.sh
    {"v4": {"S": 35, "USABLE": 221, "frac": 0.1584, "wilson": [0.116, 0.212], "over264": 0.1326, "upper264": 0.2992, "listed_signal": 33, "listed_usable": 108, "unlisted_signal": 2, "fake_signal": 23, "fake_usable": 437, "fake_rate": 0.0526, "fake_worst_case": 0.0872}, "v5_sensitivity": {"S": 26, "USABLE": 188, "frac": 0.1383, "wilson": [0.096, 0.195], "over264": 0.0985, "upper264": 0.3864, "listed_signal": 24, "listed_usable": 86, "unlisted_signal": 2, "fake_signal": 11, "fake_usable": 407, "fake_rate": 0.027, "fake_worst_case": 0.0545}}
    note: NCEI pages not given: LISTED not re-derived (RUN_IT_YOURSELF.md says how)
    PASS

Exit status 0, wall time under a second. "v4" is the headline map (object/map.csv); "v5_sensitivity" is the post-hoc
PREREG.v5 map (sensitivity-v5/map.csv).

With the two NCEI events pages fetched on 2026-11-07 (kept outside this package, in the folder PAGES), the same day:

    $ sh verify-it-yourself/run_checks.sh PAGES
    {"v4": {"S": 35, "USABLE": 221, "frac": 0.1584, "wilson": [0.116, 0.212], "over264": 0.1326, "upper264": 0.2992, "listed_signal": 33, "listed_usable": 108, "unlisted_signal": 2, "fake_signal": 23, "fake_usable": 437, "fake_rate": 0.0526, "fake_worst_case": 0.0872}, "v5_sensitivity": {"S": 26, "USABLE": 188, "frac": 0.1383, "wilson": [0.096, 0.195], "over264": 0.0985, "upper264": 0.3864, "listed_signal": 24, "listed_usable": 86, "unlisted_signal": 2, "fake_signal": 11, "fake_usable": 407, "fake_rate": 0.027, "fake_worst_case": 0.0545}}
    note: NCEI pages: 231 events, sha256 equal to the 2026-11-07 pages
    PASS

Exit status 0. On the same pages how-we-built-it/code/relist_ncei.py prints how-we-built-it/ncei_2026-11-07/relist.txt
byte for byte.

Negative check: with one digit of object/land_listed.txt changed (the middle digit of the first file of object/ in
sorted order), the first command prints:

    {"v4": {"S": 35, "USABLE": 221, "frac": 0.1584, "wilson": [0.116, 0.212], "over264": 0.1326, "upper264": 0.2992, "listed_signal": 33, "listed_usable": 108, "unlisted_signal": 2, "fake_signal": 23, "fake_usable": 437, "fake_rate": 0.0526, "fake_worst_case": 0.0872}, "v5_sensitivity": {"S": 26, "USABLE": 188, "frac": 0.1383, "wilson": [0.096, 0.195], "over264": 0.0985, "upper264": 0.3864, "listed_signal": 24, "listed_usable": 86, "unlisted_signal": 2, "fake_signal": 11, "fake_usable": 407, "fake_rate": 0.027, "fake_worst_case": 0.0545}}
    note: NCEI pages not given: LISTED not re-derived (RUN_IT_YOURSELF.md says how)
    mismatch: sha256 mismatch: object/land_listed.txt
    FAIL

Exit status 1.
