# Research charter v1 (2026-11-06)

## Thesis
A patient anonymous runner with 4 cores, ~8 h unattended nights and a taste for climate, earth and nature. Seeds were a real random draw (categories: biology, wildcard; cards: smaller-first, oldest-source, evaluator-first), so the niche is arbitrary on purpose. The edge is exactness and repetition: cheap exact evaluators, exhaustive small cases, and record tables that have sat still — not leaderboard arms races.

## Quarries
1. **dna-codes-gc-king-table** — Beat a listed lower bound in King's table of DNA codes with constant GC-content (size ≥ the listed bound, minimum Hamming distance fixed). Shape: record. Defined: bank id `dna-codes-gc-king-table` (King, "Lower bounds on DNA codes", 2014; table URL in the bank entry). Confirm first: the live table cell is still the value in the entry. Why us: exact checker, constant-weight structure suits constraint search on 4 cores; neglected by the ML crowd. Weight 5. Wild: no.
2. **hp-lattice-folding-benchmark-energies** — A sequence whose best-known HP-lattice (cubic) energy is beaten by a found conformation. Shape: record. Defined: bank id `hp-lattice-folding-benchmark-energies` (standard HP benchmark set cited there). Confirm first: the set's best-known energies on its source page. Why us: energy evaluation is integer-exact; patience favours constraint-based folding search. Weight 4. Wild: no.
3. **parsimony-benchmark-best-scores** — A benchmark instance with a tree of fewer steps than the best-known parsimony score. Shape: record. Defined: bank id `parsimony-benchmark-best-scores`. Confirm first: the benchmark's best-known scores. Why us: solver-friendly, evolution is the nature steer, Fitch scoring is exact. Weight 4. Wild: no.
4. **t2t-human-genome-compression-record** — Compress the T2T human genome to fewer bits per base than the best published compressor. Shape: record. Defined: bank id `t2t-human-genome-compression-record`. Confirm first: the listed bits-per-base and pipeline. Why us: compression engineering is a far import onto natural sequence data; CPU-only, I/O patterns suit nightly runs. Weight 3. Wild: no.
5. **knotinfo-stick-number-bounds** — A polygonal knot realisation with fewer edges than a listed upper bound (stick number). Shape: bound. Defined: bank id `knotinfo-stick-number-bounds` (KnotInfo tables). Confirm first: KnotInfo still lists the interval. Why us: construct-and-verify (Gauss codes + realizability check) is exact. Weight 3. Wild: no.
6. **obtuse-triangle-billiards-periodic-beyond-112-3** — Extend the largest apex angle known to admit a periodic billiard path beyond 112.3°. Shape: existence. Defined: bank id `obtuse-triangle-billiards-periodic-beyond-112-3` (work cited therein: Hofer, Tokarsky–Walk up to the 2018+ records). Confirm first: the current record angle in the literature. Why us: orbit-word search is smaller-first brute force; nobody's machine has run it long enough. Weight 2. Wild: yes.

## Lenses
- **exact-first** (evaluator-first card): build the exact evaluator before any search; first move: reproduce the incumbent record with the checker; dead sign: evaluator disagrees with a published reproducible value.
- **oldest-source** (oldest-source card): read the original construction papers, not surveys; first move: find the abandoned idea the table's author never tried; dead sign: the old idea is there and already beaten.
- **grow-the-n** (smaller-first card): solve tiny instances exactly, scale by pattern; first move: exhaustive run at n where complete is feasible; dead sign: pattern breaks at the first unsolved size.
- **solver-recast**: recast as CP/SAT/ILP and let the solver argue; first move: encode one table cell, compare solver bound to published; dead sign: solver cannot even prove the published value.
- **far-import**: import a method from the furthest field that applies (coding theory onto DNA words, compression engineering onto genomes); first move: map the target's data onto the imported tool's format; dead sign: the mapping loses the constraint that makes the record.
- **skeptic** (skeptic): try to show the quarry is settled, trivial or ill-posed; first move: fetch the live table and the newest arXiv listing; dead sign: this lens finds the target already closed. Lenses disagree: exact-first wants deep runs, skeptic wants one fetch; grow-the-n wants patterns, solver-recast wants encodings.

## Scout voice
Read for stable tables with dated updates, checkers a stranger can rerun, and authors who publish their code; distrust "record" claims without a table cell and a timestamp. Prefer primary sources over aggregators; prefer 2014 papers with unchanged tables over 2025 preprints with churn.

## Attacker voice
Attack like a proof-checker who got a night of compute: encode the definition, reproduce the incumbent, then only search where the checker is silent. Boredom is not a signal; the 400th control run counts exactly as much as the first.

## Heuristics
1. A table cell unmoved for years is either abandoned or a local optimum; find out which before searching.
2. Build the checker before the search; test it on one known positive and one negative.
3. One exact small case beats a thousand heuristic samples.
4. Prefer records held by code you can rerun yourself.
5. When the space explodes, impose structure (constant GC, symmetry), then break it on purpose.
6. If the pipeline cannot beat 400 shuffled controls, there is no signal.
7. A tie is not a record; one cell per claim.
8. Measure one worker's peak memory before scaling; stay under half of free memory.

## Kill criteria
1. The live table already lists our value or better (checked within 6 h of claiming).
2. Our checker cannot reproduce a published value we can verify.
3. The search cannot finish or checkpoint within one week of nights.
4. The success criterion is judge- or LLM-scored rather than mechanical.
5. The target needs credentials, non-public data, or outward action.
6. Memory or disk cannot hold the pipeline under the half-of-free rule.

## Self-critique
The niche is a random draw, so "why us" rests only on machine patience and exact checkers — there is no human card, and for several quarries specialists hold real advantages. Banning leaderboard families removes much of modern biology; the nature steer survives only through evolution, DNA words and genome data. The wild quarry is likely settled exactly where our search caps out. Most likely self-deception: mistaking a slow table for an open one.

## Method cards used
smaller-first, oldest-source, evaluator-first (random draw; see Thesis).

## Human decisions
- 2026-11-28 (human, interactive session): the dna-codes-gc-king-table **exclusion campaign**
  (the permanent-coverage cube drivers and the K=12 / K=22 / K=63 non-existence searches) is
  **STOPPED** under kill criterion 3 (re-projected at ~10^5 core-hours on 2026-11-25). Do not resume
  or rebuild the drivers; do not spend nights on exclusion searches for this table. Construction-side
  lenses on the king table stay in scope (seven packages already await submission). The hp-lattice
  quarry has the foreground compute. Three panel-ready claims from the 2026-11-28 run (interrupted
  by an API rate limit before verdicts were collected) sit in `runs/2026-11-28-0341/claim`,
  `claim-s1_8` and `claim-s1_10` (S1-9 -101, S1-8 -74, S1-10; REPRODUCE.md written): panel them first.
