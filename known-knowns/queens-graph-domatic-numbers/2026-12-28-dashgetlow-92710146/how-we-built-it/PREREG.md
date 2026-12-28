# Ordinary Q13 · frozen 2026-12-28T13:48:00.691016+00:00

id: queens-graph-domatic-numbers

Manual exception, ordinary Q13 only. Pinned bank text follows.

Success means settling or narrowing one of the six intervals still open in Table 1 of Lauri's Corrigendum, Discrete Math. Lett. 18 (2026) 34-35 (https://doi.org/10.47443/dml.2026.195): dom(Q_11) in {18,19,20}, dom(Q_12) in {20,21}, idom(Q_12) in {18,19,20}, tdom(Q_10) in {15,16}, tdom(Q_11) in {16,17}, tdom(Q_12) in {18,19,20}. The interval must still be open in any later erratum or paper found by a search and in the live OEIS entries (A292192 and related), all re-fetched immediately before claiming. A raised lower bound requires an explicit partition of all n^2 squares into k classes, each class dominating (resp. independent dominating, total dominating) Q_n, with k above the current lower bound. A lowered upper bound requires a CNF encoding of 'a partition into k classes exists' that a solver reports UNSAT, with a DRAT/LRAT proof checked by drat-trim or cake_lpr, and the encoding cross-checked by finding the known (k-1)-partitions as SAT. Determining dom(Q_11) or dom(Q_12) exactly also extends A292192.

p1 Any single raised lower bound (an explicit partition beating the Corrigendum's lower bound for one of the 6 open (invariant, n) pairs).
p2 A DRAT-certified upper bound improvement for one of the open pairs, with two independently written encodings agreeing.
p3 Exact values for n = 13 for any of the three invariants, with a constructive lower bound and a certified upper bound, if not already published.

For a partition: check it covers each square exactly once; for each class, check every square is in the class or shares a row, column or diagonal with a class member (for tdom, every square including members must be attacked by a different member; for idom, no two members attack each other). For an upper bound: rerun the CNF through CaDiCaL/kissat with proof output and check with drat-trim; separately regenerate the CNF from an independent script and compare satisfiability on k-1.

null_test: not needed because the evidence is a deterministic explicit grid and a mathematical exclusion with exhaustively checked finite certificates. No claim about performance or chance.

Score = number k of nonempty labels in a 13 by 13 grid of exactly 169 cells, with exactly zero missing closed-neighbourhood label incidences. Allow attacks within teams, repeated lines and self, no blocking or wrapping. Recheck the specified prior 21 grid only as an ordinary baseline. Two independent implementations, from rays and coordinate equalities, agree on positive, negative and malformed controls and the witness. Strict progress above 21 or a stronger rigorous upper. Exact threshold k attained and k+1 excluded, since merging preserves coverage. p3 only with publication condition, never claim priority from absence.

Enumerate through seven via two independent complete methods, test minimum 7 and compare labelled lists. Conditional on 7, k<=24 and at least 8k-169 sevens. Bound disjoint packs exactly by weights, transversal or exhaustive compatibility, test residual profiles as needed. Try orbit packing for a construction then remove restrictions and repair as needed. No restriction on upper side. Generate independent partition CNFs with proved redundant consequences or checked complete reductions, require matching k SAT controls and named solver UNSAT with drat-trim verification for k+1. Check proofs and translations against enumeration. No inference from capped or symmetry-only failures.

Immediate stop of exploration on independently checked matching construction and sound exclusion. Only necessary certification, status, recording and scan thereafter. No interval replays. New PAUSE stops work. Earlier of monotonic and UTC limits in override.json, 18:34:46 UTC research cutoff and finish by 19:40:46 UTC including scan. Serial low-priority jobs with PID logging, RSS guard 1 GiB, 3800 MiB disk threshold. No panel or outgoing actions.
