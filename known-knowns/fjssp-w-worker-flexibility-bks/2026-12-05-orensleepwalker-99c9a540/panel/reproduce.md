# Reproduce verdict

context: fresh Claude Code subagent started by the run's lead agent with only this brief; read only claim/ (checker written before opening claim/provenance/) and public raw.githubusercontent.com pages named in claim/references/benchmark-commit.txt. Workspace notes auto-inserted into context were ignored.

## Method
1. Read claim/REPRODUCE.md, CLAIM.md, criterion.txt and the references (not provenance/).
2. Wrote my own standard-library checker (work-reproduce/chk.py) from the REPRODUCE.md definition, run with python3 -I, PYTHONDONTWRITEBYTECODE=1.
3. Ran it on all 32 rows; ran it twice (outputs identical, diff empty).
4. Downloaded all 32 instance files from the pinned-commit URL, compared bytes (cmp) and sha256 with references/instances.sha256 and with references/instances/; also fetched pinned data.csv and live main best_known.csv and compared with the claim's copies.
5. Compared the CLAIM.md table (every column except engine) with my numbers; then, only afterwards, opened provenance/rows.csv and compared makespan, UB, PR868 value, and object sha256.
6. Built corrupted copies in memory (work folder only) and confirmed rejection.

## Definition implemented (quoted from claim/REPRODUCE.md)
"every operation exactly once; (machine, worker) allowed for that operation and the duration equal to that pair's; starts >= 0; within a job, operation i starts at or after operation i-1 ends; no two operations overlap on a machine, nor on a worker (half-open intervals); makespan = latest end."
Instance format: "one stream of whitespace-separated integers. First: number of jobs, machines, workers (if three header numbers do not consume the file exactly, a fourth header number is present)..." (my parser tries 3 then 4 header ints and requires exact consumption of the file). Row passes if "valid, makespan <= round(UB) - 1, and strictly below the PR #868 value". Row-to-file mapping: row_to_file.json checked so that the file name is a data.csv `source`, lower-cased equals the table row name, and object/<file>.json exists. Schedule rows are required to be 6 plain integers; "instance" field must equal the file name.

## Results (my checker output, verbatim)
```
32 32 32
chambersbarnes10   UB=  893 PR=  855 mk=854 [] map=True sha=True PASS
chambersbarnes12   UB=  859 PR=  853 mk=837 [] map=True sha=True PASS
chambersbarnes13   UB=  890 PR=  864 mk=845 [] map=True sha=True PASS
chambersbarnes5    UB=  805 PR=  789 mk=783 [] map=True sha=True PASS
chambersbarnes8    UB=  896 PR=  875 mk=871 [] map=True sha=True PASS
chambersbarnes9    UB=  892 PR=  860 mk=851 [] map=True sha=True PASS
fattahi19          UB= 1024 PR=  994 mk=985 [] map=True sha=True PASS
hurinkedata10      UB=  741 PR=  738 mk=736 [] map=True sha=True PASS
hurinkedata12      UB=  855 PR=  851 mk=828 [] map=True sha=True PASS
hurinkedata25      UB=  850 PR=  819 mk=816 [] map=True sha=True PASS
hurinkedata26      UB=  942 PR=  937 mk=887 [] map=True sha=True PASS
hurinkedata57      UB=  924 PR=  916 mk=913 [] map=True sha=True PASS
hurinkrdata2       UB=  651 PR=  640 mk=638 [] map=True sha=True PASS
hurinkrdata23      UB=  709 PR=  706 mk=704 [] map=True sha=True PASS
hurinkrdata49      UB= 4857 PR= 4840 mk=4793 [] map=True sha=True PASS
hurinkrdata51      UB= 5426 PR= 5408 mk=5393 [] map=True sha=True PASS
hurinkrdata53      UB= 5581 PR= 5410 mk=5387 [] map=True sha=True PASS
hurinkrdata62      UB=  710 PR=  704 mk=703 [] map=True sha=True PASS
hurinkrdata66      UB=  712 PR=  701 mk=694 [] map=True sha=True PASS
hurinkrdata8       UB=  444 PR=  438 mk=434 [] map=True sha=True PASS
hurinksdata24      UB= 1031 PR= 1000 mk=988 [] map=True sha=True PASS
hurinksdata25      UB=  869 PR=  861 mk=860 [] map=True sha=True PASS
hurinksdata27      UB=  924 PR=  904 mk=903 [] map=True sha=True PASS
hurinksdata28      UB=  909 PR=  908 mk=906 [] map=True sha=True PASS
hurinksdata57      UB= 1033 PR= 1000 mk=995 [] map=True sha=True PASS
hurinksdata59      UB=  976 PR=  954 mk=945 [] map=True sha=True PASS
hurinkvdata4       UB=  549 PR=  546 mk=543 [] map=True sha=True PASS
hurinkvdata50      UB= 5612 PR= 5608 mk=5601 [] map=True sha=True PASS
hurinkvdata51      UB= 5474 PR= 5406 mk=5311 [] map=True sha=True PASS
hurinkvdata6       UB=  458 PR=  456 mk=450 [] map=True sha=True PASS
hurinkvdata7       UB=  486 PR=  480 mk=478 [] map=True sha=True PASS
hurinkvdata8       UB=  439 PR=  437 mk=434 [] map=True sha=True PASS
pass 32 / 32
```

Other checks:
- Served files at pinned commit eb1d283...: 32 downloaded, all byte-identical to claim/references/instances/*; sha256 list identical to claim/references/instances.sha256 ("served sha match").
- Pinned data.csv byte-identical to claim/references/data.csv. Live main best_known.csv byte-identical to claim/references/best_known.csv (re-fetched now; "live table identical").
- UB values carry float noise (e.g. 50.99999..) but none is near a .5 boundary, so rounding is unambiguous.
- CLAIM.md table: 32 rows, UB, PR868, makespan, both savings columns: 0 mismatches against my numbers (engine column not checkable by me).
- provenance/rows.csv (read after my checker): table_ub, pr868_value, makespan and object_sha256 match for 32/32 rows; 0 mismatches.
- Determinism: two full runs produced identical output.

## Negative tests (corrupted in-memory copies; unmodified control accepted)
```
wrong duration ChambersBarnes10 -> REJECTED ['duration mismatch 0,5']
deleted op ChambersBarnes10 -> REJECTED ['missing 0,7']
worker overlap ChambersBarnes10 -> REJECTED ['machine 8 overlap', 'worker 16 overlap']
broken job order ChambersBarnes10 -> REJECTED ['job order 0,1']
wrong duration Hurinkvdata51 -> REJECTED ['duration mismatch 1,0']
deleted op Hurinkvdata51 -> REJECTED ['missing 1,2']
worker overlap Hurinkvdata51 -> REJECTED ['job order 9,1', 'machine 2 overlap']
broken job order Hurinkvdata51 -> REJECTED ['job order 0,1', 'machine 4 overlap']
wrong duration Fattahi19 -> REJECTED ['duration mismatch 1,1']
deleted op Fattahi19 -> REJECTED ['missing 1,3']
worker overlap Fattahi19 -> REJECTED ['job order 6,1', 'machine 3 overlap']
broken job order Fattahi19 -> REJECTED ['job order 0,1', 'machine 2 overlap']
machine overlap Hurinkedata12 -> REJECTED ['machine 2 overlap', 'worker 6 overlap']
control Hurinkedata12 -> ACCEPTED mk=828 []
```

## Mismatches
None found. Limitations: I did not verify the PR #868 values against the PR itself (the claim only uses them as a baseline taken from references/pr868_INDEX_rows.csv), nor the engine column; the pure worker-only overlap was exercised together with a machine overlap (worker overlap was flagged separately in the ChambersBarnes10 and Hurinkedata12 cases).

32 of 32 rows pass.

pass: true
