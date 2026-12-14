# Qubit stabilizer code [[47,36]] of distance 4, above the codetables.de lower bound 3

## What

The object file's entry n=47, k=36 is a qubit stabilizer code [[47,36,4]] (11 independent commuting generators, no logical of weight 3 or less, a weight-4 logical), exactly checked here, and 4 is strictly above the live codetables.de QECC lower bound 3 for [[47,36]] (fetched 2026-10-19) and equals its upper bound; this covers only this cell under p1 and says nothing about novelty against the literature or about the other five cells.

The object file object/new_optimal_stabilizer_codes_r11_d4.json (sha256 3e9858a143b751d715399b3dc8248129a522c4d2628dfb3bc074f09c0930b9c0) holds six codes; this package claims only the entry n = 47, k = 36, and the other five entries are unclaimed data. The submission id uses the first 8 hex digits of the sha256 of the text "OBJECTSHA:n:k", where OBJECTSHA is the object file's full sha256 above, and n and k are this cell's values joined by colons: for this package, the text is "3e9858a143b751d715399b3dc8248129a522c4d2628dfb3bc074f09c0930b9c0:47:36", which gives c5bb83fb.

## Check it yourself

```sh
sh verify-it-yourself/run_checks.sh
```

- Requirements: python3 3.8 or later, standard library only.
- Rough laptop time: a few seconds.
- Expected last line: `ALL CHECKS PASS` (the checker's own line is `RESULT PASS [[47,36,4]] live [3,4]`).

## Compared to

| Source | Cell | Lower bound | Upper bound | Ours | URL | UTC fetch time |
|---|---|---|---|---|---|---|
| codetables.de QECC table (Markus Grassl) | [[47,36]] | 3 | 4 | **4** | https://codetables.de/QECC.php?q=4&n=47&k=36 | 2026-10-19T06:43:25Z |
| same page, first fetch | [[47,36]] | 3 | 4 | **4** | https://codetables.de/QECC.php?q=4&n=47&k=36 | 2026-10-19T06:10:56Z |

The page says "last modified: 2006-04-03" for the cell text. The qubit table is addressed with the form parameter q=4. Snapshot metadata, HTTP status and page sha256: the-record-we-beat/README.md. The panel's novelty report is panel/novelty.md; it found no competing value in the repository's merged, open or closed pull requests and no earlier posted distance-4 code for these parameters in six arXiv queries, and found that the standard propagation rules (add a qubit, drop a logical qubit, puncture, Rains shortening from the stored [[48,37]] code) do not give this value from other table cells.

## Not claimed

- This covers only this cell under the partial win p1 of the target codetables-binary-linear (a quantum code above the live codetables.de quantum lower bound). It is not a claim under the target's main success criterion, which concerns linear codes over GF(q), and it says nothing about the other five cells of the same object file.
- It says nothing about novelty against the literature beyond what the panel searched: the panel's search was weak (arXiv, a few queries, no access to Grassl's private tables or Magma), and an unposted or unindexed earlier code with these parameters cannot be excluded. The live table is the status source.
- The distance is exactly 4, which equals the cell's upper bound, so the cell closes. The six cells come from one construction (an extension of a [[64,53,4]] code with 11 parity checks); each was judged separately and none follows from another or from a neighbouring live cell, but a reader who counts constructions rather than cells should count one family.
- The object file credits its base code [[64,53,4]] to "Dastbasteh et al."; the novelty skeptic believed it was the Bierbrauer-Edel quantum twisted code and could not confirm the attribution. This package credits the base code only as codetables.de lists it (see Credits).
- The construction code is not in this package (how-we-built-it/README.md).
- Not peer reviewed. It was checked by a three-skeptic panel (panel/; the skeptics are Claude Code subagents of a different model family from the object's builder) and by the standalone checker shipped here.

## Filing history

New filing. It is not a refile of an earlier pull request.

## Credits

- Markus Grassl and codetables.de (https://codetables.de/): the quantum code table this claim is compared against, and the stored [[64,53,4]]-derived codes at neighbouring lengths.
- The base code [[64,53,4]], as codetables.de lists it: the cell page https://codetables.de/QECC.php?q=4&n=64&k=53 (read on 2026-12-11) gives "Construction type: Dastbasteh" and, as its construction field, "[[64, 53, 4]] quantum code over GF(2^2)" and "Quantum Twisted Code of length 64 with interval [ 27, 38, 52 ] and parameter kappa 3". We credit the base code as that page lists it and name no other author for it.
- The object's builder: the contributor's AI search agent (Gemini, called Argon), working for the contributor calgulbenkian.
- Contributor credit: calgulbenkian.
