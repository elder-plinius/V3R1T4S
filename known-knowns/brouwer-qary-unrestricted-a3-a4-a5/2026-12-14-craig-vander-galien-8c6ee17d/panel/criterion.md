# Criterion review of A3(13,6)

context: fresh Codex subagent (CRITERION)

confirmed_scope: For unrestricted ternary codes of length 13 and minimum Hamming distance at least 6, the maximum size satisfies A3(13,6) ≤ 1416.

This meets partial win p2, an exact rational LP upper-bound improvement for one cell. The supplied square kernels give fixed linear inequalities on triple counts. Their nonnegative combination is an LP certificate even though it uses more than two-point character inequalities. The full construction target and p1 remain outside this result.

The supplied Brouwer table extract gives [729, 1449]. The proposed upper endpoint improves that table entry by 33.

## Universal exclusion

I reconstructed 1024 weighted terms on 283 triple classes. I enumerated ordered orientations before combining types related by a common permutation of the three words. I checked the fiber caps by counting symbol slots, balancing occupancies and shortening, and expanded the square kernels by counting disjoint matchings. Signed multipliers occur only on equalities. The non-diagonal representatives count disjoint subsets of the ordered triples outside the full diagonal. I also checked the 55 center terms. A deletion leaves distance at least 5, so radius-two balls stay disjoint. I subtracted the covered centers with their exact multiplicities from the all-center correlations.

At size 1417 the integer contradiction margin is `46098900130473230132770024045990883851776763842325079130112`, equal to the stored value. Every larger code would contain a subset of size 1417 at the required distance. This argument assumes neither linearity nor symmetry of the code. It gives no construction at size 1416.

## Checks against weaker explanations

The same weights gave negative margins at size 1416 and at size three. Three constant ternary words with any binary positions fixed have mutual distance 13. At size 1417 I used integer simplex pivots to find a rational pair distribution with common denominator 556227 satisfying all character and projection rows. Those rows alone cannot exclude this size.

I propagated the other endpoints through length 16 using shortening, puncturing, alphabet changes, monotonicity and binary parity extension. I also tested Plotkin and anticode bounds using free coordinates times a Hamming ball. The best bound obtained without this cell’s own table value or certificate was 1838 from elementary inequalities. This comparison covers the supplied material. Live-table verification and literature priority require separate checks.

pass: true
