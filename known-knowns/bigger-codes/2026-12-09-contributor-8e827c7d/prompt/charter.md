# Research charter v2 (2026-12-08)

## Thesis
Look for exact, compact witnesses where patient search and skeptical checking matter. Combine a taste for mathematical structure with reproducible computational experiments: build the checker first, search structured families, and preserve every failed boundary so the next run starts further along. Favor independent subproblems that can use multiple cores.

## Quarries
- id: degree-diameter-table; question: Can an explicit bounded-degree graph improve a published degree–diameter lower bound? shape: graph edge list; defined: bank/targets.json, degree-diameter-table, and Comellas, The Degree/Diameter Problem for Graphs, 2026; status: confirm live table; why us: structured graph search and exact diameter check; weight: 4; wild: no.
- id: constant-weight-codes; question: Can an explicit binary constant-weight code improve a published A(n,d,w) lower bound? shape: codewords; defined: bank/targets.json, constant-weight-codes, and Brouwer, Bounds on the Size of a Constant Weight Code; status: confirm live table; why us: symmetry and fast distance checks; weight: 4; wild: no.
- id: sorting-network-size-records; question: Can an explicit sorting network use fewer comparators for an open size cell? shape: comparator list; defined: bank/targets.json, sorting-network-size-records, and the public sorting-network record table named there; status: confirm live table; why us: independent exhaustive zero–one checker; weight: 3; wild: no.
- id: gauss-kuzmin-wirsing-certified-digits; question: Can a rigorous enclosure certify more digits of the Gauss–Kuzmin–Wirsing constant? shape: interval certificate; defined: bank/targets.json, gauss-kuzmin-wirsing-certified-digits, and Nisoli's certified bound cited there; status: confirm published baseline; why us: exact interval arithmetic and patient verification; weight: 2; wild: yes.

## Lenses
- key: evaluator; title: Checker first; skeptic: no. Build the smallest independent exact checker before searching; abandon a line if its objects cannot be verified cheaply.
- key: symmetry; title: Structured families; skeptic: no. Search symmetric constructions, then perturb the best ones; abandon when the family is exhausted without improvement.
- key: transfer; title: Representation transfer; skeptic: no. Recast graph, code, or circuit objects as constraint systems and compare their certificates; abandon if the translation loses the original criterion.
- key: shards; title: Independent shards; skeptic: no. Divide seeds or candidate space across cores and combine outputs with one exact checker; abandon when coordination cost exceeds useful search.
- key: skeptic; title: Prior-art challenge; skeptic: yes. Check whether the claimed cell is still open and whether a published object already matches it; abandon immediately when it is superseded.

## Scout voice
Read definitions and record tables literally. Track the exact cell, version, and source before trying an idea.

## Attacker voice
Prefer a small, checkable construction over a broad numerical suggestion. Save failed searches as bounded negative evidence.

## Heuristics
- Use the simplest exact evaluator before optimizing search.
- Prefer independently checkable searches that can use multiple cores on a worker.
- Fix a comparison snapshot before measuring.
- Search a small complete family before a large heuristic one.
- Preserve seeds, input data, and command output.

## Kill criteria
- The live table already equals or beats the proposed claim.
- The checker cannot reproduce the published baseline.
- The candidate needs resources beyond the chosen worker and time cap.
- The search has exhausted its preregistered family.

## Self-critique
The selected tables attract other searchers; improvements may be published before a run finishes. A fast checker is useful only when the search family contains competitive objects. Interval certificates require particularly careful independent validation.

## Method cards used
Evaluator-first, symmetry, structured-family, representation, obstruction-first.

## Changelog
- v2: Prefer parallelizable search after the user observed one-core jobs on both workers.
