# Local replay

2026-12-28T00:42:47.543324+00:00 · 29.51 seconds for the geometry check and 3.24 seconds for the solver checks. Both exit codes were zero.

```text
$ sh verify-it-yourself/run_checks.sh
169 squares, 21 independent dominating teams, 3380 external demands met
No teams below seven, 24 sevens, each hits exactly one of five marks
22 teams need at least 171 squares. Exact independent domatic number 21.
PASS
$ python3 -B how-we-built-it/solver_replay.py CADICAL DRAT_TRIM
A SAT 21. Signed and original clauses verified and decoded grid checked.
A UNSAT 22. Supplied and regenerated DRAT proofs verified.
B SAT 21. Signed and original clauses verified and decoded grid checked.
B UNSAT 22. Supplied and regenerated DRAT proofs verified.
PASS
```

The local CaDiCaL binary had SHA-256 239d352754828fc0ecee6272f66d265a920002f620fd36a0f4836cb7dc77e815. The DRAT-trim binary had SHA-256 1b398130bf509820af8ffd6bfdd991eb51df2ecf598fa995a010d67c4b0da295.
