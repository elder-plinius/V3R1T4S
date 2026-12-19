# CRITERION skeptic: stable-marriage-max-stable-matchings, cell n = 10

context: I was started as a subagent through the Claude Code Agent tool with a fresh context; I saw nothing of how the claim was made and was given only a copy of the claim folder and the CRITERION instruction quoted in the task. All commands below were run by me on a copy of claim/ inside work/ (work/c), between `date -u` outputs "Sun Nov 29 02:24:27 UTC 2026" and "Sun Nov 29 02:26:07 UTC 2026".

## The criterion, element by element

### 1. "explicit preference lists for some n >= 6 (n men and n women, each list a permutation of the other side)"

`sha256sum object.prefs` printed `39a0719f980e99a55b830a1b6b8059db8ee8b9358ef7c12c8d6573a7647bfd79`, matching the claim. The file has 10 men's and 10 women's lists; my own counter (work/mycount.py) asserts every list is a permutation of 1..10 and did not fail. n = 10 >= 6. Met.

### 2. "number of stable matchings, counted exactly by two independent methods that agree"

Output of the claim's counters, rerun:
```
n=10 stable_matchings=1008
order 10: 43 rotations, 1008 down-sets
list check: 1008 lines, 0 rejected, 1008 distinct stable matchings
order 10: 3628800 perfect matchings visited, 1008 of them stable
```
(checkers/enum_count.py, checkers/rotation_count.py, checkers/blocks_and_lists.py, checkers/naive_all_perms.py.)
I also wrote my own backtracking counter (pairwise blocking-pair check, no shared code), output:
```
my count 1008
matches matchings.txt: True 1008
```
Four methods agree on 1008. Met. The clause "a count above a value conjectured exact on A357271 (n = 10) needs an extra independent recount" is met by the exhaustive pass over all 10! matchings and by my own counter. The saved A357271 page does call the terms "conjectured to be exact." (grep of tables/oeis_A357271.html), so 1008 would refute that conjecture for n = 10.

### 3. "STRICTLY GREATER than the best known value ... the composition closure"

(a) Published values for n = 10. tables/oeis_b357271.txt (sha256 0d0e9504...b32b4a, as recorded) has `10 1000`; the data line on the saved page reads `1, 2, 3, 10, 16, 48, 71, 268, 330, 1000, 1231, ...`; A065982 has 1000 as its order-10 term (`%S A065982 2,10,48,222,1000,...`). I did not refetch the pages. I could not render the Thurber PDF (no PDF tool here), so for his Table 3 I rely on validate_B.py reproducing it (below). The literature check is a sample (claim, Limit 4); I did no search of my own.

(b) Thurber's constructions at order 10. In a copy of thurber/, `validate_B.py` ended with `compose_keys reproduces compose_pl on all 11 compositions above: True` and `h values reproduced: 23 of 23`. `fixed_constructions.py 10` printed `largest exact count among the constructions above: 1000`. Its body is identical to records/fixed10.txt (diff shows only the trailing exit/date lines). Values include: 10cross 1000, DS(5) 1000, G(8) x G(2) 656, 6cross x G(4) 798 (best over row/column permutations 804), H(7) x S(3) with the 85 instance 293 (best 297), H(9) x G(1) with the 365 instance 378, H5pf2 920, Theorem 2 layouts at most 798. With the 388 instance (not available as an object), the formula gives 389. The 365 instance shows the real layout can beat the formula (378 against 366), but only by 12, far from 1008.

(c) Products 2 x 5 and doubling (my own check, work/prod5.py, using tlib's lexprod and the rotation counter):
```
ThurberH5    count=16  X[K2]=920  K2[X]=525  X[I2]=88  I2[X]=256
word0        count=16  X[K2]=920  K2[X]=512  X[I2]=88  I2[X]=256
... (word1..word11 the same except word3: X[K2]=880, X[I2]=82)
random order-5 x K2 (300 instances, both orders): max 264
largest order-10 product value above: 920
```
So both orders of the lexicographic product with the order-2 instance (and with the trivial order-2 instance) stay at or below 920, both for Thurber's H(5) and for the twelve order-5 instances with 16. A null model of 300 random order-5 instances gives at most 264. Direct sums: formula maximum 536 (fixed10).

(d) Searches. These are search results, not proofs (records): H5pf2 best 920 (three seeds), X6xG4 base search 770, X7xS3 322, X8xG2 560, X9xG1 390. One weakness: the X6xG4 search (770) did not even find the known 798/804 for 6cross. So these searches are weak evidence for maxima. The fixed constructions with the actual published parts carry the argument, not the searches.

Hidden quantifier. "Every composition of such instances" is open-ended. The package evaluates Thurber's named constructions, every split of 10 in the Theorem 2 layout with the best published parts, both 2 x 5 products and direct sums. It does not evaluate every published lower-count part in every layout, or the 388 order-9 instance as an object. Every evaluated value is at most 1000, and the largest is the table value itself. Nothing evaluated comes within 8 of 1008 except the table's own 1000. On the reading that the "best known value" is the largest value known or computable from published objects at verification time, it is 1000, and 1008 > 1000. Met on that reading, with the stated limits.

### 4. "The claim must say whether its object is a composition and name its parts; a composition of known instances alone is not a claim"

The claim says it is not a composition. My rerun:
```
B1  direct sum: stable-pair graph is connected -> ruled out
B2a doubling H[K2] (consistent adjacent couples on both sides): ruled out
B2b product K2[H] (stable lists split half and half by a 2-colouring, both sides): ruled out
object.prefs: order 10, 1008 stable matchings, 96 stable pairs
  full lists: NOT representable; a cycle of length 12: ...
object.prefs: 1008 stable matchings; pseudo-Latin completion keeps 880 of 900 list constraints (20 dropped); the completion has 1008 stable matchings; same set of stable matchings: True
```
The pseudo-Latin test separates the object only as written: an equivalent pseudo-Latin instance with the same 1008 matchings exists, as the claim itself says. Also, compositions of general (non pseudo-Latin) parts such as the 85 instance need not be pseudo-Latin, so that test does not exclude them. What does exclude the object being any evaluated composition is its count: 1008 is above every composition value computed (at most 1000). The how-built word rebuilds the object, according to the claim's REPRODUCE; I did not rerun that. Met, with the stated caveat.

### 5. Other clauses

"Values in unmerged pull requests are not bars": the only other n = 10 entry is PR 1256, the same object. "One cell per claim": only n = 10. "Submitting to OEIS is for a human": nothing claimed submitted.

## Stretched definitions checked
- "Strictly greater": 1008 > 1000. A tie or "at least" reading is not involved.
- "Not a composition" is not stretched to "not equivalent to any pseudo-Latin instance". The claim itself rules that wider reading out.
- The claim's sentence goes no further than "the largest ... in every table and merged package that was read" and "every construction ... evaluated". It does not claim the maximum for n = 10.

## Verdict
This is the full success criterion, not a partial win. It is not subsumed: no evaluated composition of published instances reaches 1008. Residual gaps: the literature check is a sample; compositions using the order-9 388 instance enter only through the formula; lower-count parts in the layouts and searched values are not exhaustive. None of these gaps names a concrete object at or above 1008, and the criterion's bar is the best known value.

confirmed_scope: The order-10 instance object.prefs (sha256 39a0719f...bfd79) has exactly 1008 stable matchings by four agreeing independent counters, which is strictly more than 1000, the largest order-10 value in the OEIS tables read (A357271 data line and b-file, A065982) and the largest count of every Thurber (2002) construction, 2 x 5 lexicographic product and direct sum that was evaluated at order 10 with his parts and with the published order-7 and order-9 instances available as objects; the object is not a direct sum, not a product with the order-2 instance, and not pseudo-Latin as written, while optimality for n = 10, an exhaustive literature survey and compositions using the unavailable order-9 instance with 388 beyond its formula value remain unestablished.

pass: true
