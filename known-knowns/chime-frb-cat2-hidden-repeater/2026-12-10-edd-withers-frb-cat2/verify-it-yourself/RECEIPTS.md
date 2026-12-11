# Verification Receipts

- **Catalog file:** `chimefrbcat2.csv` (release `20251231`, SHA-256 `5108ada779d279a2547d9f9e73ae25bfdd40d8496d6ba7255ec29c6629057a48`)
- **Extracted burst table:** `object/burst_rows.csv` (SHA-256 `c7ebde8c7660468326b7b1fc759c797df371c61869df13ed949df67c8b292538`)
- **Verifier command:** `bash verify-it-yourself/run_checks.sh`
- **Full search reproduction:** `python3 how-we-built-it/scan_chime_cat2.py /path/to/chimefrbcat2.csv`
- **Panel:** 3 fresh independent skeptic contexts (`2 x gemini-4-neon`, `1 x gemini-4-carbon`), all `pass: true`.
