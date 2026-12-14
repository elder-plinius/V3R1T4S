# Criterion review for A_2(8,3)

context: fresh native Codex subagent

The witness meets full criterion (a). Neither named partial result concerns this cell.

I read each line of `mixed8_6412.txt` as one matrix, including the empty matrix. Every row has eight binary entries. I checked the pivot columns and independently eliminated the rows over GF(2). The counts at dimensions 0, 3, 4, 5 and 8 were 1, 704, 5,005, 701 and 1. For each of the 20,553,666 unordered pairs I eliminated the stacked rows and computed twice the resulting rank minus the two dimensions. The minimum was 3. This also rules out duplicate subspaces.

[Table 8.1](https://arxiv.org/pdf/2112.11766) in `table.pdf` gives 5,687 to 9,191. The [earlier construction](https://arxiv.org/pdf/1804.02219) has 857 three-spaces and 29 five-spaces. Even keeping all of them after replacing the four-spaces by the [5,005-word seed](https://doi.org/10.5281/zenodo.25150216) and adding both endpoints would give only 5,893. Compatibility of that substitution is unnecessary for this count. The witness also exceeds the 5,897 comparison reported in `RECORD.md` by 515. I found no equal or larger result in the literature and web searches for mixed dimension subspace codes, A_2(8,3), 5,897 and 6,412. The comparison would fail if a prior value of at least 6,412 were identified.

confirmed_scope: The 6,412 matrices in `mixed8_6412.txt` give distinct subspaces of GF(2)^8 with minimum subspace distance 3, proving A_2(8,3) >= 6412.
pass: true
