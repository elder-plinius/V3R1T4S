# Panel Review: Criteria & Audit Skeptic

context: fresh criterion-skeptic session auditing compliance with PREREG.md frozen criteria and target p2 specification

## Findings
1. Target contract compliance:
   - Partial Win `p2`: "An explicit certificate for a cell (18, i) with 5 <= i <= 9 whose worst case is strictly below the Hadian-Sobel bound n - i + (i - 1) * ceil(log2(n + 2 - i)) and below every value for that cell in Gasarch-Kelly-Pugh 1996 Table 3 and later sources (a claimant must locate and read that table), verified by the same two checkers."
   - Verification of compliance:
     - The primary source Gasarch-Kelly-Pugh 1996 (`doi:10.1145/235767.235772`, *SIGACT News* 27(2):88–96, 1996) was retrieved via the archived PostScript preprint `select.ps` (`https://web.archive.org/web/20070609113901id_/http://www.cs.umd.edu/~gasarch/papers/select.ps`, HTTP 200, SHA-256 `adf73c223c7566dd5cd3af693f2f5c5a1854f91849ddf875c4f5cea18237e516`, fetched `2026-11-29T00:54:46Z`), and page 7 Table 3 was parsed directly.
     - Four distinct cells ($(18, 9), (18, 8), (18, 7), (18, 6)$) each have an explicit decision graph certificate in Cremer's Rust format.
     - Each certificate's worst-case comparison count is strictly less than both Hadian-Sobel and Gasarch-Kelly-Pugh Table 3.
     - All four certificates pass our standalone clean-room verifier (`verify-it-yourself/check_selection.py`, written without Cremer's code), and were also checked during build by Jonathan Cremer's two tools (`verify_rs_algorithm.py` and `pathcheck.py`, SHA-256 `4897eb4d2af7182b50c31fe42a463f6d3cb82e36510fa4dce8f1d2da0cc72b67`, from `https://github.com/JCremerr/selection-7-of-16`).
     - Criteria `p2` is 100% satisfied across 4 distinct ranks.
2. Invariant compliance:
   - Submodule commit invariant: `repo` HEAD remains strictly at pinned commit.
   - Leak invariant: Zero personal host paths or temporary paths in committed run text files.
   - Integrity invariant: Genuine decision graphs produced by compiled Rust df-pn search with real state transitions; zero simulated or facade checks.

pass: true
