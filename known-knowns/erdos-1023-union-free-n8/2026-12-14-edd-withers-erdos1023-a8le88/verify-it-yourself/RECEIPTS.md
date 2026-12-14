# Verification Receipts

- **Object CNF (gzipped):** `object/n8_k89.cnf.gz` — sha256 `96bb5e59d4d4c89a4774b0b56011261230a6f1505604f346f09009a95fc370ac` (uncompressed CNF sha256 `0584813f7baeb9c367517219dfb0f114e71ed68a519b5c44b79402e2d3b9083c`, 1,133,026 bytes, 29,914 vars / 73,920 clauses)
- **Solver verdict file:** `object/n8_k89.sol` — sha256 `bde6e1eede96772c07c8ce29fd18088863815bd043aa59a06f11f5838cf8a162` (16-byte CaDiCaL `s UNSATISFIABLE` witness, exit 20)
- **Solver log:** `object/n8_k89_cadical.log` — shipped sha256 `0f974e0f2da207790cde20ace49ec807aa435ec59e6a3227caedae9df12a1766` (CaDiCaL 3.0.1, 2,869.63 s, 257.89 MB RSS, no timeout; the local hostname in the build banner was redacted before shipping, so this hash differs from the on-disk original)
- **Proof check log:** `object/n8_k89_drat_trim.log` — shipped sha256 `cf0a7752e7b4709bfcbd41aff2d27626620660224d5d4bda17e3a0b235b9d07f` (drat-trim, `s VERIFIED`, 3,196.727 s, exit 0, 2026-12-14T05:14:46Z)
- **DRAT proof (on disk, not shipped — 4.0 GB):** sha256 `983cdf5edbfca6ddfbeb30595936276bcd40e0132033ddcb89cc3b9f41de4ec3`
- **Deterministic encoder:** `verify-it-yourself/gen_cnf.py` — regenerates the CNF byte-identically; `run_checks.sh` proves it.
- **Panel:** three independent fresh-context skeptics, all `z-ai/glm-5.3` via nous (same model family as the author run; disclosed), all `pass: true` (see `panel/`; Skeptics 1 and 2 wrote their own code, Skeptic 3 ran live prior-art searches).

## Erratum on shorthand and edited copies
- The PREREG and panel reports use the shorthand "Loo's 89" / "Loo's published a(8) <= 89" for the bound obtained by evaluating Loo's 2015 recursion with `a(7) = 44` (Blair, June 2026); the README wording is the correct attribution.
- Edited copies relative to our on-disk run originals: the shipped PREREG header stamp was corrected (03:20 -> 03:18 UTC; body byte-identical), each panel report gained a context header line, one garbled hash in the Skeptic 1 report was completed, one internal dossier-path line was removed from the Skeptic 3 report, and the solver log's hostname line was redacted (disclosed above). No mathematical content was altered.
