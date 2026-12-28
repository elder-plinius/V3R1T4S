# Verification Receipts (`2026-10-29-mizopl-61e59c7d`)

## 1. Default Offline Standalone Verification + Negative-Mutation Suite
```bash
bash verify-it-yourself/run_checks.sh
```
```text
Standalone verification (0 builder imports; 17 pinned source digests + independent canonical fingerprints): 1,008-cell Huber-Wyderka audit (485 populated, 523 blank, (8,6)&(11,3) Unknown, 0 Scott violations), 25,503 symplectic cuts across 8 stabilizer codes, [[15,0,8]]_5 (w_pure=7, 190/6,435 bad cuts) & [[15,0,8]]_7 (pre-2026-10-21 w_pure=1, 3,003/6,435 bad cuts -> 2026-10-21 cyclic w_pure=8, 0/6,435 bad cuts) purity erratum, literature certificates & 400 null controls; rejected 5/5 negative mutations ((8,6) Unknown->Yes and promoting either impure [[15,0,8]] example).
PASS
```

## 2. Live 17-Source Pinned Verification (`2026-12-27T18:36Z`)
```bash
bash verify-it-yourself/run_checks.sh --fetch-pinned-sources
```
```text
Standalone verification (0 builder imports; 17/17 pinned external sources fetched & parsed live): 1,008-cell Huber-Wyderka audit (485 populated, 523 blank, (8,6)&(11,3) Unknown, 0 Scott violations), 25,503 symplectic cuts across 8 stabilizer codes, [[15,0,8]]_5 (w_pure=7, 190/6,435 bad cuts) & [[15,0,8]]_7 (pre-2026-10-21 w_pure=1, 3,003/6,435 bad cuts -> 2026-10-21 cyclic w_pure=8, 0/6,435 bad cuts) purity erratum, literature certificates & 400 null controls; rejected 5/5 negative mutations ((8,6) Unknown->Yes and promoting either impure [[15,0,8]] example).
PASS
```

## 3. Verified Negative-Mutation Rejections (`5/5` Rejected, Both Live-Source and Offline)
- `change_(8,6)_Unknown_to_Yes` (counts consistently updated): rejected directly against raw Bokeh `table.html` (live) and Unknown-cell + canonical table digest guard (offline).
- `promote_impure_15_5_to_settled` (count-preserving swap keeping 23 rows): rejected (`Impure false positive (15,5) must never be promoted into settled_positive_blank_cells`).
- `falsify_impure_15_5_as_pure`: rejected mathematically (`D5_n15_k0: claimed bad_cuts=0 != recomputed 190`).
- `promote_impure_15_7_direct_sum_as_pure`: rejected mathematically (`D7_n15_k0_2026_10_21_cyclic: claimed bad_cuts=0 != recomputed 3003`).
- `falsify_impure_15_7_pre_as_pure`: rejected mathematically (`D7_n15_k0_2026_10_20_direct_sum: claimed bad_cuts=0 != recomputed 3003`).

## 4. Key Artifact Digests
- `object/huber_wyderka_settled_blanks_audit.json` (unchanged): `61e59c7d803dc3e81b80fdad691633779ff2209bb220e34d8ee6b1bb661dfb12` (`130,254` bytes)
- `how-we-built-it/PREREG.md` (original preserved unmodified): `64d6e0c47e7b4e3492102e6662bde505a792c9f2282a389c1fbacd116dabf9b0`
- `how-we-built-it/PREREG.v2.md` (timestamped `2026-12-27T18:32:28Z` plan with `null_test:` declaration): `b5ebfc1ee2bb94e7aca7a7edaa35c4954926b14127d8c364c6af175869a38121`
- `verify-it-yourself/check_ame_claim.py` (standalone, 0 builder imports): `8bd281fa70af680726b9649c990d98ce30bfbe181cb0bfbc1765464c3af41a47`
