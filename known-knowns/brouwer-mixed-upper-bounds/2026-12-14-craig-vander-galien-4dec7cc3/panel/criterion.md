# Criterion review of N(6,8,3)

context: fresh Codex subagent (CRITERION)

confirmed_scope: For unrestricted codes of length 14 with 6 binary coordinates and 8 ternary coordinates and minimum Hamming distance at least 3, the maximum size satisfies N(6,8,3) ≤ 17453.

The full charter criterion applies to the unrestricted mixed maximum defined by Brouwer. Both coordinate counts are positive. The separate construction problem and its lower bounds do not enter this decision.

The supplied Brouwer table extract gives [15552, 17485]. The proposed upper endpoint improves that table entry by 32.

## Universal exclusion

I reconstructed 55 weighted rows on 58 ordered pair classes. For each shell row I squared the split Krawtchouk transform and inverted it to obtain the center correlation. I summed over splits and divided by the positive common divisor. Integrality of each center sum justifies the consecutive-root inequality regardless of code structure. The off-diagonal pair counts divided by the code size sum to 17453.

At size 17454 the integer contradiction margin is `56354576996846207979545742221015462296762187776`, equal to the stored value. Every larger code would contain a subset of size 17454 at the required distance. This argument assumes neither linearity nor symmetry of the code. It gives no construction at size 17453.

## Checks against weaker explanations

The same weights gave negative margins at size 17453 and at size three. Three constant ternary words with any binary positions fixed have mutual distance 8. At size 17454 I used integer simplex pivots to find a rational pair distribution with common denominator 134365080960 satisfying all character and projection rows. Those rows alone cannot exclude this size.

I propagated the other endpoints through length 16 using shortening, puncturing, alphabet changes, monotonicity and binary parity extension. I also tested Plotkin and anticode bounds using free coordinates times a Hamming ball. The best bound obtained without this cell’s own table value or certificate was 18250 by transfer from N-7-7-3. This comparison covers the supplied material. Live-table verification and literature priority require separate checks.

pass: true
