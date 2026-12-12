# Provenance of published/

Source repository: https://github.com/alexanderskulikov/circuit_improvement (circuits/ folder), commit 451e420f3985403d6d0a520f42f4d12cedbf1495 (HEAD on 2026-03-31; no later commit existed when the author cloned it on 2026-12-02).
Each file below was fetched again from the pinned raw URL (plain GET, one request per file) at 2026-12-02T20:35:49Z and its sha256 compared with the local copy.

| file | upstream URL (pinned commit) | HTTP | upstream sha256 | local sha256 equal |
|---|---|---|---|---|
| maj13_size46.ckt | https://raw.githubusercontent.com/alexanderskulikov/circuit_improvement/451e420f3985403d6d0a520f42f4d12cedbf1495/circuits/maj/maj13_size46.ckt | 200 | b9e407dab52bcdcc84ea3caf7de0412565549e4e29d992d27a30239d3e99b585 | yes |
| maj15_size48.ckt | https://raw.githubusercontent.com/alexanderskulikov/circuit_improvement/451e420f3985403d6d0a520f42f4d12cedbf1495/circuits/maj/maj15_size48.ckt | 200 | 6fe19c149c3a3a257d73df490a78b2127779215fb4f6ef0d597b2e281f4d9f16 | yes |
| sort13_size62.ckt | https://raw.githubusercontent.com/alexanderskulikov/circuit_improvement/451e420f3985403d6d0a520f42f4d12cedbf1495/circuits/sort/sort13_size62.ckt | 200 | 1f72b225478711eef96eb456943cb50e89628f44aa5bbfc89c7725865a6dc58d | yes |
| sort14_size68.ckt | https://raw.githubusercontent.com/alexanderskulikov/circuit_improvement/451e420f3985403d6d0a520f42f4d12cedbf1495/circuits/sort/sort14_size68.ckt | 200 | e37b089de9e25bbc2d4e2ac078d7d84e39b31440795fc4ccaf097c265801c51a | yes |
| sort15_size73.ckt | https://raw.githubusercontent.com/alexanderskulikov/circuit_improvement/451e420f3985403d6d0a520f42f4d12cedbf1495/circuits/sort/sort15_size73.ckt | 200 | e15ac04c38a8284c9a4207e7f094e0e4adbcf803f4fdb69e07a946ffa5251276 | yes |
| sort16_size83.ckt | https://raw.githubusercontent.com/alexanderskulikov/circuit_improvement/451e420f3985403d6d0a520f42f4d12cedbf1495/circuits/sort/sort16_size83.ckt | 200 | 1807ff94e75104f9779d8a47ab39cf539e65c564a0c373a51e861bfbcd85ac77 | yes |
| sum13_size43.ckt | https://raw.githubusercontent.com/alexanderskulikov/circuit_improvement/451e420f3985403d6d0a520f42f4d12cedbf1495/circuits/sum/sum13_size43.ckt | 200 | 20b1b13896b6836558e816ca763c25af38baf2607b9652f7cb2ab3ba006a5039 | yes |
| sum14_size48.ckt | https://raw.githubusercontent.com/alexanderskulikov/circuit_improvement/451e420f3985403d6d0a520f42f4d12cedbf1495/circuits/sum/sum14_size48.ckt | 200 | 0b352ab1964c7e06f4c84b6e21634ed6ceeaf37540685de0d1fc5e715954f776 | yes |
| sum15_size51.ckt | https://raw.githubusercontent.com/alexanderskulikov/circuit_improvement/451e420f3985403d6d0a520f42f4d12cedbf1495/circuits/sum/sum15_size51.ckt | 200 | 1c93b77f48a19bffba3218e189a030954ada88ba7d9e12dd85bae8e51e1c03ca | yes |
| sum16_size59.ckt | https://raw.githubusercontent.com/alexanderskulikov/circuit_improvement/451e420f3985403d6d0a520f42f4d12cedbf1495/circuits/sum/sum16_size59.ckt | 200 | 785326efab5e4a11e9ed47c05d14db1cf6bfcb72dd81b2bf21bbe618f1489a3c | yes |

Notes:
- maj13_size46.ckt is the calibration file for the truth-table convention (see README) and is the published circuit_improvement value 46 for MAJ_13.
- maj15_size48.ckt is the seed (it equals the Cirbo XAIG MAJ_15 value 48 of Table 4).
- sort13..16 and sum13..16 are the neighbouring published cells used for the trivial-edit floor (tools/floor.py for MAJ/SORT; panel-work/novelty/extra/sum_floor.py for SUM).
- The circuit_improvement README and Cirbo are the primary authors of these circuits (see README, Credits). No file here was edited.
