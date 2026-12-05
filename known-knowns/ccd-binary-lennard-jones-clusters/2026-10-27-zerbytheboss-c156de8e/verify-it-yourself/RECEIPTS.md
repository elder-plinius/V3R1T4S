# Verification Receipts

Command: `sh verify-it-yourself/run_checks.sh`

Fetches `table.html`, `all.tar`, `27` live `new` files, `Wenqi_Tao_BLJ.zip`, `Wenqi_Tao_BLJ2.zip`, `Istvan_Kolossvary_new_BLJ_minima.tgz`, and `17` `NEW_BINARY_LJ_MINIMA` files directly from their Cambridge Cluster Database URLs, verifies every archive and per-file SHA-256 against the package-listed hashes in `object/blj_all_666_files_reproduction_audit.csv`, and recomputes all 666 energies and Hessian zero modes from 3D coordinates:

```
VERIFIED: cells=600 point_files_recomputed=666 (all_tar=576 live_new=27 hosted_archives=63) max_header_err=9.14e-08 reproduce_header_within_1e5=666/666 live_links_http200=502/576 (canonical=475 live_new=27 stale_href=4) http404_new_links=70 hosted_beaten_gt_1e4=33 hessian_zero_mode_tol=1e-6 (max_zero_eval=1.69e-14)
PASS
```
