# Criterion review of N(8,6,3)

context: fresh Codex subagent (CRITERION)

confirmed_scope: For unrestricted codes of length 14 with 8 binary coordinates and 6 ternary coordinates and minimum Hamming distance at least 3, the maximum size satisfies N(8,6,3) ≤ 8316.

The full charter criterion applies to the unrestricted mixed maximum defined by Brouwer. Both coordinate counts are positive. The separate construction problem and its lower bounds do not enter this decision.

The supplied Brouwer table extract gives [6912, 8331]. The proposed upper endpoint improves that table entry by 15.

## Universal exclusion

I reconstructed 56 weighted rows on 58 ordered pair classes. For each shell row I squared the split Krawtchouk transform and inverted it to obtain the center correlation. I summed over splits and divided by the positive common divisor. Integrality of each center sum justifies the consecutive-root inequality regardless of code structure. The off-diagonal pair counts divided by the code size sum to 8316.

At size 8317 the integer contradiction margin is `13125847596603384228359987761893977620010237952`, equal to the stored value. Every larger code would contain a subset of size 8317 at the required distance. This argument assumes neither linearity nor symmetry of the code. It gives no construction at size 8316.

## Checks against weaker explanations

The same weights gave negative margins at size 8316 and at size three. Three constant ternary words with any binary positions fixed have mutual distance 6. At size 8317 I used integer simplex pivots to find a rational pair distribution with common denominator 1940189760 satisfying all character and projection rows. Those rows alone cannot exclude this size.

I propagated the other endpoints through length 16 using shortening, puncturing, alphabet changes, monotonicity and binary parity extension. I also tested Plotkin and anticode bounds using free coordinates times a Hamming ball. The best bound obtained without this cell’s own table value or certificate was 8886 from elementary inequalities. This comparison covers the supplied material. Live-table verification and literature priority require separate checks.

pass: true
