# Record beaten: XAIG/B2 size of MAJ_13

Primary table (Cirbo, AAAI 2025, Table 4, "Size of XAIG circuits for MAJn"):
- URL: https://arxiv.org/pdf/2412.14933
- Author fetch: 2026-12-02T19:15:00Z approximately (file kept in the run folder, not copied here because it is a third-party PDF; written 20:15 Europe/Zurich), HTTP 200, 384063 bytes, sha256 ff0802e61fac5e5d9479d42f13596e73b5770380d61b8c50fb714c54f30bcc78.
- NOVELTY fetch: 2026-12-02T19:46:46Z, HTTP 200, 384063 bytes (same size).
- Extracted cell: n = 13, "Our tool, 2024" = 45; IWLS 2023 column = 52. Neighbouring Cirbo values: n = 7, 9, 11, 15 are 17, 24, 31, 48.

Status page of the bank target:
- URL: https://arxiv.org/abs/2509.13966
- Author fetch HTTP 200, sha256 1156aadb697d3f3c9ff3d170a5ab881b22a7cbdb27d7bfd494fe168672d71f64 (file kept in the run folder, not copied here).
- NOVELTY fetch 2026-12-02T19:49:51Z, HTTP 200, v2 dated 2026-09-24T07:43:00Z. The paper is about SUM/ADD/MULT and gives no MAJ_13 value.

Other values checked by NOVELTY (not the primary table):
- github.com/alexanderskulikov/circuit_improvement, HEAD 451e420 (2026-03-31): upstream file circuits/maj/maj13_size46.ckt = 46 (local copy published/maj13_size46.ckt, byte-identical, see published/PROVENANCE.md); maj15_size48.ckt = 48.
- IWLS 2024 (alanminko/iwls2024-ls-contest): MAJ_13 is ex46, XAIG best 45, AIG best 52.
- IWLS 2025 (alanminko/iwls2025-ls-contest, AIG only): ex14 = MAJ_13, published submissions 52 ANDs.
- IWLS 2026: AIG-only, no smaller B2/XAIG MAJ_13 value reported.
- VLSID 2025 (Costamagna et al., https://people.eecs.berkeley.edu/~alanmi/publications/2025/vlsid25_symm.pdf): XAIG MAJ_13 = 58 (Table II, majority column of row n = 13) and AIG MAJ_13 = 58 (Table I); the paper's own engine, not a record bar. The first version of this record said 62; corrected, see ERRATA.md.

Cirbo Table 3 is the SUM_n table; the MAJ_n values are in Table 4 (see ERRATA.md, point 3).

Cirbo Table 3 is the SUM_n table; the MAJ_n values are in Table 4 (see ERRATA.md, point 3).

Cirbo Table 3 is the SUM_n table; the MAJ_n values are in Table 4 (see ERRATA.md, point 3).

Cirbo Table 3 is the SUM_n table; the MAJ_n values are in Table 4 (see ERRATA.md, point 3).

Bar used for the listed cell: 45. Trivial-edit floor from published circuits: 42. Object: 40.
