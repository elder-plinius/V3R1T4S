# Verification Receipts

- **Object CNF (gzipped):** `object/n8_k88.cnf.gz` — sha256 `7fb4f9511d078685269212432976a1b3951e14803a5c50ebb45cee9d4ac3b40a` (uncompressed CNF sha256 `8a88d32307539a593de10ff5845c9bcda09e62dab9acd111d2c33a5b92393d78`, 1,136,024 bytes, 30,003 vars / 74,096 clauses)
- **Solver verdict file:** `object/n8_k88.sol` — sha256 `bde6e1eede96772c07c8ce29fd18088863815bd043aa59a06f11f5838cf8a162` (16-byte CaDiCaL `s UNSATISFIABLE`)
- **Solver log:** `object/n8_k88_cadical.log` — shipped sha256 `553fcd86c7c7c842b2eac9d00ce5f31a2fad25d2a97e208dbae54aadcea5ae95` (CaDiCaL 3.0.1, exit 20, 1,724.52 s, 225.88 MB RSS, no timeout; the local hostname in the build banner was redacted before shipping, so this hash differs from the on-disk original)
- **Proof check log:** `object/n8_k88_drat_trim.log` — shipped sha256 `e0fa88dbf7ca51a29f07f7465370a2aeaee2618f8a745e9965d699c12aa2575e` (drat-trim, `s VERIFIED`, 1,751.166 s, exit 0)
- **DRAT proof (on disk, not shipped — 2.8 GB):** sha256 `c9e27b0d9befe8f4ccc88c6df37cd5d39a8f7b1c438b949cec8f7a7cee84c09c`
- **Deterministic encoder:** `verify-it-yourself/gen_cnf.py` — regenerates the CNF byte-identically; `run_checks.sh` proves it.
- **Panel:** three independent fresh-context skeptics, all `z-ai/glm-5.3` via nous (same model family as the author run; disclosed; Skeptic 1 wrote its own code; Skeptic 2 audited the chain on disk; Skeptic 3 ran live prior-art searches), all `pass: true` (Skeptic 2 after a one-line attribution fix to the claim README, re-gated `pass: true`).

## Edited copies note
- The shipped `how-we-built-it/PREREG.md` is the 2026-12-14 frozen original (the encoder description this run reused); this run's own pre-registration is shipped alongside as `how-we-built-it/PREREG_k88.md` (k=88, 7,200 s cap; its header stamp was corrected with a disclosed note). Skeptic 2's first-pass verdict (`panel/criterion.md`) is shipped verbatim through its original `pass: false`, followed by a Re-gate heading pointing to the full re-gate report (`panel/S2_REGATE.md`) and final `pass: true`. The shipped solver log has the hostname redacted (disclosed above). Panel verdicts in `panel/` are the skeptics' own words with context headers added.

## Erratum on shorthand
- Skeptic 2's first-pass report (panel/criterion.md) quotes the claim README's original headline line, which repeated the attribution error caught at the 2026-12-14 gate ("Loo's published a(8) <= 89" — Loo's 2015 table lists 119; the 89 comes from evaluating Loo's recursion with Blair's a(7)=44, June 2026). The line was fixed and Skeptic 2 re-gated pass: true; the report is kept verbatim as the audit record. PREREG.md (the frozen 2026-12-14 original) uses the same shorthand once; the README wording is the correct attribution.
- The GitHub handle appearing in panel/novelty.md is the public commit identity under which our PRs (#1436, #1497) are opened — not personal information; the third-party handle for PR #1047's author is likewise public on the target repo.
