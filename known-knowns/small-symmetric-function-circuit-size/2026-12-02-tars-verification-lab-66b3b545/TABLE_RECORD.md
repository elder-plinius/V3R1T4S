record written 2026-12-02T19:25:24Z; the fetches themselves were done between about 19:15Z and 19:20Z (no retries, plain curl). CORRECTED copy, see ERRATA.md (the as-reviewed text is in claim/TABLE_RECORD.md):
- arXiv 2412.14933 (Cirbo, AAAI 2025) Table 4: XAIG MAJ_n n=7,9,11,13,15: 17,24,31,45,48; IWLS 2023 best 18,29,40,52,68. -> MAJ_13 bar 45.
- github alexanderskulikov/circuit_improvement (HEAD 451e420, 2026-03-31): upstream file circuits/maj/maj13_size46.ckt (46; local copy published/maj13_size46.ckt, see published/PROVENANCE.md).
- github SPbSAT/cirbo (HEAD ca19a9f, 2026-10-13): no maj13 circuit file; tutorials only maj6/maj7.
- arXiv 2509.13966 v2 (Smaller Circuits for Bit Addition): SUM only, no MAJ values.
- arXiv 2102.12579: no MAJ table values found by grep.
- Costamagna-Mishchenko-Chatterjee-De Micheli, VLSID 2025 'Symmetry-Based Synthesis': Table II (XAIG, threshold functions, row n=13, majority column S>=7, read from the rendered PDF page): 58 (the first version of this record said 62, a misreading of garbled PDF text); Table I (AIG, row n=13, column |AIG|): 58. Both are the paper's own engine output, not a record bar.
- IWLS 2025 contest: AIG-only track (no XAIG), per call for submissions. IWLS 2024 (XAIG best 45, AIG best 52), IWLS 2025 (AIG 52) and IWLS 2026 (AIG only): checked by the NOVELTY reviewer, see panel/novelty.md; not by the author.
- V3R1T4S PRs/issues mentioning small-symmetric-function: only #393 (bank update, closed).
- status_source: https://arxiv.org/abs/2509.13966 (target status page)
