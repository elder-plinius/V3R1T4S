# Reproduction of the bound 656

context: fresh Codex subagent (internal review)

The claim in `CLAIM.md` is

> For every subset of {0,1} × {0,1,2}⁸ with Hamming distance at least three between distinct words, the cardinality is at most 656.

I wrote a character-sum checker before opening the proof. The ordinary pair-distance relaxation gave only 3402/5. After reading the proof I used the same transform to check its kernel independently and enumerated the shell intersections directly. The essential extra step is a pointwise inequality for an **integer** load.

## Independent derivation

Write a word as (b,x) and give it sign (−1)^b. The distance is the bit mismatch plus the number of unequal ternary coordinates. For each ternary center z let L(z) sum weights 2, 1, 0 over codewords whose ternary distance to z is respectively 0, 1, or larger. For M words the sum of L is (2 + 8·2)M = 18M. Squaring and summing counts ordered pairs. Equal projections contribute 4 + 16 = 20. At distance one the two endpoints and the third letter give 2 + 2 + 1 = 5. At distance two changing either one of the two positions gives 1 + 1 = 2. Farther pairs have no common center.

Take K(d) = 14, 2, 2, 0 for d = 0, 1, 2, ≥3. On the ternary group, a character with k nonzero coordinates has distance-d sum equal to the coefficient of t^d in (1+2t)^(8−k)(1−t)^k. Each zero frequency contributes two unit phases and each nonzero frequency contributes two phases summing to −1. Therefore K has eigenvalues 9(k−5)(k−6), nonnegative for all nine integer k. The characters are orthogonal by the sum of the three cube roots of unity and number 3^8, so this checks the whole space. The quadratic form on signed projection counts is nonnegative.

Adding this form to the sum of squared loads gives 34M. Each diagonal gives 20 + 14. Distinct words require ternary distance at least two. At exactly two the bits differ and the pair gives 2 − 2. Beyond two both terms vanish. Thus the second moment is at most 34M. Each (L−1)(L−2) is nonnegative. Summing gives 54M ≤ 34M + 2·6561, hence 20M ≤ 13122. Division gives 656 with remainder 2.

Here is an exact check in Python. Translation fixes the first word to zero and preserves both distances and the sum over all centers. Every ordered pair is represented, including both bit differences. No search over codes is needed.

```python
from itertools import product
from math import comb
T = list(product(range(3), repeat=8))
def d(x, y):
    return sum(a != b for a, b in zip(x, y))
o = (0,)*8
s = (2,1)+(0,)*7
K = (14,2,2)+(0,)*6
B = [(z,s[d(o,z)]) for z in T if d(o,z) <= 1]
assert sum(w for z,w in B) == 18
for y in T:
    r = d(o,y)
    p = sum(w*s[d(y,z)] for z,w in B)
    assert p == (20,5,2,0,0,0,0,0,0)[r]
    for b in range(2):
        if r+b == 0 or r+b >= 3:
            assert p + (-1)**b*K[r] == 34*(r+b == 0)
for k in range(9):
    lam = sum(K[r]*comb(k,a)*(-1)**a*comb(8-k,r-a)*2**(r-a)
              for r in range(9) for a in range(r+1))
    assert lam == 9*(k-5)*(k-6) >= 0
assert divmod(2*len(T),3*18-34) == (656,2)
```

## Formal proof checks

Splitting off coordinate zero gives precisely one mismatch when the heads differ. Summing over centers by head and tail is bijective. For equal heads, the two alternative heads each require both tails to agree with the center. For different heads the two matching choices contribute one shell weight in each direction and the third requires equal tails. This recovers the overlap above, starting with weight 2 in dimension zero.

I also checked the induction that replaces Fourier analysis in Lean. Let A and B be the parent kernel at tail distance d and d+1. Substituting the polynomial for d = 0, 1, 2 and the zero tail gives children A+2B and A−B. The two contrast vectors (1,−1,0) and (1,1,−2) have weighted products 3u(a)u(b)+v(a)v(b) equal to 4 for equal heads and −2 otherwise. Thus twice the first child plus this product times the second gives 6A or 6B. Summing with the original weights and their two contrast multiples preserves nonnegativity. The zero-dimensional form is the squared weight sum times 9(j−2)(j−3), nonnegative for every integer j. At n = 8, j = 0 this induction gives exactly K.

## Replay

All 14 supplied files matched by SHA-256 across the source and replay copies. I ran the direct commands in `REPRODUCE.md` from a fresh `object/`, then `sh verify-it-yourself/run_checks.sh` from the claim directory using a separate clean build. Both succeeded with Lean 4.35.0. The runner verified all nine dependency revisions and ended with exit 0 and `PASS`. The additional command

```sh
lake env leanchecker -v MixedBound.Distance MixedBound.Kernel MixedBound.Shell MixedBound
```

reported replaying all four modules and exited zero. In both builds `Audit.lean` applied the theorem to the explicit mismatch count and gave only `propext`, `Classical.choice`, and `Quot.sound`. A finite set of words represents any subset of this finite universe. There is no linearity, symmetry, or size restriction in the premises. The runner matched 29,524 distance examples and Lean rejected the same proof with 655 at the arithmetic step. Those examples are a diagnostic. The universal theorem and full kernel replay establish coverage.

The saved `the-record-we-beat/record.json` identifies d = 3, binary row 1 and ternary column 8. Its interval satisfies 486 ≤ 656 < 666. The file records a web page digest without the original page body. This review verifies the mathematical result and comparison to the saved interval only. Live status and priority require separate checks.

pass: true
