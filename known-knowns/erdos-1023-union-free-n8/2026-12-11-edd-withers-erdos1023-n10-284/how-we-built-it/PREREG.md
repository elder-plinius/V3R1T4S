# Pre-Registration — erdos-1023-union-free-n8
Frozen UTC: 2026-12-11T03:19:00Z

## Criterion (verbatim from repo/bank/targets.json)
Success means an explicit list of at least 80 distinct nonempty subsets of {1..8} (direction: max, strictly above 79) such that no member S equals the union of the other members contained in S. The verifier checks this for every S, which covers unions of any number of other members. The size must exceed every value in the live https://oeis.org/A347025 entry, its comments, links and history, re-fetched immediately before claiming, and any value found in a fresh literature check. More than 89 sets contradicts Loo's bound and means a bug.

Partial wins:
- p1: An explicit union-free family (same check) of at least 145 subsets of {1..9} or at least 271 subsets of {1..10}, beating Schoenfield's construction values 144 and 270.
- p2: A certified upper bound a(8) <= 88 or lower, i.e. an LRAT-checked UNSAT proof (or VIPR certificate) that no union-free family of size 89 on {1..8} exists, on a CNF/ILP the skeptic regenerates from the published encoding.
- p3: The exact value of a(8) (including the case a(8) = 79): an explicit family of that size plus an optimality certificate of the p2 standard.

## Working thresholds (including open PR #1047 bar)
- Full win (novel): explicit union-free family on `{1..8}` of size **>= 81** (strictly beats both OEIS A347025's 79 and open PR #1047's 80; must be <= 89 by Loo's bound).
- Partial win p1 (novel): explicit union-free family on `{1..9}` of size **>= 145** (strictly beats Schoenfield's 144; must be <= `1 + 2*89 = 179` by Loo's bound) OR on `{1..10}` of size **>= 271** (strictly beats Schoenfield's 270).
- Partial win p2: LRAT-checked UNSAT proof or VIPR certificate for `a(8) <= 88`.

## Exact deterministic verifier
Standalone Python script `checker.py` checking:
1. Every member $S$ is a nonempty subset of $\{1, \dots, n\}$ (bitmask in $1 \dots 2^n - 1$).
2. All members are distinct.
3. For every $S \in \mathcal{F}$, `union(T for T in F if T != S and (T & S) == T) != S`.
4. Calibration controls: must PASS known valid families for $n=3$ (size 4), $n=4$ (size 7), and FAIL known invalid families (empty set included, duplicate set, union of 2 subsets, union of 3 subsets).

## Null test
null_test: not needed because every candidate claim is an explicit finite combinatorial family (or exact proof certificate) verified by a deterministic exact checker against the live OEIS A347025 and open-PR bounds.

## Status & panel rules
This unattended run cannot spawn fresh-context skeptic panels. Any surviving claim is labelled `PROMISING` (single-context, unpanelled), never `CONFIRMED_*`, and never placed in `outbox/`. Panel scheduling is requested under "Needs you" in `REPORT.md`.
