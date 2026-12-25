context: subagent
novelty: NEW RECORD. The explicit random Hermitian-hull-1 [27,10]_4 construction yields a verified `[[27,9,10;16]]_2` code with d = 10, strictly beating the live table cell `[[27,9,9-18;16]]_2` (d_lower = 9, d_upper = 18) and the published known code `[[27,9,9;16]]_2` cited in arXiv:2607.02170 Table IV row 59. No equal or stronger object for (27,9,16) was found in the table, recent checked papers, known-knowns, or open/closed pull requests; d = 10 <= 18 and direct table propagation gives only 9.

## Live primary table

- URL: http://www.codetables.de/EAQECC/qubit.php
- One curl GET, User-Agent `V3R1T4S-novelty/1.0`, no retries: UTC 2026-12-23T15:48:07Z to 15:48:09Z.
- HTTP 200, effective URL unchanged, 1,194,336 bytes, SHA-256 `c84dea1ab3b3657e268462019569f0bf6b3cb15872ae0675d47ae9ae62536e6a`.
- Exact cell for (n,k,c)=(27,9,16): `[[27,9,9-18;16]]<sub>2</sub>` (rendered `[[27,9,9-18;16]]_2`), title `puncturing of [[28,9,10;16]] subcode of [[28,12,10;16]] quantum shortening of [[31,9,13;16]] arXiv:2207.05647`.
- This matches `claim/table_record.md` in URL, cell value, byte count, and SHA-256; that record's fetch was 2026-12-23T15:28:29Z.
- The fresh page has 7,752 entries and 6,715 gaps; d = 10 satisfies 9 < 10 <= 18.

## Claim verification and non-derivativity

Running the standalone checker on `claim/object.json` produced `CHECK: PASS`: `s=34`, rank over GF(2) 34, symplectic Gram rank 32 (`c=16`), `k=9`, exact enumeration of all 2^20 = 1,048,576 dual vectors gives `d=10` (9 minimum-weight vectors), and the classical GF(4) enumeration gives the same count. The object records a random systematic Hermitian-hull-1 `[27,10]_4` search (seed 270107, try 7), not a seed from a published code, and the paper's d = 9 object would give only 9 after the documented puncturing. No trivial deletion, restriction, relabelling, or local polish of a published object is claimed or apparent.

## Literature and table neighbours

- arXiv:2607.02170 Table IV row 59 lists known code `[[27,9,9;16]]_2 [14]` (its own row result is `[[23,9,9;14]]_2`), establishing d = 9 for the same cell. Text search found no `[[27,9,10;16]]` or stronger same-cell value in the paper. Its supplementary binary TSV has `[[27,9,10;14]]_2` and `[[27,11,10;16]]_2` but no `[[27,9,10;16]]_2`.
- arXiv:2609.31300 (25 Sep 2026) contains `[[27,9,10;14]]_2` and `[[27,9,13;18]]_2` (c=14 and c=18, not c=16), plus `[[27,10,10;15]]_2`; no `[[27,9,10;16]]` or stronger same-cell object.
- arXiv:2601.20600 (28 Jan 2026) has no (27,9,16) entry; its quaternary result is `[21,10,8]`. Exact web searches for `27,9,10;16`, including arXiv results, found no same-cell code.
- Live-table propagation into (27,9,16): the valid direct sources from printed entries are `[[27,10,9-17;16]]_2` (subcode), `[[28,8,10-20;16]]_2` (quantum shortening), and `[[28,9,10-19;16]]_2` (puncturing), each yielding at most d = 9; closure respecting the purity hypotheses gives 9, not >=10. (Unrestricted chaining from impure teleportation entries is invalid.)

## Project, known-knowns, and PR audit

- `TROPHY_CASE.md`: six result families, none EAQECC; no (27,9,16) cell.
- `known-knowns/codetables-eaqecc-qubit-gaps`: one entry only, cell (19,2,9), `[[19,2,11;9]]_2`; no (27,9,16). Other code tables checked contain no same-cell qubit EAQECC or stronger entry for (27,9,16).
- The all-state PR snapshot has 1,486 PRs and 19 EAQECC-related mentions; the only qubit EAQECC PR is closed #1051 for (19,2,9), and none concerns (27,9,16) or a stronger value.

## Conclusion

The verified `[[27,9,10;16]]_2` object strictly exceeds the live lower bound (9), the published same-cell known code (9), and all checked recent literature, table closures, repository records, and pull requests. No equal or better published object was found.

pass: true
