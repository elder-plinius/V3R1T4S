Actual portable verification and source-only reconstruction output

Completed UTC: 2026-12-01T23:35:15.090212+00:00
One CPU; 512 MiB ceiling; elapsed 33.742 seconds; peak child RSS 89828 KiB. The full portable checker was run from the package folder; the deterministic rebuilder used the pinned source cache. All four reconstructed object hashes matched exactly.

```text
input_hashes {"independent_check.py": "8ee7b74c457f5753aa2a7b15b1257e1ed59c32a67ffec837109050bf8d48ee1e", "object/cases.jsonl": "635518a97a4b4c63166f6c5bc6753beb2ab68bab672a02ba8b60056724169257", "object/cubic-models.json": "5a6f2e440781aede210da8c0f2fd3bc1f84d86c8b06952d21dec00c7264d090b", "object/n10-tree.cnf": "075a7c4615eb4412d64945e2a2f05d7850c75818533a983fde91159ae4d23187", "object/n10-tree.lrat": "6f5c337cbca5ce267297a370b4d52a6149a93d8aa0740cff43a8239b61e405f8", "object/tree.jsonl": "8fd2106c99f5bd69f2f5f165b770127be85058f28586b3623bef40083a8e1d33", "rebuild.py": "f9680f794f6b50f10b1b3ccbd2276f3c4f6420a737fbb64754a8b76be348a7ed", "sources/cub12.g6": "21bab16fbf7db826928315b9ca1d64684c0b1f7014b02fab0c6f2fb2f247104b", "sources/cubic-source-record.json": "af68fa38e67bd68dec472fe33088381adcb67e2bc328d9c8c94b6ab41b96e40e"}
models {"connected": 85, "disconnected": 9, "small_connected": {"4": 1, "6": 2, "8": 5}, "small_labeled": {"4": 1, "6": 70, "8": 19355}, "total": 94}
cases {"counts_by_model": [0, 0, 0, 0, 0, 0, 0, 0, 64, 48, 36, 36, 24, 24, 32, 24, 16, 16, 48, 24, 24, 24, 0, 0, 0, 0, 0, 24, 20, 16, 20, 32, 16, 20, 16, 20, 16, 28, 20, 16, 20, 24, 36, 16, 20, 24, 20, 16, 28, 12, 24, 28, 28, 20, 16, 20, 24, 16, 40, 24, 20, 8, 24, 0, 16, 24, 20, 40, 32, 24, 16, 8, 8, 48, 20, 0, 24, 40, 28, 24, 16, 40, 64, 16, 12, 192, 144, 96, 288, 144, 0, 0, 0, 576], "exhaustive_search_states": 44488, "total": 3172}
tree {"branches": 41266, "candidate_rows": 429800, "cnf_clauses": 44439, "dead_leaves": 24349, "max_depth": 6, "states": 44438}
lrat {"additions": 20090, "antecedents_checked": 64528, "deleted_clauses": 0, "empty_clause": 64529}
elapsed_seconds 24.837231
independent_audit_pass true
PASS

{"cases.jsonl": "635518a97a4b4c63166f6c5bc6753beb2ab68bab672a02ba8b60056724169257", "n10-tree.cnf": "075a7c4615eb4412d64945e2a2f05d7850c75818533a983fde91159ae4d23187", "n10-tree.lrat": "6f5c337cbca5ce267297a370b4d52a6149a93d8aa0740cff43a8239b61e405f8", "tree.jsonl": "8fd2106c99f5bd69f2f5f165b770127be85058f28586b3623bef40083a8e1d33"}

{"files_checked": {"cases.jsonl": "635518a97a4b4c63166f6c5bc6753beb2ab68bab672a02ba8b60056724169257", "n10-tree.cnf": "075a7c4615eb4412d64945e2a2f05d7850c75818533a983fde91159ae4d23187", "n10-tree.lrat": "6f5c337cbca5ce267297a370b4d52a6149a93d8aa0740cff43a8239b61e405f8", "tree.jsonl": "8fd2106c99f5bd69f2f5f165b770127be85058f28586b3623bef40083a8e1d33"}, "portable_check": "PASS", "source_only_rebuild": "BYTE_IDENTICAL"}
```
