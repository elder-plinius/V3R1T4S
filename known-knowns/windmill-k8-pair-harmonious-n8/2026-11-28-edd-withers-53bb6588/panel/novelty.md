# Consolidated Final Review — Role: NOVELTY

context: This review began in an independent, fresh reviewer session (role
NOVELTY) and later continued in that same reviewer session across successive
correction passes (verdict.md, then addendum.md, then primary-addendum.md).
This consolidation is written by that same continuing reviewer; it does not
claim each pass was a fresh/independent reviewer, and it does not assert
independence beyond the initial session start.

## Assigned criterion

Strictly NOVELTY of one finite case: is the specific result "the graph of two
copies of K8 sharing exactly one vertex admits no harmonious labelling"
already established in the published literature, or is it a newly resolved
finite case? Correctness of the computation (the enumeration/induction
completeness argument inside complement.cpp) and independent reproduction of
the build are separate review roles and are NOT re-established here.

## Exact finite scope

Graph K_8^(2): two copies of the complete graph K8 sharing exactly one common
vertex. 2n-1 = 15 vertices, n(n-1) = 56 edges. Claim: no injection of the 15
vertices into distinct residues mod 56 makes all 56 edge sums (sum of
endpoints mod 56) distinct. This is one finite instance of the Graham-Sloane
conjecture "K_n^(2) harmonious iff n = 4", not a proof of that conjecture.

## Actual evidence collected

1. Local execution (reproduced, not re-derived from scratch):
   clang++ -O2 -std=c++17 complement.cpp -o complement -> OK
   ./complement 4 -> FOUND, X=[2,3,4], Y=[1,9,11] (manually verified: all 12
     edge sums distinct, so a genuine harmonious labelling of K_4^(2)).
   ./complement 5 -> EXHAUSTIVE_NONE, 1460 blades, 0 complement pairs.
   ./complement 6 -> EXHAUSTIVE_NONE, 13608 blades, 0 complement pairs.
   ./complement 8 -> EXHAUSTIVE_NONE, 449472 blades, 0 complement pairs,
     3854265 nodes, 0.288 s (matches CLAIM.md figures 449472 / none).

2. Primary sources (retrieved):
   - Graham & Sloane, "On Additive Bases and Harmonious Graphs", SIAM J.
     Algebraic Discrete Methods 1 (1980) 382-404. Section 12, Theorem 20 read
     from the author's own copy https://neilsloane.com/doc/RLG/073.pdf:
     "K_n^(2) is harmonious if n=4 but is not harmonious if n is odd or n=6";
     proof "for odd n apply Theorem 11" (parity), "the computer eliminated
     n=6"; concluding "We conjecture that K_n^(2) is harmonious only when n is
     4." Definition: two copies of K_n sharing a node, 2n-1 nodes, n(n-1)
     edges.
   - Levine, "On a harmonious graph conjecture", Discrete Math. 46 (1983)
     99-101, DOI 10.1016/0012-365X(83)90277-7: if K_n^(2) harmonious then n is
     a sum of two squares; corollary n=6 (mod 8) => not harmonious.
   - Hsu, "Harmonious labelings of windmill graphs and related graphs",
     J. Graph Theory 6 (1982) 85-87: K_4^(m) harmonious for all m (n=4 only);
     its abstract's phrase "strongly harmonious for all t" uses a different,
     non-modular notion and does not bear on K_8^(2).
   - Liu, "Sums of squares and labels of graphs", Math. Practice Theory
     (1994) 25-29 (via Gallian [2279]): K_n^(2) not harmonious when n is not a
     sum of two squares (contrapositive of Levine's necessary condition).
   - Gallian, "A Dynamic Survey of Graph Labeling", Electron. J. Combin. DS6
     (version 6 Nov 2026): windmill K_n^(m) harmonious status still tabulated
     as "m=2, harmonious iff n=4" conjectural (open).

3. Recent web search surfaced Levine (1983) and recent windmill papers (all on
   other labelling notions: total prime, graceful, cordial) — none settling
   the modular harmonious status of K_8^(2).

## Why the specific case is open (specific exclusion check, not "family open")

n = 8 escapes every known theorem positively:
- GS Thm 20 kills only n odd (parity argument, inapplicable to even 8) and
  n = 6; 8 is even and != 6.
- Levine kills only n = 6 (mod 8) and (contrapositive) n not a sum of two
  squares; 8 = 0 (mod 8) and 8 = 2^2 + 2^2 is a sum of two squares.
- Liu kills only n not a sum of two squares; 8 is a sum of two squares.
- Hsu establishes only n = 4.
So n = 8 is the smallest even n >= 3 that is a sum of two squares, i.e. the
first even candidate the known results leave alive. It is a genuinely
unresolved instance of the conjecture, not merely a generic member of an open
family.

## Corrections recorded in this session

- Retracted the early objection that Hsu (1982) might contradict the claim:
  that was a misreading of Hsu's abstract; Hsu's modular-harmonious result is
  n = 4 only.
- Retracted the loose inference "open family => specific case novel"; replaced
  with the explicit no-known-theorem-covers-n=8 check above.
- Added Levine (1983) and the original Graham-Sloane Theorem 20 text, both
  missed in the first pass.

## Residual conditions / evidence boundaries

- Full texts of Hsu (1982), Levine (1983), and Liu (1994) were not fully read
  online (paywalled); their scope for Levine/Liu is taken from the Levine
  abstract/preview and the Gallian summary, which agree with each other.
- "Not located in the literature" is NOT a proof of global absence and no
  "first ever" claim is made: Graham-Sloane themselves computer-eliminated
  n=6 in 1980, so an unpublished/folklore check of the tiny n=8 case cannot be
  excluded. Only absence from the authoritative record is asserted.
- The novelty here is a finite computational corroboration of one point of a
  conjecture (finite calibration), NOT a mathematical proof of the conjecture
  and NOT a new technique; the conjecture already predicted n=8 non-harmonious.
- Whether complement.cpp's enumeration is complete/correct (its prefix bound
  and induction argument) and whether the build reproduces under strict
  schema/checker controls are separate review roles, deliberately not asserted
  here.

## Final verdict on novelty

The specific finite case K_8^(2) (15 vertices, 56 edges) is not established in
the published record; it is a specifically open instance (excluded by no known
theorem) of the Graham-Sloane conjecture, and the claim resolves precisely
that previously-unsettled instance. Subject to the boundaries above, novelty
of this finite case is supported.

pass: true
