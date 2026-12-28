# Verification receipts

Audit summary: 2 failing files plus 1 format defect. Of the 234 posted files, reading block 1 of each file under the true parameters of its variant, exactly 2 fail to reproduce their table energy within 1e-4: `9-6/points/23` (which is the 10-8 N = 23 file) and `10-8/points/21` (block 1 of an 8-frame trajectory; blocks 6 to 8 do reproduce its table energy). `10-8/points/12` has a format defect (its block-1 header reads n = 0, m = 0) and a second block with slightly different coordinates, but both blocks reproduce its table energy. No polished block ends more than 1e-3 below its table energy. NUMERICAL.

The verifier reports polished drops relative to the table energy: its `drop_gt_1e-3` flag is set only when a polished block ends more than 1e-3 below that file's table energy.

Actual run from a clean copy of the package folder after adding the honesty gate, with a single-threaded numerical checker and the previously downloaded external cache:

```sh
timeout -k 5 300 sh verify-it-yourself/run_checks.sh
```

- Started: 2026-12-28 16:48:29 MST (2026-12-28T23:48:29Z)
- Finished: 2026-12-28 16:48:59 MST (2026-12-28T23:48:59Z)
- Wall time: 30.74 seconds
- Exit code: 0

All checks and negative controls reused the six previously downloaded files in the external cache, verified against their pinned hashes. The `cache/` paths in the negative-control output refer to temporary copies of the cached baseline data; the external cache itself was not mutated.

This receipt was saved after the run, and SHA256SUMS was then regenerated to cover it. The run itself used the same checklist file names, with this receipt file already present.

## Actual output

```text
== 1. Integrity: SHA256SUMS and pinned object, preregistration, baselines and checkers
sha256sum -c SHA256SUMS: all 22 listed files OK
object/sc_p2_audit.csv sha256 ac6639ae715043fe89bfcf3e7483a2262fc1553799db93e73ae3c3e8ce53ee85 (matches pinned)
how-we-built-it/PREREG.md sha256 6e80bce561ca263d7bed5143978f67d8ff2bbe856e7b216db9a2668abf319854 (matches pinned)
verify-it-yourself/sc_p2_verify.c sha256 952a47e2be54c271227d0fe483b32ace9cff93e70a1c00c217605b934f0b7c01 (matches pinned)
verify-it-yourself/crosscheck_py.py sha256 c719964cfb8a1f04e83175b298d0efa2bc0e74a5d5cb2b32696159272b80bbdc (matches pinned)
SHA256SUMS lists every package file exactly once
== Baseline data: external cache, downloaded from CCD if absent
cached table.12-6.html
  table.12-6.html sha256 d30f405535fc02a94df4817b57b34566172f9f13746dd07ee19f690d8a1b225f (matches pinned)
cached all_12-6.tar
  all_12-6.tar sha256 c04ef5ed5a4e942c583a62f5b2d7feea063b437cd76d41249a7dabf50bee5630 (matches pinned)
cached table.9-6.html
  table.9-6.html sha256 4c528a7d92090ff0b192c73110c062aae1661e837389076218dc93b0f185c138 (matches pinned)
cached all_9-6.tar
  all_9-6.tar sha256 dbf789d3ec82e7359de24b45f3588f961679507e2cbba21a85b096e118bd95d3 (matches pinned)
cached table.10-8.html
  table.10-8.html sha256 d85a6071b0d9751d003544de25fb9e249d192d8df86ad1f444759db2bde8c952 (matches pinned)
cached all_10-8.tar
  all_10-8.tar sha256 4f9ebbaab0deb87cb4a867209af3768c2459cba45cc649582a814bfeeb781f0c (matches pinned)
baseline preparation: 0 downloaded, 6 reused from cache; 234 point files ready
timing: fetch and verify 0.00 seconds; extract and verify 0.01 seconds
FETCH CHECK: OK
baseline data: 6 downloaded CCD files, 234 posted point files and 3 tables match pinned sha256 befda073463ab72a4de06631b9137e6c1b8f7443fe4acda4c9fe5553821c31d4
== 2. Regenerate the audit table from the cached baselines with the C verifier and compare byte for byte
compiled verify-it-yourself/sc_p2_verify.c with gcc
calibration (true Doye-Wales 1998 parameters; >= 10 posted files per variant within 1e-4):
  12-6 (n=12 m=6 c=144.41): 10/10 within 1e-4, max |E - table| = 3.70e-05
  9-6 (n=9 m=6 c=39.432): 10/10 within 1e-4, max |E - table| = 4.48e-05
  10-8 (n=10 m=8 c=34.408): 10/10 within 1e-4, max |E - table| = 4.41e-05
calibration OK
rows: 234; not reproduced within 1e-4 (block 1, true parameters): 2; polished drop > 1e-3: 0
byte-for-byte comparison of regenerated table with object/sc_p2_audit.csv: identical
  ok: regenerated audit table equals object/sc_p2_audit.csv byte for byte
  ok: 234 point files audited (3 variants x N = 3..80)
  ok: 9-6/points/23: single block with a 10-8 header (c=34.408 n=10 m=8)
  ok: 9-6/points/23 is byte-identical to 10-8/points/23
  ok: 9-6/points/23: block 1 under true 9-6 parameters is NOT reproduced within 1e-4
  ok: 9-6/points/23: block 1 under 10-8 parameters reproduces the 10-8 N=23 table value
  ok: 9-6/points/23: polish under 9-6 reaches the table value (no drop > 1e-3)
  ok: 10-8/points/12: 26 lines = 2 blocks; block 1 header n=0 m=0
  ok: 10-8/points/12: block 1 and best block both reproduce the table under true 10-8 parameters
  ok: 10-8/points/21: 176 lines = 8 blocks; block 1 header n=0 m=0
  ok: 10-8/points/21: block 1 is NOT reproduced within 1e-4
  ok: 10-8/points/21: a later block (6..8) reproduces the table
  ok: 10-8/points/21: block 1 polish reaches the table value (no drop > 1e-3)
  ok: exactly 2 files fail reproduction (9-6 N=23, 10-8 N=21) and none drops by > 1e-3
  ok: the other 231 files are single-block with their own variant's header
VERIFY: OK
== 3. Independent pure-stdlib Python cross-check of block-1 energies and flags
PY: 234 rows; max |Python block-1 energy - parsed_E| = 4.99e-07 (tolerance 1e-6)
PY: rows with reproduced_1e-4 = no: 9-6/23, 10-8/21
PY: rows with drop_gt_1e-3 = yes: none
PY: OK
== 4. Negative controls (each must be REJECTED)
Positive control: unmodified copy passes the inner content-only check
  NC1 copy: changed object/sc_p2_audit.csv; SHA256SUMS refreshed and all checksums OK
NC1 (9-6 N=23 row flipped to reproduced): REJECTED despite refreshed SHA256SUMS; inner run ended FAIL (as required)
  NC2 copy: changed cache/data/points/12-6/40; SHA256SUMS refreshed and all checksums OK
NC2 (12-6/points/40, first atom x moved by 1e-3): REJECTED despite refreshed SHA256SUMS; inner run ended FAIL (as required)
    9-6 (n=9 m=6 c=39): 0/10 within 1e-4, max |E - table| = 4.18e+01
NC3 (wrong c=39.0 for variant 9-6): calibration FAILED, REJECTED (as required)
    10-8 (n=10 m=8 c=34.408): 7/10 within 1e-4, max |E - table| = 1.41e-04
NC3 (wrong c=34.408001 for variant 10-8): calibration FAILED, REJECTED (as required)
    12-6 (n=12 m=6 c=39.432): 0/10 within 1e-4, max |E - table| = 9.57e+03
NC3 (wrong c=39.432 for variant 12-6): calibration FAILED, REJECTED (as required)
  NC4 copy: changed object/sc_p2_audit.csv; SHA256SUMS refreshed and all checksums OK
NC4 (10-8 N=21 row flipped to reproduced): REJECTED despite refreshed SHA256SUMS; inner run ended FAIL (as required)
  NC5 copy: changed cache/data/table.9-6.html; SHA256SUMS refreshed and all checksums OK
NC5 (9-6 table energy for N=50 increased by 1): REJECTED despite refreshed SHA256SUMS; inner run ended FAIL (as required)
  NC6a copy: changed verify-it-yourself/sc_p2_verify.c; SHA256SUMS refreshed and all checksums OK
NC6a (C verifier source changed): REJECTED despite refreshed SHA256SUMS; inner run ended FAIL (as required)
  NC6b copy: changed verify-it-yourself/crosscheck_py.py; SHA256SUMS refreshed and all checksums OK
NC6b (Python checker source changed): REJECTED despite refreshed SHA256SUMS; inner run ended FAIL (as required)
  NC7 copy: changed object/sc_p2_audit.csv; SHA256SUMS refreshed and all checksums OK
NC7 (10-8 N=12 format-defect note removed): REJECTED despite refreshed SHA256SUMS; inner run ended FAIL (as required)
  NC8 copy: changed object/sc_p2_audit.csv; SHA256SUMS refreshed and all checksums OK
NC8 (object with an appended NUL byte): REJECTED despite refreshed SHA256SUMS; inner run ended FAIL (as required)
  NC9 copy: changed cache/all_12-6.tar; SHA256SUMS refreshed and all checksums OK
NC9 (downloaded 12-6 archive changed): REJECTED despite refreshed SHA256SUMS; inner run ended FAIL (as required)
== 5. Result
PASS
```
