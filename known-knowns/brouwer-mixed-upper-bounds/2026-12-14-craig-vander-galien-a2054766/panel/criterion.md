# Criterion review of N(7,7,3)

context: fresh Codex subagent (CRITERION)

confirmed_scope: For unrestricted codes of length 14 with 7 binary coordinates and 7 ternary coordinates and minimum Hamming distance at least 3, the maximum size satisfies N(7,7,3) ≤ 12167.

The full charter criterion applies to the unrestricted mixed maximum defined by Brouwer. Both coordinate counts are positive. The separate construction problem and its lower bounds do not enter this decision.

The supplied Brouwer table extract gives [10368, 12171]. The proposed upper endpoint improves that table entry by 4.

## Universal exclusion

I reconstructed 56 weighted rows on 59 ordered pair classes. For each shell row I squared the split Krawtchouk transform and inverted it to obtain the center correlation. I summed over splits and divided by the positive common divisor. Integrality of each center sum justifies the consecutive-root inequality regardless of code structure. The off-diagonal pair counts divided by the code size sum to 12167.

At size 12168 the integer contradiction margin is `115731321870479256919003134781105185965570260992`, equal to the stored value. Every larger code would contain a subset of size 12168 at the required distance. This argument assumes neither linearity nor symmetry of the code. It gives no construction at size 12167.

## Checks against weaker explanations

The same weights gave negative margins at size 12167 and at size three. Three constant ternary words with any binary positions fixed have mutual distance 7. At size 12168 I used integer simplex pivots to find a rational pair distribution with common denominator 44611803565056 satisfying all character and projection rows. Those rows alone cannot exclude this size.

I propagated the other endpoints through length 16 using shortening, puncturing, alphabet changes, monotonicity and binary parity extension. I also tested Plotkin and anticode bounds using free coordinates times a Hamming ball. The best bound obtained without this cell’s own table value or certificate was 12474 by transfer from N-8-6-3. This comparison covers the supplied material. Live-table verification and literature priority require separate checks.

pass: true
