# The Record We Beat — Live Status Snapshot

No third-party HTML pages, PDFs, or model files are copied into this package; only URLs, UTC fetch times, HTTP status codes, selected response metadata, SHA-256 digests of the fetched bytes, and extracted cells are recorded below.

## Primary Status Table & Benchmark Repository Fetches

All fetches used a single plain `GET` request per URL (`User-Agent: V3R1T4S-research-lab` for scout; `User-Agent: V3R1T4S-panel-novelty` for independent panel re-fetch) with zero retries.

| Resource | URL | UTC Fetch Time | HTTP | SHA-256 of Fetched Bytes | Extracted Value / Status |
|---|---|---|---|---|---|
| ARCH-COMP26 AINNCS report page (`status_source`, scout) | https://easychair.org/publications/paper/GsKW | `2026-12-10T01:23:17Z` | `200` | `6c42855dd27c0af6fc18b58a44428c8208bf7747ca6a63c068256786600b1382` | Sasaki et al., EPiC Vol. 110, pp. 85–130, Published July 3, 2026, DOI `10.29007/637n` |
| ARCH-COMP26 AINNCS report page (`status_source`, panel re-fetch) | https://easychair.org/publications/paper/GsKW | `2026-12-10T02:50:21Z` | `200` | `6c42855dd27c0af6fc18b58a44428c8208bf7747ca6a63c068256786600b1382` | Identical digest; still latest ARCH-COMP AINNCS report |
| ARCH-COMP26 AINNCS report PDF (panel re-fetch) | https://easychair.org/publications/paper/GsKW/download | `2026-12-10T02:51:09Z` | `200` | `964326d7d418eeb9ecc258c655f358e1764fdb08fdc1d97e0a12432cc3c7fb3e` | 2D Spacecraft Docking unsolved (`?` CORA & JuliaReach; CROWN-Reach & immrax omitted) |
| Benchmark repo `main` commit (`Kiguli/ARCH-COMP2026`) | https://api.github.com/repos/Kiguli/ARCH-COMP2026/commits/main | `2026-12-10T02:51:14Z` | `200` | `8bbfa1885f63796f0b123a8691581c649c463ece777bf9311784d67a4edfbbc2` | Commit `d55dcc39f6496720adbf8ffdb7ff8c6e04bb8f26` (`2026-03-26T10:35:42Z`), 0 releases, 0 tags |
| Benchmark `model.onnx` | https://raw.githubusercontent.com/Kiguli/ARCH-COMP2026/main/benchmarks/Docking/model.onnx | `2026-12-10T01:23:17Z` | `200` | `cc46c45e5ee7a0a5df433d31b19089cebe2ae64aeb6a0dc7ec47e51818368bf7` | Exact match to bank pin (`274,562` bytes) |
| Benchmark `dynamics.m` | https://raw.githubusercontent.com/Kiguli/ARCH-COMP2026/main/benchmarks/Docking/dynamics.m | `2026-12-10T01:23:17Z` | `200` | `fdfa1cad73e34e056cba033d25d01da2ada42b1f0f03f842ed8033971f4327a1` | Clohessy–Wiltshire ODE (`m = 12`, `n = 0.001027`) |
| Benchmark `specification.txt` | https://raw.githubusercontent.com/Kiguli/ARCH-COMP2026/main/benchmarks/Docking/specification.txt | `2026-12-10T01:23:17Z` | `200` | `3542ea2d5cb6a61c4162b4520a61ca141e136f187e441acd7b6bf84bd0070fdf` | `X0 = [70, 106]^2 x [-0.28, 0.28]^2`, 1 s step, property (14) |
| CLIPPER preprint abs | https://arxiv.org/abs/2609.16298 | `2026-12-10T01:24:28Z` | `200` | `a5896a232f16b6b6c83623ed79f65f372363077032921d951269e036f3c6ea1b` | Sep 14, 2026 (Akinwande, Kochenderfer, Barrett) |
| CLIPPER preprint PDF | https://arxiv.org/pdf/2609.16298.pdf | `2026-12-10T01:24:28Z` | `200` | `f654c7e612d34e3dfcb58ee7c04b840a659152443e3af46243078861adefbf84` | Table 1: CLIPPER `×`, OvertPoly `U`, OVERTVerify `U`, immrax `×`, CROWN-Reach `×`, CORA `×` |
| V3R1T4S PR search (`docking`) | https://api.github.com/search/issues?q=repo:elder-plinius/V3R1T4S+is:pr+docking | `2026-12-10T02:51:30Z` | `200` | `c9938edecb99d754b2d039ac9eec320a94c769b6a6417921e2dcbef9e2fe01a0` | `total_count: 0` |

## Extracted ARCH-COMP26 Cells (2D Spacecraft Docking)

From `ARCH-COMP26 Category Report: AINNCS` (Sasaki et al., EPiC Vol. 110, pp. 85–130, July 3, 2026):
- **CORA (Table 1, p. 101; Section 4.1.10, p. 106):** `?` (`95.038 s`) — *"the reachable set explodes over time and thus we are unable to verify the benchmark."*
- **JuliaReach (Table 4, p. 117; Section 4.4.10, p. 121):** `?` (`7.489 s`) — *"Correctness can be proven for a smaller initial set [70, 106]^2 x [-0.14, 0.14]^2"* (25% of velocity square).
- **CROWN-Reach (Table 2, p. 108) & immrax (Table 3, p. 114):** Docking omitted (no result).
- **Category summary (Section 5, printed p. 124):** *"the nonlinear safety specification causes the benchmark to remain unsolved one more year."*
- **Additional late-2026 check:** ReachECO (`arXiv:2611.20781v2`, Dec 3, 2026, Table 3) also explicitly marks the competition `tanh` Docking controller `×` (unverified). No ARCH-COMP27 AINNCS report or repository exists as of `2026-12-10` (ARCH-COMP27 is scheduled for March–June 2027).
