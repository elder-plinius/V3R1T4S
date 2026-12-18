# How We Found It

*(contributor text, unverified)*

1. The 2026-12-14 run proved `a(8) <= 88` (PR #1497); the 2026-12-15 nightly hunt re-checked the problem page (no third-party movement), then pointed the same pipeline one step lower.
2. Before the solve, the encoder was re-validated by regenerating the k=89 CNF byte-identically to the shipped artifact — an end-to-end reproduction control on the exact tool that produced the k=88 instance.
3. CaDiCaL solved `n8_k88.cnf` UNSAT in 29 minutes; drat-trim verified the 2.8 GB DRAT proof in 29 minutes (`s VERIFIED`). Monotonicity makes the earlier k=89 UNSAT a consistency check; k=88 alone gives `a(8) <= 87`.
4. The panel's Skeptic 1 went further than required: an independent encoder built from the pre-registration alone (the real independence), full calibration, byte-identity checks on both CNFs, and a deterministic re-run of the k=88 solve with its own drat-trim verification (the CNFs were aligned to be byte-identical, so the re-solve reproduces the same proof).
