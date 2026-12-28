# How we built it

- `PREREG.md`: the frozen prospective preregistration, copied verbatim (sha256 67ea218acbc25b57da5dba6cee9492d23291f061cc13d885aa1c333cc718b326).
- `src/ka_fast.c`, `src/ka_relax.c`: slab construction (fcc A / CsCl AB stacks) and variable-cell relaxation (OpenMP).
- `src/ka_polish.c`, `src/ka_fire.c`, `src/ka_final_polish.c`: further variable-cell polishing. `ka_fire.c` and `ka_final_polish.c` include `ka_polish.c`; `fd_test.c` and `libka.c` also include it.
- `src/ka_ld_polish.c`: long-double Newton conjugate-gradient polish used for the final witness. Usage: `cc -O2 -o ka_ld_polish src/ka_ld_polish.c -lm && ./ka_ld_polish INPUT OUTPUT [seconds]`.
- `src/ka_calib.c`: early float64 calibration evaluator.
- `src/BLJ_720_p1_prepolish.ascii`: the N = 720 cell before the final long-double polish (header E/N -7.515421002450).

These are contributor sources, not part of the check. The check itself is `verify-it-yourself/run_checks.sh`, which does not depend on them. Build outputs belong outside the package.
