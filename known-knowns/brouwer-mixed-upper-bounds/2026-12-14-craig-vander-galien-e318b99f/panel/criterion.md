# Criterion review of N(5,7,3)

context: fresh Codex subagent (CRITERION)

confirmed_scope: For unrestricted codes of length 12 with 5 binary coordinates and 7 ternary coordinates and minimum Hamming distance at least 3, the maximum size satisfies N(5,7,3) ≤ 3246.

The full charter criterion applies to the unrestricted mixed maximum defined by Brouwer. Both coordinate counts are positive. The separate construction problem and its lower bounds do not enter this decision.

The supplied Brouwer table extract gives [2592, 3259]. The proposed upper endpoint improves that table entry by 13.

## Universal exclusion

I reconstructed 41 weighted rows on 43 ordered pair classes. For each shell row I squared the split Krawtchouk transform and inverted it to obtain the center correlation. I summed over splits and divided by the positive common divisor. Integrality of each center sum justifies the consecutive-root inequality regardless of code structure. The off-diagonal pair counts divided by the code size sum to 3246.

At size 3247 the integer contradiction margin is `338525642855645921753796171484650712707645833216`, equal to the stored value. Every larger code would contain a subset of size 3247 at the required distance. This argument assumes neither linearity nor symmetry of the code. It gives no construction at size 3246.

## Checks against weaker explanations

The same weights gave negative margins at size 3246 and at size three. Three constant ternary words with any binary positions fixed have mutual distance 7. At size 3247 I used integer simplex pivots to find a rational pair distribution with common denominator 56809512 satisfying all character and projection rows. Those rows alone cannot exclude this size.

I propagated the other endpoints through length 16 using shortening, puncturing, alphabet changes, monotonicity and binary parity extension. I also tested Plotkin and anticode bounds using free coordinates times a Hamming ball. The best bound obtained without this cell’s own table value or certificate was 3480 by transfer from N-6-6-3. This comparison covers the supplied material. Live-table verification and literature priority require separate checks.

pass: true
