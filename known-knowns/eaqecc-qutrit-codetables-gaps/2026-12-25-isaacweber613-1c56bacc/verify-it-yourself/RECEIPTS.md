# Receipts

- `sh verify-it-yourself/run_checks.sh` exited 0 and ended with `PASS`.
- `verify-it-yourself/hdep.c` was compiled from source by the checker with `gcc` (GCC 13.3.0); the build and helper run both exited 0.
- hdep line: `rank=19 (k=19 n=32) | nodes=43081972 | no dependent set of size <= 9: d >= 10`.
- JSON checks: `hdep_built_from_source=true`, `hdep_exit_code=0`, `rank_checks=true` (G9_rank=19, D9_rank=13, S_rank=26, gram_rank=18, phi_D_rank=26, phi_C_rank=38, c=9, k=15), `duality_checks=true` (G9_herm_orthogonal_D9, D9_is_dual, S_equals_phi_D, phi_C_orthogonal_S, phi_C_is_symplectic_dual), `witness_weight=10`, `witness_in_C=true`, `witness_not_in_hull=true`, `ea_distance_exact_10=true`, `cell_matches=true`.
- Live table page sha256 37bbf731030c113e2e2e75fe7b5ed0b1d11829cfc4a5f1ad948a38b1ac7c936c; cell `[[32,15,9-14;9]]_3`.
