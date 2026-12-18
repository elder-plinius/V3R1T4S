# Criterion review of N(4,10,4)

context: fresh Codex subagent (CRITERION)

confirmed_scope: For unrestricted codes of length 14 with 4 binary coordinates and 10 ternary coordinates and minimum Hamming distance at least 4, the maximum size satisfies N(4,10,4) ≤ 12825.

The full charter criterion applies to the unrestricted mixed maximum defined by Brouwer. Both coordinate counts are positive. The separate construction problem and its lower bounds do not enter this decision.

The supplied Brouwer table extract gives [7128, 13122]. The proposed upper endpoint improves that table entry by 297. Puncturing one ternary position gives N(4,10,4) ≤ N(4,9,3). The old bound 12887 therefore reduces the effective improvement to 62. The other proposed bound 12847 still leaves an improvement of 22.

## Universal exclusion

I reconstructed 44 weighted rows on 46 ordered pair classes. For each shell row I squared the split Krawtchouk transform and inverted it to obtain the center correlation. I summed over splits and divided by the positive common divisor. Integrality of each center sum justifies the consecutive-root inequality regardless of code structure. The off-diagonal pair counts divided by the code size sum to 12825.

At size 12826 the integer contradiction margin is `307353850926277197752342095041089610716240936960`, equal to the stored value. Every larger code would contain a subset of size 12826 at the required distance. This argument assumes neither linearity nor symmetry of the code. It gives no construction at size 12825.

## Checks against weaker explanations

The same weights gave negative margins at size 12825 and at size three. Three constant ternary words with any binary positions fixed have mutual distance 10. At size 12826 I used integer simplex pivots to find a rational pair distribution with common denominator 19115870400 satisfying all character and projection rows. Those rows alone cannot exclude this size.

I propagated the other endpoints through length 16 using shortening, puncturing, alphabet changes, monotonicity and binary parity extension. I also tested Plotkin and anticode bounds using free coordinates times a Hamming ball. The best bound obtained without this cell’s own table value or certificate was 12847 by transfer from N-4-9-3. This comparison covers the supplied material. Live-table verification and literature priority require separate checks.

pass: true
