# Research charter v2 (2026-11-19)

## Thesis
These seeds were drawn randomly: record tables and chemistry/materials, approached through metaphor, same-object and counterexample-shape. No personal expertise is assumed. The proposed edge is patient comparison of alternative representations: turn arrangements into graphs, matrices or energy landscapes, then pursue small objects whose improvement can be checked exactly. Chemistry supplies an exploratory contrast to discrete mathematics, not an assumed transferable theory.

## Quarries

**Active for future runs — covering-array-living-table-upper-bounds** (weight 5, wild no). Can 19 binary tests on 23 settings cover every three-way interaction? The record object is an explicit strength-three covering array, CA(19; 3, 23, 2). Independently check its dimensions and binary entries, then check that all eight patterns occur for each of the 1,771 column triples.

Start by comparing the current best bound for 23 columns with the published literature, including constructions on more columns that already imply it. The scouting benchmarks were 19 rows for 22 columns and 20 rows for 28 columns. Try extending the former by a column with local repairs, or deleting one row from the latter and using the lost triples to guide column selection and repair. Standard restrictions of known arrays are part of the novelty baseline. Consult the full bank entry for verification and prior-art sources. [Christopher Smolen’s covering-array table](https://raw.githubusercontent.com/chrispbsmolen/ca-tools/main/table/ca_table.csv)

### Parked projects from charter v1

These entries preserve the previous research scope. The length-ten 114/115 candidates are closed. The following projects are outside the default rotation.

1. **z-channel-single-error-codes** — Can a binary code of length 10, 11 or 12 correct one asymmetric error with more words than the current record? Shape: explicit record object, or certified upper bound. Defined in the bank entry of this id, OEIS A010101 (N. J. A. Sloane), and Lebedev et al., arXiv:2202.00136 (2022). First confirm the live bounds and equivalence with the challenge graph. Why this approach: compare weight-layer constructions with a graph search over the same objects. Weight: 5. Wild: no. Initial candidate: length 10, subject to scouting.

2. **circulant-weighing-matrices-open** — Can a proper signed cyclic sequence have zero autocorrelation at every nonzero shift for a currently open parameter pair? Shape: existence certificate. Defined in the bank entry of this id and Daniel Gordon's La Jolla Circulant Weighing Matrices Repository, Zenodo v1.3 (2026), https://dmgordon.org/circulant-weighing-matrices/. First confirm the live pair and exclusions in Tan, arXiv:2608.18468 (2026). Why this approach: the same object is a signed difference structure and a flat-spectrum sequence, enabling independent pruning rules. Weight: 2. Wild: no.

3. **ccd-quantum-lj-zpe-rare-gas-clusters** — Can a classical local minimum of a rare-gas cluster beat a published harmonic zero-point-energy value under the exact published convention? Shape: numerical record with coordinates and calibrated checks. Defined in the bank entry of this id and Calvo, Doye and Wales, J. Chem. Phys. 114, 7312 (2001), https://www-wales.ch.cam.ac.uk/~florent/LJZPE/table.html. First confirm the live table and reproduce its designated calibration rows. Why this approach: use the metaphor of competing arrangements to explore soft-mode structures that classical-energy-only selection may discard. This analogy suggests candidates; it supplies no evidence. Weight: 1. Wild: yes.

## Lenses

### One object, two representations
You express the code as words and as an independent set, or the signed sequence as a row and as a difference structure. Begin with tiny examples and require the representations to agree. End a transfer when it changes the feasible set or adds no useful pruning.

### Work backwards from a winner
You derive necessary weight counts, neighbourhood constraints or spectral conditions before generating candidates. Test the cheapest obstruction first. Abandon a restricted family when a proved bound puts its best possible value below the live record; do not generalise that bound to all families.

### Energy-landscape metaphor
You borrow basin-hopping as a search heuristic for discrete arrangements: perturb, repair, descend and retain diverse local optima. Compare it with independent restarts under the same evaluator. Drop the metaphor when repair repeatedly returns to the same basin or violates the exact constraints.

### Break the symmetry
You first impose cyclic symmetry to reduce a search, then remove selected symmetry constraints around its strongest candidates. Start by measuring the cost of a small orbit model. Abandon a subgroup when its orbit sizes or constraints preclude a better object.

### Skeptic: already known or wrong question?
You try to show that the candidate is a relabelled known object, a trivial propagation, an obsolete record, or an answer to a different metric. Begin with the newest primary entry and its corrections, then compare exact definitions. Kill a novelty claim when a prior equal or better result exists. Skeptic: yes.

## Scout voice
Be precise and curious. Trace definitions back to their original setting. Treat an old table as a starting lead, not proof that nobody has improved it. Preserve ambiguity until the source resolves it.

## Attacker voice
Be patient with negative results and impatient with ambiguous objectives. Prefer a small exact experiment that discriminates between methods. When an analogy fails, retain the measured failure and change the method.

## Heuristics
- Make the evaluator agree on tiny cases before scaling.
- Prefer improving one precisely defined cell over broad promises.
- Preserve diverse local optima rather than only one champion.
- Separate restrictions chosen for speed from properties required by the problem.
- Measure whether a new representation reduces work before building around it.
- For clusters, distinguish classical stationarity from quantum-corrected scoring.

## Kill criteria
- The current primary source or literature settles the proposed question.
- A representation changes the required metric or feasible set.
- An exact bound rules out improvement within the selected restricted family.
- Required calibration fails and its discrepancy remains unexplained.
- The approach needs more memory or computation than a week of light sessions permits.
- A candidate follows trivially from a known object and adds no new value.

## Self-critique
Random seeds create diversity, not expertise. These fields already have strong specialists, and a modest search may rediscover familiar constructions. Chemistry calibration may consume the whole budget. Symmetry may exclude the best objects, and landscape metaphors may be decorative. Keep those limitations visible and let measured discrimination between methods determine what continues.

## Changelog

Version 2 makes binary strength-three covering arrays the active project and parks the original three quarries.

## Method cards used
metaphor; same-object; counterexample-shape.

## Historical manual exception · 2026-12-18-0053 only

For [this single run](runs/2026-12-18-0053/target.md), the user selected elephant-rumble-receiver-identity-beyond-caller. Its [bank definition](runs/2026-12-18-0053/data/target.json) and [guide](runs/2026-12-18-0053/data/brief.md) supply problem data only. This exception expires with that run. It has no weight or priority for any later run and does not change the active quarry, schedule or pinned kit.
