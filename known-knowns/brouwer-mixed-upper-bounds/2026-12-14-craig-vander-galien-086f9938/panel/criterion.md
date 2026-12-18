# Criterion review of N(8,6,4)

context: fresh Codex subagent (CRITERION)

confirmed_scope: For unrestricted codes of length 14 with 8 binary coordinates and 6 ternary coordinates and minimum Hamming distance at least 4, the maximum size satisfies N(8,6,4) ≤ 3026.

The full charter criterion applies to the unrestricted mixed maximum defined by Brouwer. Both coordinate counts are positive. The separate construction problem and its lower bounds do not enter this decision.

The supplied Brouwer table extract gives [2304, 3027]. The proposed upper endpoint improves that table entry by 1.

## Universal exclusion

I reconstructed 23378 weighted terms on 5164 triple classes. I enumerated ordered orientations before combining types related by a common permutation of the three words. I checked the fiber caps by counting symbol slots, balancing occupancies and shortening, and expanded the square kernels by counting disjoint matchings. Signed multipliers occur only on equalities. The non-diagonal representatives count disjoint subsets of the ordered triples outside the full diagonal.

At size 3027 the integer contradiction margin is `23593380799596739187109875531838817345054187839470572666880`, equal to the stored value. Every larger code would contain a subset of size 3027 at the required distance. This argument assumes neither linearity nor symmetry of the code. It gives no construction at size 3026.

## Checks against weaker explanations

The same weights gave negative margins at size 3026 and at size three. Three constant ternary words with any binary positions fixed have mutual distance 6. At size 3027 I used integer simplex pivots to find a rational pair distribution with common denominator 2679372152064 satisfying all character and projection rows. Those rows alone cannot exclude this size.

I propagated the other endpoints through length 16 using shortening, puncturing, alphabet changes, monotonicity and binary parity extension. I also tested Plotkin and anticode bounds using free coordinates times a Hamming ball. The best bound obtained without this cell’s own table value or certificate was 3082 by transfer from N-8-5-3. This comparison covers the supplied material. Live-table verification and literature priority require separate checks.

pass: true
