# V3R1T4S Skeptic Panel Report — Role: NOVELTY

context: Antigravity fresh subagent (isolated subagent, role NOVELTY)
target_id: jarvis-small-data-exfoliation-tc-mae
evaluated_utc: 2026-10-20T21:48:00Z

## 1. Honest Single-Fetch Audit of Primary Live NIST JARVIS-Leaderboard Status Pages

| Benchmark Task | Live Status Page URL | UTC Fetch Timestamp | HTTP Status | Last-Modified Header | Size (Bytes) | SHA-256 Checksum of Fetched HTML |
| :--- | :--- | :--- | :--- | :--- | ---: | :--- |
| **`dft_3d_exfoliation_energy` (Claimed Primary)** | `https://pages.nist.gov/jarvis_leaderboard/AI/SinglePropertyPrediction/dft_3d_exfoliation_energy/` | `2026-10-20T21:43:03Z` | `HTTP/2 200` | `Mon, 25 Aug 2025 15:37:32 GMT` | `169,881` | `a32c745dc8c71293b3deb66d12cd505d5a8664d808e0935b51e541cd74bf0cd5` |
| **`tinnet_N_ead` (Supplementary; `p1` Dropped)** | `https://pages.nist.gov/jarvis_leaderboard/AI/SinglePropertyPrediction/tinnet_N_ead/` | `2026-10-20T21:43:04Z` | `HTTP/2 200` | `Mon, 25 Aug 2025 15:37:32 GMT` | `170,439` | `f8b00af347359b3da3ad3965f1f349dd47f0a187fd6c8632bdb065b675b9c1a7` |

### 1.1 Live Leaderboard Table Rows Quoted Verbatim — `dft_3d_exfoliation_energy`

All 14 entries on `https://pages.nist.gov/jarvis_leaderboard/AI/SinglePropertyPrediction/dft_3d_exfoliation_energy/` (sorted ascending by test MAE in meV/atom, dataset size = `812`):

| Rank | Model Name | Dataset | Test MAE (meV/atom) | Team Name | Dataset Size | Date Submitted |
| :---: | :--- | :--- | :---: | :--- | :---: | :--- |
| **Claimed** | **`CLSS` (`object/AI-SinglePropertyPrediction-exfoliation_energy-dft_3d-test-mae.csv`, `sha256: 10169820be31c96ecdb8f2a08877dcdb1296ba62afabb43afaec59e259a44f82`)** | **`dft_3d`** | **`28.195924`** | **Claim** | **`812`** | **`2026-10-20`** |
| 1 | `matminer_xgboost` | `dft_3d` | `40.887` | `UofT` | `812` | `05-22-2023` |
| 2 | `matminer_rf` | `dft_3d` | `42.7554` | `UofT` | `812` | `05-22-2023` |
| 3 | `kgcnn_cgcnn` | `dft_3d` | `45.7621` | `kgcnn` | `812` | `09-26-2023` |
| 4 | `kgcnn_dimenetPP` | `dft_3d` | `46.1517` | `kgcnn` | `812` | `05-06-2023` |
| 5 | `kgcnn_coNGN` | `dft_3d` | `46.272` | `kgcnn` | `812` | `05-06-2023` |
| 6 | `kgcnn_coGN` | `dft_3d` | `47.6979` | `kgcnn` | `812` | `05-06-2023` |
| 7 | `kgcnn_schnet` | `dft_3d` | `48.3027` | `kgcnn` | `812` | `09-26-2023` |
| 8 | `matminer_lgbm` | `dft_3d` | `49.5104` | `Matminer` | `812` | `01-14-2023` |
| 9 | `matformer` | `dft_3d` | `51.661` | `JARVIS` | `812` | `01-14-2023` |
| 10 | `alignn_model` | `dft_3d` | `52.7033` | `ALIGNN` | `812` | `01-14-2023` |
| 11 | `cgcnn_model` | `dft_3d` | `52.7033` | `CGCNN` | `812` | `01-14-2023` |
| 12 | `cfid` | `dft_3d` | `62.1169` | `JARVIS` | `812` | `01-14-2023` |
| 13 | `cfid_chem` | `dft_3d` | `63.769` | `JARVIS` | `812` | `01-14-2023` |
| 14 | `kgcnn_megnet` | `dft_3d` | `68.2435` | `kgcnn` | `812` | `05-06-2023` |

### 1.2 Live Leaderboard Table Rows Quoted Verbatim — `tinnet_N_ead` (Supplementary; `p1` Dropped)

All 13 entries on `https://pages.nist.gov/jarvis_leaderboard/AI/SinglePropertyPrediction/tinnet_N_ead/` (sorted ascending by test MAE in eV, dataset size = `327`):

| Rank | Model Name | Dataset | Test MAE (eV) | Team Name | Dataset Size | Date Submitted |
| :---: | :--- | :--- | :---: | :--- | :---: | :--- |
| **Supp.** | **`CLSS` (`object/AI-SinglePropertyPrediction-ead-tinnet_N-test-mae.csv`, `sha256: 707e335f234b093a52fbebda8c649bea30adb40d569753f340a0254a6dd75b6b`)** | **`tinnet_N`** | **`0.068908`** | **Supp.** | **`327`** | **`2026-10-20`** |
| 1 | `alignn_model` | `tinnet_N` | `0.0871` | `ALIGNN` | `327` | `01-14-2023` |
| 2 | `Out-AI-SinglePropertyPrediction-ead-tinnet_N-test-mae.csv.zip` | `tinnet_N` | `0.1283` | `ALIGNN` | `327` | `01-14-2023` |
| 3 | `Out-AI-SinglePropertyPrediction-ead-tinnet_O-test-mae.csv.zip` | `tinnet_N` | `0.871` | `ALIGNN` | `327` | `01-14-2023` |
| 4 | `Out-AI-SinglePropertyPrediction-ead-AGRA_CHO-test-mae.csv.zip` | `tinnet_N` | `1.4925` | `ALIGNN` | `327` | `01-14-2023` |
| 5 | `Out-AI-SinglePropertyPrediction-ead-tinnet_OH-test-mae.csv.zip` | `tinnet_N` | `2.2395` | `ALIGNN` | `327` | `01-14-2023` |
| 6 | `Out-AI-SinglePropertyPrediction-ead-AGRA_CO-test-mae.csv.zip` | `tinnet_N` | `2.6554` | `ALIGNN` | `327` | `01-14-2023` |
| 7 | `Out-AI-SinglePropertyPrediction-ead-AGRA_COOH-test-mae.csv.zip` | `tinnet_N` | `3.8475` | `ALIGNN` | `327` | `01-14-2023` |
| 8 | `Out-AI-SinglePropertyPrediction-ead-AGRA_OH-test-mae.csv.zip` | `tinnet_N` | `5.3781` | `ALIGNN` | `327` | `01-14-2023` |
| 9 | `Out-AI-SinglePropertyPrediction-ead-AGRA_O-test-mae.csv.zip` | `tinnet_N` | `5.6385` | `ALIGNN` | `327` | `01-14-2023` |
| 10 | `alignnff_pretrained_wt0.1` | `tinnet_N` | `8.2278` | `JARVIS` | `327` | `01-14-2023` |
| 11 | `MATGL_pretrained` | `tinnet_N` | `10.7449` | `ALIGNN` | `327` | `01-14-2023` |
| 12 | `MACE_pretrained` | `tinnet_N` | `10.999` | `ALIGNN` | `327` | `01-14-2023` |
| 13 | `CHGNet_pretrained` | `tinnet_N` | `11.1922` | `ALIGNN` | `327` | `01-14-2023` |

## 2. Upstream Repository, Active Mirror (`atomgptlab`), Literature & V3R1T4S Audit

- Active `atomgptlab.github.io/jarvis_leaderboard/` mirror (`2026-10-20T21:47:29Z`): `dft_3d_exfoliation_energy` (`sha256: b67f5162c62fffec34667605441ac99f60ff8268b10c7ae579e6d09ec07b90a9`) lists `alignn_2026_nalignn_radius` (`36.5818 meV/atom`), strictly beaten by `28.195924 meV/atom` (`-22.92%`); `tinnet_N_ead` (`sha256: 2169dc69ae87f14f08d1ec5e6c4c270fc33fbb086cf0d80c7dfa4fda6d7af888`) lists #1 `alignn_model` (`0.0871 eV`), beaten by `0.068908 eV` (`-20.89%`).
- V3R1T4S `TROPHY_CASE.md` (`sha256: b946f68eb0a6473dd2224065a52390235a535d3282da24669f6724a1472171a1`) and open PRs (`sha256: b7de76c203780991d687a014ee753068eb131fe073e4e217858b36c6deed2212`): zero prior claims on `jarvis-small-data-exfoliation-tc-mae`.

pass: true
