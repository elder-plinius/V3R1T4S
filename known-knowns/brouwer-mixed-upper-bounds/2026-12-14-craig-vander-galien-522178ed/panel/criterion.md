# Criterion review of N(7,7,5)

context: fresh Codex subagent (CRITERION)

confirmed_scope: For unrestricted codes of length 14 with 7 binary coordinates and 7 ternary coordinates and minimum Hamming distance at least 5, the maximum size satisfies N(7,7,5) ≤ 1046.

The full charter criterion applies to the unrestricted mixed maximum defined by Brouwer. Both coordinate counts are positive. The separate construction problem and its lower bounds do not enter this decision.

The supplied Brouwer table extract gives [648, 1047]. The proposed upper endpoint improves that table entry by 1.

## Universal exclusion

I reconstructed 18428 weighted terms on 4929 triple classes. I enumerated ordered orientations before combining types related by a common permutation of the three words. I checked the fiber caps by counting symbol slots, balancing occupancies and shortening, and expanded the square kernels by counting disjoint matchings. Signed multipliers occur only on equalities. The non-diagonal representatives count disjoint subsets of the ordered triples outside the full diagonal.

At size 1047 the integer contradiction margin is `52499176970864173960888208743332606448325568219981105070080`, equal to the stored value. Every larger code would contain a subset of size 1047 at the required distance. This argument assumes neither linearity nor symmetry of the code. It gives no construction at size 1046.

## Checks against weaker explanations

The same weights gave negative margins at size 1046 and at size three. Three constant ternary words with any binary positions fixed have mutual distance 7. At size 1047 I used integer simplex pivots to find a rational pair distribution with common denominator 195199932672 satisfying all character and projection rows. Those rows alone cannot exclude this size.

I propagated the other endpoints through length 16 using shortening, puncturing, alphabet changes, monotonicity and binary parity extension. I also tested Plotkin and anticode bounds using free coordinates times a Hamming ball. The best bound obtained without this cell’s own table value or certificate was 1124 by transfer from N-6-7-5. This comparison covers the supplied material. Live-table verification and literature priority require separate checks.

pass: true
