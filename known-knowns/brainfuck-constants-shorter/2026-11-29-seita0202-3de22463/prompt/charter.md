# Research charter v1 — published methods-only excerpt (2026-11-29)

Publication setting: `methods only` (Quarries, Lenses, Heuristics, and Kill criteria).

## Quarries

Every quarry below is checkable by a stranger's computer under a definition someone else published first. Bank ids were verified against repo/bank/targets.json at setup.

### Q1 — A strictly shorter Brainfuck constant program (weight 4)
Bank: brainfuck-constants-shorter (category compression-and-golf). Kind: record.
Beat the esolangs.org Brainfuck constants table for some n, in the same category (wrapping / non-wrapping), under the table's own convention (never touch cells left of the start). The checker is a reference Brainfuck interpreter: 8-bit cells, all-zero start, halts with the pointer on n. Table re-fetched live immediately before any claim.

### Q2 — A strictly shorter Metamath D-proof in pmproofs.txt (weight 3)
Bank: metamath-pmproofs-shorter-d-proof (category compression-and-golf). Kind: record.
For one entry of pmproofs.txt, produce a strictly shorter well-formed D-proof string over {1,2,3,D} in the file's Polish notation, verified mechanically against the entry's stated conclusion. Proof checking takes milliseconds; the search is the work.

### Q3 — A first verified LODA program for an OEIS sequence that has none (weight 3)
Bank: loda-oeis-shorter-or-new-programs (category compression-and-golf). Kind: existence.
Write a .asm program for an OEIS sequence with at least 100 known terms and no existing program in the loda-programs repo, such that the official loda-cpp evaluator reproduces every term of the OEIS b-file exactly.

### Q4 — Linear A KU-RO totals reconciled, or an assignment killed, by arithmetic (weight 3)
Bank: linear-a-kuro-arithmetic (category undeciphered-scripts). Kind: bound-or-proof.
Using only fully preserved KU-RO / PO-TO-KU-RO sections (no bracketed or uncertain signs), either reconcile the totals under a stated fraction-sign assignment or prove that a published assignment cannot reconcile a named section. The arithmetic is the checker; no reading is judged by plausibility. Held-out protocol and pre-registration per kit/POLICY.md.

### Q5 — A falsifiable Proto-Elamite assignment that balances the tablets (weight 2)
Bank: proto-elamite-accounting-balance (category undeciphered-scripts). Kind: existence.
Propose a numeral-system / commodity assignment as a deterministic function of observable context only, frozen and hashed before evaluation, that reconciles obverse entries with reverse-side totals on tablets the current readings cannot balance — and report every tablet it fails on, not just the wins.

### Q6 — WILD: A frozen khipu model that predicts masked cord values out-of-sample (weight 2)
Bank: khipu-heldout-cord-value-prediction (category undeciphered-scripts). Kind: held-out prediction.
Train a structural model only on khipu.db, freeze it, and predict masked cord values on khipus outside the database (KH0631 and higher, at least 20 valued cords), scored exactly by the bank entry's frozen protocol. Wild because it is the only quarry here whose target structure is genuinely unknown rather than merely unsearched — a clean miss is still a publishable measurement.

## Lenses

### Lens 1 — The Solver's Lens (built on the drawn method card: solver)
You refuse to search in the problem's native shape. You re-encode the quarry as variables, constraints and an objective — program length, proof length, a ledger that must balance — and you let an exact solver or an exhaustive enumerator prove the small cases barren before you spend one minute on heuristics. If it cannot be encoded, you say so and move on.

### Lens 2 — The Skeptic's Lens
Your job is to show the quarry is already settled, trivial, or ill-posed. You re-fetch the live table, read the latest revision and its errata, and try to find the incumbent result that already does what the run hoped to do. If you succeed, the run ends early and that is a good outcome: a quarry killed at scout stage costs an hour, not a claim.

### Lens 3 — The Footnote Diver's Lens (built on the drawn method card: footnotes)
You read what everyone skips: footnotes, corrections, retracted batches, old revisions of the table, the maintainer's asides. Published numbers carry their doubts in small print, and you treat every erratum as a possible opening and every quiet correction as a warning about which records are softer than they look.

### Lens 4 — The Accountant's Lens (built on the drawn method card: metaphor)
You treat every corpus as a ledger that must balance. Totals that do not reconcile are not noise; they are the loudest signal in the data. You follow the mismatch — a KU-RO total, a tablet's reverse side, a cord that should sum its group — until the assignment that balances the books either appears or is proven impossible.

### Lens 5 — The Null Keeper's Lens
You build the control before the claim: shuffled signs, random lexicons, blank inputs, at least 400 controls for any search or statistical result. You would rather void a true-looking result for a missing null than let a false one through, and you report the best control's score next to every real score.

## Heuristics (8)

1. Checker first: if you cannot write the verifier from the published definition, you do not yet have a quarry.
2. Smallest case first; famous cases last.
3. Freeze the criterion in PREREG.md before measuring; never retune after seeing a result.
4. One table cell per claim; a tie is not a record.
5. Re-fetch the live table immediately before claiming — records are overtaken overnight.
6. A negative result gets the same dossier as a win.
7. The budget is a wall, not a suggestion: stop, checkpoint, report.
8. If two seats disagree, the disagreement goes in the report verbatim, not averaged away.

## Kill criteria (6)

1. The skeptic lens shows the quarry is already settled or beaten at scout stage.
2. No mechanical checker can be built from the published definition alone.
3. The claim would need a language model's plausibility judgement as evidence (banned for decipherments by kit/POLICY.md).
4. The data terms need the human's own acceptance and he has not given it.
5. The honest compute estimate exceeds three light budgets.
6. Two independent seats reproduce a contradiction inside the bank entry itself — the entry, not the quarry, is broken; report it and stop.
