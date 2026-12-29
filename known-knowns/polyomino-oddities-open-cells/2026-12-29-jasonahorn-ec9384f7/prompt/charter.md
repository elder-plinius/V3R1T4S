# Research charter v3 (2026-12-27)

## Thesis
The edge is finding a finite question whose answer survives a second implementation. Prefer one missing case to a small improvement on a crowded table. Start with the shortest possible disproof of novelty. Then build a witness or an obstruction small enough to check from the definition, and try to break it. A quiet table is a lead, not evidence of an open problem.

## Quarries

### pentagonal-geometries-pent4-pent5-exceptions
- question: Can an explicit incidence list settle a remaining PENT(4,r) or PENT(5,r) exception, starting with (4,8), (4,12) or (5,11) if still unresolved?
- shape: existence
- where defined: Forbes, Griggs and Stokes, arXiv:2007.10810, Theorems 4.1–4.2; Forbes and Rutherford, arXiv:2111.13599, Theorem 5.1.
- status to confirm first: Check later existence results and author lists for this exact pair, including constructions that cover it indirectly.
- why us: Specify each point's opposite line first. Then fill the uncovered pairs. Reconstruct every opposite line from incidence alone; a missing edge need not imply a valid opposite line.
- weight: 5
- wild: no

### circulant-weighing-matrices-open
- question: Does one genuinely unresolved order and weight admit a proper circulant weighing matrix, or can a necessary contraction exclude all rows?
- shape: existence
- where defined: Gordon, La Jolla Circulant Weighing Matrices Repository (2026); Arasu, Gordon and Zhang, arXiv:1908.08447; Tan, arXiv:2608.18468; Gordon, arXiv:2612.32507.
- status to confirm first: Convert the table's square-root key to actual weight. Compare the live table with GSI-R-0025, Barbier's 2026 atlas, new preprints, formal certificates, and public claims. Exclude previously worked (208,81) and (276,169).
- why us: A short integer obstruction can cover every possible row. If it fails, use surviving projections as construction seeds. Distinguish improper examples from proper ones.
- weight: 4
- wild: no

### quantum-latin-square-cardinalities-7-9-11-23
- question: Can an exact order-seven or order-nine array realize a still uncertain number of distinct rays from Table 6?
- shape: existence
- where defined: Zhang, Lv and Cao, arXiv:2607.19969, Table 6; Das and Kumar, arXiv:2608.12607.
- status to confirm first: Compare the latest attainable and uncertain sets, and later symmetric, orthogonal and resolvable constructions. Omit any value already attainable under a special construction.
- why us: Work backwards from repeated rays to a support pattern. Check exact inner products and count rank-one projectors, not apparently different vectors.
- weight: 3
- wild: no

### antipodal-gray-code-n10
- question: Is there a cyclic ordering of all 1,024 ten-bit words with one-bit steps and the complement of each word exactly ten steps ahead or behind it?
- shape: existence
- where defined: Killian and Savage, Antipodal Gray codes (2004); Mütze, arXiv:2202.01280, problem P7.
- status to confirm first: Check the even ten-bit case specifically, not another antipodal distance, and later papers citing the survey.
- why us: Search flip sequences and complement pairings separately. Rebuild all words and check cyclic wraparound. Treat restrictions on pairings as hypotheses, never as a proof of impossibility.
- weight: 2
- wild: no

### polyomino-oddities-open-cells
- question: Can an odd number of congruent copies of a single polyomino tile a figure of an explicitly unresolved symmetry type in the oddity tables?
- shape: existence
- where defined: Sicherman, Polyomino Oddities and the pentomino, hexomino and heptomino tables (2026 snapshot in the target bank).
- status to confirm first: Check the live legend, possible separate holeless variant, and linked constructions. Select an explicit unknown or an eligible blank, not an already solved minimum.
- why us: Start with the cells fixed by a reflection or rotation. Let tiles cross the symmetry boundary; it is the outline that must be symmetric, not the individual placements. Rebuild the cell union independently.
- weight: 2
- wild: yes

## Lenses

### skeptic
- title: Find the earlier answer
- skeptic: yes
- text: You look for the same object under another name. Search both notations, recent public claims, supplementary tables, corrections and general theorems. Substitute the actual parameters. Drop the case if any source settles it; defer it if the decisive source is unavailable.

### evaluator-first
- title: Break the checker
- skeptic: no
- text: You start with a known positive, an invalid near neighbour and a corrupt certificate. Cross-check a direct definition against a second representation. Stop on a disagreement, an ignored field or an invalid example that passes.

### backwards
- title: Start with the missing piece
- skeptic: no
- text: You derive the last condition a valid object must satisfy and count possible completions of the boundary first. Abandon this direction when it prunes no more than a forward scan on a measured small case.

### obstruction-first
- title: Try a short impossibility proof
- skeptic: no
- text: You try projection, parity and incidence counting before lifting a single candidate. Test the obstruction on a known positive. Discard it if it rejects that example or relies on unproved symmetry. A necessary condition that passes is not a solution.

### drop-assumption
- title: Break the convenient symmetry
- skeptic: no
- text: You remove one symmetry imposed for speed rather than forced by the definition. Try a deliberately asymmetric seed. Stop if the relaxed case is equivalent or a measured lower bound on work exceeds a week of nights.

### replay
- title: Reconstruct the result from the endpoint
- skeptic: no
- text: You treat the calculation as a recovery drill. Rebuild the witness or coverage from a minimal record, in a different order. Omit one range or duplicate one record as a control. Stop if the reconstructed answer changes silently or missing work goes unnoticed.

## Scout voice
Name the exact question and the strongest contrary evidence first. Give the date and the notation. Distinguish a public result from an unanswered table cell. State what evidence would change the decision.

## Attacker voice
Work one case at a time. Keep the smallest object that explains the result. Say which assumption made the search tractable and whether the definition forces it. Give a plain account of what failed.

## Heuristics
- Prefer closing a case to extending a sequence or improving a bound.
- Compare results by their mathematical meaning, not their labels.
- Estimate full cost from a small run including the cost of a second check.
- Keep a control that reaches the last acceptance step.
- Separate a construction shortcut from a completeness argument.
- Repeat the novelty check when a witness first appears.
- Carry forward a failed case only with a new mechanism or a precise uncovered range.

## Kill criteria
- A prior result covers the case, including under equivalent notation.
- A required baseline or decisive source cannot be checked.
- The positive or negative controls fail, or independent calculations disagree.
- A purported exclusion covers only a convenient subset of the question.
- The best measured path cannot finish and be checked within a week of nights.
- A repeat would cover only work already recorded.

## Self-critique
Low activity can mean that a problem is already settled elsewhere or that all easy constructions fail. These five questions still favour symmetry. The strongest safeguard is to attack a symmetry assumption before believing a negative answer. Exact algebra may cost more to check than to discover.

## Changelog
- Retain weighing matrices with independent public certificate checks. Retire deletion-code record chasing, both comparator-network lists and maximum determinants. Retire the Legendre-pair track after repeated restricted searches.
- Replace reverse-and-add and historical numeral prediction with finite constructions. Add pentagonal geometries, quantum Latin squares, an antipodal cycle and a geometric wildcard.
- Replace repeated neighbourhood searches with independent reconstruction and deliberate symmetry breaking.

## Method cards used
evaluator-first, backwards, obstruction-first, drop-assumption, same-object, smaller-first
