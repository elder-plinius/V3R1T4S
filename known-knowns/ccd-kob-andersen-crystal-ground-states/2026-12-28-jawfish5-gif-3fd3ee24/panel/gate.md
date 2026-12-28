# Honesty gate: ccd-kob-andersen-crystal-ground-states p1

gate_time_utc: 2026-12-28T23:29:11Z

status: CONFIRMED_PARTIAL
confirmed_scope: The periodic cell in object/BLJ_720_p1_record.ascii contains N = 720 atoms (576 A + 144 B) and is a zero-pressure stationary state of the Kob-Andersen potential with Stoddard-Ford smoothing at 2.5 sigma_ab, with full-lattice-sum energy E/N = -7.515428084743 eps_AA per atom, which is 0.013882 eps_AA per atom below the lowest Cambridge Cluster Database value of -7.501546 (BLJ320), constituting partial win p1.

## Gate notes
- Object: object/BLJ_720_p1_record.ascii, sha256 3fd3ee2475a355f43519e75afca5f4f06a77879e75023d3b8cd6098bdfd4e349.
- Panel verdicts: reproduce `pass: true`; novelty `pass: true`; criterion `pass: true`. All three came from fresh isolated subagents, and the three files are distinct.
- The confirmed_scope line above is copied character for character from panel/criterion.md. The witness meets partial win p1 only, not the full solution for N = 60 or N = 320.
- REPRODUCE independently recomputed the energy, forces and stress and found agreement. NOVELTY and REPRODUCE re-fetched the live CCD files (NOVELTY on 2026-12-28 at about 23:09 UTC), which match the stored baselines.
- REPRODUCE and CRITERION measured stationarity independently from residual forces and stress; neither reran a separate variable-cell relaxation. The residuals are far below the required tolerances, so this causes no downgrade.
- Novelty is limited to this finite cell relative to the CCD-hosted record under the same potential. The fcc A and CsCl AB coexistence structure was previously known, and the cell is not a global minimum (panel/novelty.md).
- Other nonblocking notes are recorded in panel/criterion.md.
