role: criterion
context: fresh skeptic subagent with no access to the authors' working notes
date: 2026-12-28

## Verdict

The corrected package meets partial win p2 and the previously requested packaging changes. The audit is one deterministic report over all posted files. This is not a full win or p1, and no new minimum is claimed.

## Exact criterion

From bank/targets.json and known-unknowns/packings-physics/ccd-sutton-chen-clusters.md, p2:

> Audit: re-polish all 3 x 78 posted point files and report any whose posted energy is not reproduced within 1e-4 or whose polished energy drops by > 1e-3.

## Third-party data and downloads

baselines/ now contains only SOURCES.md and fetch_baselines.sh. The package has 22 files, all text, with no hidden files, symbolic links, bytecode or binaries. None of the package files contains a whole downloaded point file or any of the high-precision coordinate values from the downloaded point files. The package directory is untracked in git and has no commit history, so the removed copies are not in the local commit history. PROVED-HERE.

The fetch script stores the six CCD files in V3R_CACHE, defaulting to ~/.cache/v3r1t4s-sc-p2, and refuses a cache inside the package. It makes one plain request per missing file with a V3R1T4S User-Agent, does not retry, and stops on HTTP 401, 403, 429, 503 or a challenge page. Downloaded and cached files are checked against pinned SHA-256 values. All checks and negative controls reuse the same downloads.

## Clean-copy run

I copied the package to a new directory under /tmp and ran `timeout -k 5 300 sh verify-it-yourself/run_checks.sh` with a new, empty external cache. The numerical checker is set to one thread. The run lasted from 2026-12-28T23:43:33Z to 2026-12-28T23:44:12Z (4:43 PM to 4:44 PM MT) and exited with 0. Selected output:

```text
sha256sum -c SHA256SUMS: all 21 listed files OK
SHA256SUMS lists every package file exactly once
baseline preparation: 6 downloaded, 0 reused from cache; 234 point files ready
rows: 234; not reproduced within 1e-4 (block 1, true parameters): 2; polished drop > 1e-3: 0
byte-for-byte comparison of regenerated table with object/sc_p2_audit.csv: identical
PY: OK
PASS
```

All six requests returned HTTP 200, and every downloaded hash matched its pinned value and the hashes recorded in baselines/SOURCES.md and the-record-we-beat/record.md. All negative controls NC1 through NC9 were rejected, including mutated objects after SHA256SUMS was refreshed. The package copy was unchanged after the run. The saved verify-it-yourself/RECEIPTS.md matches this output apart from timestamps and timing. NUMERICAL.

Two additional tests failed as required: setting the cache inside the package was refused, and changing one cached downloaded table caused the full run_checks.sh to end with FAIL without downloading again. An offline fetch from the valid cache reused all six files.

## Independent numerical check

NUMERICAL. Using a separate Python script, I read all 234 point files directly from the downloaded archives and parsed all 234 table entries. The object has 234 unique rows covering 12-6, 9-6 and 10-8, N = 3..80. All table values agree. I evaluated all 242 blocks with the true parameters of each variant: c = 144.41 for 12-6, 39.432 for 9-6 and 34.408 for 10-8. My block-1 energies differ from parsed_E by at most 5.00e-7, which is the CSV's six-decimal rounding, and every reproduction flag agrees.

- 9-6/points/23: table -5191.4317; computed -5186.939496, difference +4.492204. The file is byte-identical to 10-8/points/23, and under 10-8 parameters it gives -5990.738819, matching the 10-8 N = 23 table value -5990.7388.
- 10-8/points/21: table -5439.9207; eight blocks. Block 1 gives -5274.698414. Blocks 1 to 5 do not reproduce the table; block 5 differs by +0.000730. Blocks 6, 7 and 8 each give -5439.920748 and do reproduce it.
- 10-8/points/12: table -3005.9274; two blocks, both giving -3005.927418. The first header has n = 0, m = 0. The coordinates of the two blocks differ by at most 4.16e-11, so they are not an exact duplicate.

I read verify-it-yourself/sc_p2_verify.c and confirmed that it polishes every block with analytic-gradient L-BFGS and flags a drop when the lowest polished energy of any block is more than 1e-3 below the table energy. No recorded polished energy is more than 1e-3 below its table value; the largest decrease below a table value is 4.9e-5.

The CCD pages describe a point file as a parameter line followed by the coordinates of one structure, so reading block 1 is reasonable. If any block could count, only 9-6/points/23 would fail reproduction; the scope below therefore retains the block-1 qualifier. Relative to the starting energy of block 1, polishing lowers the energy of 9-6/points/23 by 4.492160 and that of 10-8/points/21 by 165.222334, reaching their table values. Both files are already reported.

## One object and preregistration

object/ contains only object/sc_p2_audit.csv, with SHA-256 ac6639ae715043fe89bfcf3e7483a2262fc1553799db93e73ae3c3e8ce53ee85. INDEX.csv has one data row for this file, and the submission id ends in the first eight hex digits of that hash. p2 itself defines one audit over all 3 x 78 files, so the single audit table is the appropriate object.

how-we-built-it/PREREG.md is unchanged, with SHA-256 6e80bce561ca263d7bed5143978f67d8ff2bbe856e7b216db9a2668abf319854. Its section 3 plans verification of energy reproduction and re-polishing of all 3 x 78 = 234 files. I checked only hashes and file timestamps against the original run folder identified by the path in PREREG.md: the original is identical and was written at 2026-12-28T23:01:51Z, before the first calibration output at 2026-12-28T23:02:06Z.

how-we-built-it/RETROSPECTIVE.md, timestamped 2026-12-28T23:39:53Z, is clearly marked as written after the results. It discloses that PREREG.md was mainly for the minimum search and also planned the 234-file audit, and that the p2 reading rules, including the block-1 reading, were set after the first audit. The earlier paragraph describes these missing p2 details as including the polished-drop threshold. The note quotes p2 verbatim and declares that no null test is needed for this deterministic audit. The numerical thresholds were already fixed by the published target. This disclosure is sufficient.

## Documentation

README.md is numerically accurate. It no longer uses "duplicated block" wording and describes the two blocks of 10-8/points/12 as having slightly different coordinates. It, INDEX.csv, RUN_IT_YOURSELF.md and the other current descriptions state that polished drops are measured against the table energy. The claims disclaim a full win or a new minimum and credit Doye and Wales and the Cambridge Cluster Database. The instruction files and receipts now describe the download procedure.

## Remaining steps before submission

- README.md still has pre-panel text at the status line near the top, in the proposed scope under "## What", and under "## Not claimed". The status line inaccurately says that none of the three skeptics has run, although reproduce and novelty have. After the honesty gate, quote the confirmed scope verbatim under "## What" and remove all of this pending text from README.md. The previous review also deferred this step until after the gate.
- Regenerate SHA256SUMS after writing the gate and finalizing README.md, then rerun kit/check_run.py --package and the package checks. Before this report was written, a static run of the package checker reported only two failures: the previous criterion file did not pass, and panel/gate.md was missing.

## Minor notes, not blocking

- The header comment at verify-it-yourself/sc_p2_verify.c line 3 still refers to "the hosted baselines in baselines/", and crosscheck_py.py defaults to a directory named baselines when no directory argument is given. The main checker passes the external cache explicitly and runs correctly.
- panel/reproduce.md and panel/novelty.md are records of the earlier version and refer to CCD copies then stored in baselines/. Their numerical conclusions agree with the current object. One detail in panel/novelty.md is incorrect: it says blocks 5 through 8 of 10-8/points/21 are within 1e-4 of the table value. Block 5 differs by +0.000730; only blocks 6 through 8 are within 1e-4. The submitted audit table states this correctly.
- Not every substantive sentence carries one of the evidence labels requested by kit/RULES.md rule 1; the main findings are labelled.

confirmed_scope: The audit table object/sc_p2_audit.csv reports the audit and re-polishing of all 234 Cambridge Cluster Database Sutton-Chen point files (12-6, 9-6 and 10-8; N = 3..80) as fetched on 2026-12-28, finding under the true parameters of each variant that exactly two files, 9-6/points/23 and 10-8/points/21, do not reproduce their table energies within 1e-4 when block 1 is read (while 10-8/points/21 does reproduce its value in blocks 6 to 8), that 10-8/points/12 has only a header format defect and reproduces its value, and that no polished block ends more than 1e-3 below its table energy, constituting partial win p2.

pass: true
