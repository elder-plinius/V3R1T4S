# Criterion review of N(8,5,3)

context: fresh Codex subagent (CRITERION)

confirmed_scope: For unrestricted codes of length 13 with 8 binary coordinates and 5 ternary coordinates and minimum Hamming distance at least 3, the maximum size satisfies N(8,5,3) ≤ 3082.

The full charter criterion applies to the unrestricted mixed maximum defined by Brouwer. Both coordinate counts are positive. The separate construction problem and its lower bounds do not enter this decision.

The supplied Brouwer table extract gives [2560, 3087]. The proposed upper endpoint improves that table entry by 5.

## Universal exclusion

I reconstructed 46 weighted rows on 49 ordered pair classes. For each shell row I squared the split Krawtchouk transform and inverted it to obtain the center correlation. I summed over splits and divided by the positive common divisor. Integrality of each center sum justifies the consecutive-root inequality regardless of code structure. The off-diagonal pair counts divided by the code size sum to 3082.

At size 3083 the integer contradiction margin is `28917180557701519994931437202013307053434470400`, equal to the stored value. Every larger code would contain a subset of size 3083 at the required distance. This argument assumes neither linearity nor symmetry of the code. It gives no construction at size 3082.

## Checks against weaker explanations

The same weights gave negative margins at size 3082 and at size three. Three constant ternary words with any binary positions fixed have mutual distance 5. At size 3083 I used integer simplex pivots to find a rational pair distribution with common denominator 71920224 satisfying all character and projection rows. Those rows alone cannot exclude this size.

I propagated the other endpoints through length 16 using shortening, puncturing, alphabet changes, monotonicity and binary parity extension. I also tested Plotkin and anticode bounds using free coordinates times a Hamming ball. The best bound obtained without this cell’s own table value or certificate was 3274 from elementary inequalities. This comparison covers the supplied material. Live-table verification and literature priority require separate checks.

pass: true
