# Run It Yourself

## Prerequisites
- Python 3.9+ (standard library only: `argparse`, `copy`, `hashlib`, `itertools`, `json`, `math`, `os`, `random`, `re`, `sys`, `urllib.request`). Zero third-party packages, zero copied HTML files, and zero builder imports.

## One-Command Offline Verification + Negative-Mutation Suite (`~2.7s`)
```bash
bash verify-it-yourself/run_checks.sh
```

Expected output:
```text
Standalone verification (0 builder imports; 17 pinned source digests + independent canonical fingerprints): 1,008-cell Huber-Wyderka audit (485 populated, 523 blank, (8,6)&(11,3) Unknown, 0 Scott violations), 25,503 symplectic cuts across 8 stabilizer codes, [[15,0,8]]_5 (w_pure=7, 190/6,435 bad cuts) & [[15,0,8]]_7 (pre-2026-10-21 w_pure=1, 3,003/6,435 bad cuts -> 2026-10-21 cyclic w_pure=8, 0/6,435 bad cuts) purity erratum, literature certificates & 400 null controls; rejected 5/5 negative mutations ((8,6) Unknown->Yes and promoting either impure [[15,0,8]] example).
PASS
```

## Live Pinned-Source Verification (All 17 External Sources Parsed Directly, `~5.9s`)
```bash
bash verify-it-yourself/run_checks.sh --fetch-pinned-sources
```
- Fetches all 17 pinned external pages (Huber-Wyderka `table.html`, `codetables.de/QECC/`, 14 `codetables.de` `QECC.php` pages, and `google-deepmind/formal-conjectures@d9f6ffa8dd7fc2b8b597dd1f7a824d27b12b88af` `FormalConjectures/OpenQuantumProblems/35.lean`), asserts all 17 exact byte sizes and SHA-256 digests, parses the raw Bokeh `ColumnDataSource` and all `codetables.de` HTML stabilizer matrices and bounds directly, verifies every finite-field proof from scratch, and confirms all 5 negative mutations are rejected against the live parsed sources.
- To run against a local directory of downloaded pinned sources without network access:
  ```bash
  bash verify-it-yourself/run_checks.sh --sources-dir /path/to/pinned_sources
  ```

## Pre-Registration & Plan History
- Original pre-registration preserved unmodified: `how-we-built-it/PREREG.md`.
- Timestamped v2 pre-registration with explicit `kit/RUN.md` step 3b `null_test:` declaration and independent rerun plan: `how-we-built-it/PREREG.v2.md`.
