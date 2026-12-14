context: fresh native Codex subagent

# Novelty of the binary mixed code in dimension eight

The 6,412 words exceed the largest published set found by 515. This judgment concerns the lower bound at subspace distance three.

### Table and other constructions

At 2026-12-14T01:57:25Z, [Kurz's status page](https://arxiv.org/abs/2112.11766) and [the survey](https://arxiv.org/pdf/2112.11766) both returned HTTP 200. Table 8.1 gives **5,687–9,191**. [Heinlein and Kurz, §6](https://arxiv.org/pdf/1804.02219) use 857 planes, 4,801 four-spaces and 29 five-spaces. Adding zero and the whole space gives 5,689. [Vander Galien](https://doi.org/10.5281/zenodo.25167942) gives 5,897.

I counted the dimensions in `mixed8_6412.txt` including the empty line. In dimensions 0, 3, 4, 5 and 8 the counts are 1, 704, 5,005, 701 and 1. The four-space list agrees row for row with [VerifyHash v1.0.0](https://doi.org/10.5281/zenodo.25150216). The contribution beyond that input consists of two endpoints and 1,405 words in the adjacent dimensions.

The archived 5,897-word set in the Vander Galien v1 zip has counts 1, 549, 4,797, 549 and 1. Even retaining all its outside layers while substituting the 5,005 four-spaces would give only **6,105**. Testing containment in the supplied coordinates leaves just 153 old planes and 145 old five-spaces compatible with that substitution. The same optimistic substitution into the Heinlein–Kurz layers gives 5,893. Relabelling and duality preserve the outside-layer total, and deletion cannot increase it.

### Shortening the larger neighbor

I tested both restrictions of the 77,110-word nine-dimensional distance-three code in the same v1 archive, `q2_n9_d3.txt.xz`. Across all 511 hyperplanes H and 511 points P, the largest single restriction to H has 3,596 words and the largest quotient from words containing P has 3,537.

For every P outside H, keep U contained in H and map V containing P to V intersected with H. This union need not have distance three. A four-space U and a five-space V sharing a plane yield two four-spaces at distance two. For each of the 130,816 choices, visit the eligible U in file order and match each to the first still unmatched eligible V in file order sharing a plane. Each match forces at least one deletion. I indexed the 15 planes of each U and looked up the 155 planes of each V. The maximum of the original union count minus the matching size was **5,063**. This upper bound only uses those conflicts. It rules out this shortening even with arbitrary deletions.

[The 2026 Braun–Etzion–Vardy result](https://arxiv.org/abs/2609.33719) concerns codes with an additional linear group structure. I found no qualifying improvement in that work or in the recent constant-dimension papers. The search establishes priority against the comparisons found, subject to later or unindexed publications.

### Search coverage

The search covered 2024-12-13 through 2026-12-14 UTC. Crossref title queries were “mixed dimension subspace codes” and “constant dimension subspace codes”. DataCite titles included “subspace code”, “subspace codes” and “constant-dimension codes”. Web searches included the claimed size, “mixed-dimension subspace codes” and “constant dimension codes lower bounds”. GitHub repository queries included “constant-dimension” with “code”, “subspace-code”, “mixed dimension” with “codes”, and “subspace codes”. The trees, releases and asset names for `constant-dimension-codes`, `record-subspace-code-a2-8-4-4-5005`, `coding-theory-records` and `propelinear-subgroup-codes` had no equal or larger result for this cell. The first lists a ternary code, the last concerns subgroups, and the VerifyHash release attachments were timestamp proofs.

In V3R1T4S, `TROPHY_CASE.md`, the complete `known-knowns/` path list, releases and the titles and bodies of 524 open and 870 closed pull requests gave no competing value. Pull requests #1450 through #1454 concern nonbinary fields. The binary q-Fano result in #1128 concerns planes in seven dimensions.

pass: true
