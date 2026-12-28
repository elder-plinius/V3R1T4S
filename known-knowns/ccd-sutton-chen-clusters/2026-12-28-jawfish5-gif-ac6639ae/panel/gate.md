# Honesty gate: ccd-sutton-chen-clusters p2

gate_time_utc: 2026-12-28T23:47:35Z

status: CONFIRMED_PARTIAL
confirmed_scope: The audit table object/sc_p2_audit.csv reports the audit and re-polishing of all 234 Cambridge Cluster Database Sutton-Chen point files (12-6, 9-6 and 10-8; N = 3..80) as fetched on 2026-12-28, finding under the true parameters of each variant that exactly two files, 9-6/points/23 and 10-8/points/21, do not reproduce their table energies within 1e-4 when block 1 is read (while 10-8/points/21 does reproduce its value in blocks 6 to 8), that 10-8/points/12 has only a header format defect and reproduces its value, and that no polished block ends more than 1e-3 below its table energy, constituting partial win p2.

## Gate notes
- Object: object/sc_p2_audit.csv, sha256 ac6639ae715043fe89bfcf3e7483a2262fc1553799db93e73ae3c3e8ce53ee85.
- All three fresh skeptics passed: reproduce, as recorded in panel/reproduce.md (pass: true); novelty, as recorded in panel/novelty.md (pass: true); and criterion, as recorded in panel/criterion.md (pass: true).
- The confirmed_scope line above is copied character for character from panel/criterion.md. The audit table meets partial win p2 only; no full solution and no new minimum is confirmed.
- panel/novelty.md carries an editorial erratum correcting which blocks of 10-8/points/21 reproduce its table energy; the verdict is unaffected.
