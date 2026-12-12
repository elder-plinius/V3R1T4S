# Panel verdict: CRITERION lens

target id: stable-marriage-max-stable-matchings, cell n = 10

context: I am a subagent that was started through the Claude Code Agent tool with a fresh context; I was handed only a copy of the claim folder and the CRITERION instruction quoted below, I saw nothing of how the claim was produced, and I did not assume it was right.

Instruction given to me, verbatim: "Decide literally whether the result meets the full success criterion or one named enumerated partial win. Hunt hidden quantifiers and stretched definitions; check null models. Write `confirmed_scope`: one exact sentence, no wider than the evidence. Pass only for a genuine, non-subsumed win."

How I worked: I read every file of the claim, ran the claim's own commands on a copy placed in my work folder (so nothing was written into the claim folder), wrote my own counter and my own tests (they share no code with the claim's checkers), and re-fetched the public tables and the record repository at review time with plain `curl` (no cookies, one request each). The review's computations and fetches ran between `Sat Nov 28 05:30:12 UTC 2026` and `Sat Nov 28 05:56:41 UTC 2026` (both printed by `date -u`).

## Short result

The count is solid and the comparison with every table value I could read is solid. What is not established, by the claim or by me, is the bar that the criterion actually names: the composition closure including "Thurber's compositions". The claim itself says those rules were not re-evaluated, and my own probes show that the compositions that were evaluated (direct sums and lexicographic products with an order-2 instance) do not even reproduce the table value 1000, so the rule that produced the bar is outside everything that was computed. Read literally, the full criterion is therefore not shown to be met, and there is no enumerated partial win that fits (the only one, p1, is about n = 6). I do not pass the claim. Nothing I found suggests the count is wrong or that a better composition exists; the failure is one of an unevaluated, explicitly named part of the bar.

## Element by element

### E1. Explicit preference lists, some n of at least 6, every list a permutation of the other side: MET

`object.prefs` holds 10 men's lists and 10 women's lists. My own parser checks length and permutation property for every line:

```
parsed: n=10; 10 men's lists and 10 women's lists, each a permutation of 1..10
```

`sha256sum object.prefs` printed `39a0719f980e99a55b830a1b6b8059db8ee8b9358ef7c12c8d6573a7647bfd79`, the hash named in CLAIM.md and PREREG.md. The claim's negative cases are rejected with exit status 1 (`MISMATCH: expected 10` for `checkers/cases/neg_identical_lists_order4.prefs`, `MALFORMED: list line 2 is not a permutation of 1..4` for `checkers/cases/neg_not_a_permutation.prefs`).

### E2. Counted exactly by two independent methods that agree: MET

The claim's three programs, run on my copy (each exit status 0):

```
n=10 stable_matchings=1008
order 10: 43 rotations, 1008 down-sets
order 10: 3628800 perfect matchings visited, 1008 of them stable
list check: 1008 lines, 0 rejected, 1008 distinct stable matchings
```

I read the three programs: `checkers/enum_count.py` (pruned search with a full re-check from the definition), `checkers/rotation_count.py` (rotation poset, down-sets) and `checkers/naive_all_perms.py` (all permutations) have separate parsers and data layouts and no shared imports. The hashes of the first two equal the ones frozen in PREREG.md (`b43839e533bcb3882a8aa801b4c342fa6200f2aeb6c600ed9443e0ac56e1ac5a`, `bb37458696bd861cc4149952147873d47845c0cd19c7b91688d0a41971bc6056`, from my `sha256sum`).

My own two counts (a pairwise-compatibility search with bit masks, and a pass over all perfect matchings generated and tested from the women's side), plus a comparison with `matchings.txt`:

```
reviewer DFS (pairwise compatibility, bit masks): 1008 stable matchings (0.0 s)
  of these, failing the definition re-check: 0; distinct: 1008
reviewer brute force from the women's side: 3628800 perfect matchings visited, 1008 stable (3.2 s)
  DFS set == brute-force set: True
matchings file: 1008 lines, 1008 distinct; equal as a set to the brute-force set: True
Gale-Shapley man-optimal matching in the set: True; equals the men-wise best of the set: True
pairs whose men-wise better/worse mix is not in the set: 0
```

Calibration. The claim's `checkers/calibrate.py` ended with `CALIBRATION PASS` (published 81, 365, 1690, 7123, 27059 and merged 7698, 9836, 27510, 30362 reproduced by both of its counters; `2800 trials, 2000 also against a pass over all n! matchings (orders 2..6), 0 disagreements`). My own counter on the same files:

```
pos_knuth_order4.prefs order 4: reviewer DFS 10, expected 10 -> ok
neg_identical_lists_order4.prefs order 4: reviewer DFS 1, expected 1 -> ok
ong_n7_81.prefs order 7: reviewer DFS 81, expected 81 -> ok
ong_n9_365.prefs order 9: reviewer DFS 365, expected 365 -> ok
ong_n11_1690.prefs order 11: reviewer DFS 1690, expected 1690 -> ok
ong_n13_7123.prefs order 13: reviewer DFS 7123, expected 7123 -> ok
instance_n13.txt order 13: reviewer DFS 7698, expected 7698 -> ok
object.prefs order 13: reviewer DFS 9836, expected 9836 -> ok
all as expected
```

The convention (lists of men first, then women, most preferred first) is stated in the object file and is the one the bank entry uses; no rank-table reading is involved for the object.

### E3. The extra independent recount required for a cell conjectured exact (n = 10): MET

The A357271 comment, re-fetched by me, reads "a(6), a(8), a(10), a(12), and a(16) are also conjectured to be exact." The claim supplies a third program (the pass over all 3628800 perfect matchings) and I add two more counts written without looking at any of the three. Five exact counts, five times 1008.

### E4. One cell per claim: MET

Only n = 10 is claimed. CLAIM.md says nothing is claimed about the maximum or about other n.

### E5. Strictly greater than the best known value at verification time, where the best known value is the composition closure: NOT ESTABLISHED

This element has three parts.

(a) Published and merged values for n = 10: confirmed as far as tables go.

My re-fetches (HTTP status and sha256 printed by my own commands):

```
A357271 http=200 sha256=fd27d7c9ede8781f1fac606a633c62938a7bda778fc04f8557f26278a7c95143
A069124 http=200 sha256=8506285dd93d05bdd0b8a392d8bc2b5de1177f17322334d5083049dc67ed6f2b
A357269 http=200 sha256=21f555dbd8d899ffb4f50259387685fdc17afbe8eb7fa9917537bb5eecd8f55d
A069156 http=200 sha256=a0b564cfb51317f995f0719e2cbd6feb54bc76e38239c7b2d1427240220f8a61
A357271/b357271.txt http=200 sha256=0d0e95042f30b2f8be60174047a5a03ea45bf70203d39e40b1665d0085b32b4a
A357271/a357271_1.txt http=200 sha256=95735e185c5435e7cbe4c6753fe4e4ee120321457279f1f3283523654db5cd47
```

The last three hashes equal the ones in TABLE_RECORD.md and the files in `tables/`. The A357271 text I fetched is at `#23 May 26 2025 15:56:20`, data line `1,2,3,10,16,48,71,268,330,1000,1231,...`; the b-file has the line `10 1000`; the linked instance file lists `lb(7)=81`, `lb(9)=365`, `lb(11)=1690`, `lb(13)=7123`, `lb(15)=27059` and contains 0 occurrences of "order 10". A069156 has 1000 as its tenth term, A371810 (from `tables/`) has 656, and A069124, which the claim did not read, has 656.

The record repository: `main` is at commit `0275a5cad67695986f880918b9dd80022d4402c2` dated `2026-11-28T00:16:49Z` (GitHub API, HTTP 200), the same commit as in TABLE_RECORD.md. The folder of merged results for this target lists four packages (the four copied into `calibration/merged/`, orders 13 and 15), none of order 10. `TROPHY_CASE.md` (HTTP 200, 100 lines) has 0 lines naming this target. The pull-request search (HTTP 200, total_count 16) agrees with TABLE_RECORD.md: merged 144, 150, 151, 190; open 191, 194, 195, 848, 857, 936 and 1256; 1256 is the order-10 claim with 1,008 itself, which by the criterion is not a bar. Open pull request 936 claims 412 at n = 9; it is unmerged and so not a bar either, and it would not change the direct sums below.

The success criterion in CLAIM.md is the bank entry word for word (my script printed `criterion field 'success_criterion' occurs verbatim in the claim file: True` against the bank file fetched with HTTP 200).

So against every table and merged value: 1008 against 1000, a margin of 8 (`1008 - 1000 = 8` from my command).

(b) "Any paper or preprint": a sample only. The claim calls its literature check "a sample, not a survey". I ran three web searches and read three pages (the abstract pages of arXiv 2610.05617 and 2607.10306 and the front page of the smp-max repository); none gives an order-10 count above 1000, and smp-max gives no value at all for n of 8 or more. This is still a sample. A universal statement over all papers cannot be proved; I do not hold this against the claim by itself, but it is a hidden "every" in the claim sentence ("the best value known for n = 10").

(c) "AND over every composition of such instances (doubling, i.e. the lexicographic product with Knuth's order-2 instance, other products, and Thurber's compositions)": only partly evaluated, and the missing part is the part that made the bar.

What the claim evaluated (`checkers/closure_audit.py`, run on my copy):

```
1. direct sums: largest product of best known values over partitions of 10 = 536 (parts [8, 2])
2. order-5 words with 16 in order5_words.txt: 12 distinct
   word  1: order-5 instance 16 / 16 | H[K2]: 920 / 920, B2w twins all, B2a present, B2b absent | K2[H]: 512 / 512, B2w twins all, B2a absent, B2b present
   word  4: order-5 instance 16 / 16 | H[K2]: 880 / 880, B2w twins all, B2a present, B2b absent | K2[H]: 512 / 512, B2w twins all, B2a absent, B2b present
   counter disagreements on products: 0; products that fail the pattern they must show (H[K2]: B2a, K2[H]: B2b): 0
CLOSURE AUDIT: largest composition value evaluated = 920
```

(the ten other words print the same line as word 1). Findings on this:

1. Stretched definition. The criterion's closure is over published instances and all the named composition rules. The audit covers direct sums and the two lexicographic products with one order-2 instance, applied to twelve order-5 instances that the claimant's own search produced. CLAIM.md says so openly: "The other composition rules of Thurber (2002) were not re-evaluated with the small instances published since", and PREREG.md T5 says "the scope of any claim is limited accordingly". Yet the one-sentence claim compares 1008 with "1000, the best value known for n = 10 (the a(10) of OEIS A357271 ...)", which is the data line that the criterion says is not the bar.

2. The evaluated compositions do not contain the rule behind the bar. A357271 is titled "Lower bounds for the maximum number of stable matchings in the stable marriage problem based on composing smaller instances" and its values come from Appendix C of Thurber's paper. But no lexicographic product I could build reaches the table values:
   - order 6 (table value 48): over all order-3 instances (man 1's list fixed by relabelling), my exhaustive run printed `order-3 instances visited: 7776`, `largest H[K2]: 32; largest K2[H]: 23`;
   - order 12 (table values 4360 and 6472): `C3[K4]: order 12, 3004 stable matchings`, `K4[C3]: order 12, 810 stable matchings`;
   - order 10 (table value 1000): the largest lexicographic product of an order-5 instance with the order-2 instance that anybody has shown is 920 (see the null models below);
   - only the power-of-2 cases agree: `Knuth4[K2]: order 8, 268 stable matchings`, `K4[K4]: order 16, 195472 stable matchings`.
   So "Thurber's compositions" are a different family from the products that were audited, and a closure that omits them is not the closure of the criterion. Whether those rules, applied to the instances published after 2002 (orders 7 and 9 from the linked file, the order-7 instance with 85, any published order-5 or order-6 witness with a different structure), give an order-10 instance with 1008 or more is unknown to me and is not addressed by the claim.

3. I tried to close the gap myself and could not. The publisher page of Thurber's paper answered HTTP 403 to my fetch, so I could not read the composition rules. I did confirm one reading of his "pseudo-Latin squares" (upper-left corners of the power-of-2 Latin square, men prefer smaller entries, women larger): my program printed 1, 2, 3, 10, 12, 32, 42, 268, 288, 656, 924, 4360 for n = 1..12, which is A069124 term for term. That reproduces the corner family, not the Appendix C compositions that give 16, 48, 71, 330, 1000.

4. PREREG.md T5 announced "a search over order-5 words for the largest doubled count". The package contains twelve words and no record of such a search or of its result.

What I can say in favour: the bank entry's own pitfall text (fetched at review time) says that composing published instances beats the data line "at n = 14, 18, 22 and 28", which does not list n = 10; and the published instances newer than Thurber's table have orders 7, 9, 11, 13, 15, none of which divides 10. That makes it likely that the closure at n = 10 is still 1000. Likely is not the same as evaluated, and the instruction to me is to decide literally and to default to no.

### E6. "The claim must say whether its object is a composition and name its parts; a composition of known instances alone is not a claim": SAID, and confirmed only for direct sums and lexicographic products

The claim says the object is not a composition. My own tests, on the literal lists and on the stable pairs:

```
direct-sum splits (both parts rank their own part first, both sides): 0
closed top blocks (k women that are the top k of exactly k men, who are the top k of those women): 0
lexicographic product, inner order 2, men's lists: distinct block partitions over the 10 lists = 4 (a product needs 1)
lexicographic product, inner order 2, women's lists: distinct block partitions over the 10 lists = 7 (a product needs 1)
lexicographic product, inner order 5, men's lists: distinct block partitions over the 10 lists = 10 (a product needs 1)
lexicographic product, inner order 5, women's lists: distinct block partitions over the 10 lists = 10 (a product needs 1)
stable pairs: 96; sizes of the men's stable sets: [8, 8, 10, 10, 10, 10, 10, 10, 10, 10]; of the women's: [8, 8, 10, 10, 10, 10, 10, 10, 10, 10]
stable-pair graph: component of man 1 holds 10 men and 10 women (connected: True)
splits of the men into two non-empty groups for which the set of stable matchings is a full product of its two projections: 0
men with all 10 partners stable: 8; distinct partitions of their stable lists into consecutive blocks of 2: 4 (a product needs 1)
men with all 10 partners stable: 8; distinct partitions of their stable lists into consecutive blocks of 5: 8 (a product needs 1)
```

So the object is not a direct sum (in the strong sense that its set of stable matchings does not factor over any split of the men) and is not a lexicographic product with inner order 2 or 5, on the full lists or on the stable lists. The claim's `checkers/blocks_and_lists.py` agrees (`B1 ... ruled out`, `B2a ... ruled out`, `B2b ... ruled out`).

A caution the claim does not mention. The object is visibly close to a doubled order-5 structure:

```
men grouped by the partition of their list into consecutive couples:
  [1, 6, 7, 8, 9, 10] share couples [[1, 6], [2, 4], [3, 5], [7, 8], [9, 10]]
  [2, 4] share couples [[1, 4], [2, 6], [3, 5], [7, 8], [9, 10]]
  pairs of men whose lists are equal after swapping the two entries of every consecutive couple: [(1, 6), (7, 8)]
```

Six of the ten men use one and the same pairing of the women into couples, and men 1 and 6, and 7 and 8, are exact couple-wise mirror images, as the two copies of a man are in a doubling. The remaining men break the pattern, which is why the product tests fail. This does not make the object a composition under any rule I can test. It does mean that "not a composition" has been shown only against direct sums and lexicographic products, and that the untested family (Thurber's rules, which also double structures) is exactly where a relationship would be expected. The claim's statement that the object "was found by local search" describes its history, not its structure.

## Null models I ran

All are exact counts by my own counter; the searches are heuristic and prove no upper bound.

1. Doubling an arbitrary order-5 instance. Simulated annealing on the product count itself, two seeds, starting from random lists and from the claim's twelve instances:
```
runs 41, evaluations 102048, seconds 420
largest H[K2] seen: 920
  product counts seen when H has 16 stable matchings (value: visits): [(880, 2), (920, 1120)]
runs 54, evaluations 134647, seconds 420
largest H[K2] seen: 920
```
2. The same over order-5 instances given by one 5 by 5 matrix (the pseudo-Latin form), two seeds, both products:
```
runs 19, evaluations 56108, seconds 400
largest K2[H] seen: 582
largest H[K2] seen: 920
runs 19, evaluations 54852, seconds 400
largest K2[H] seen: 582
largest H[K2] seen: 920
```
   I recounted the two best products with the claim's counters: `order 10: 37 rotations, 582 down-sets`, `n=10 stable_matchings=582`, `order 10: 37 rotations, 920 down-sets`.
3. All 16 order-2 instances as inner or outer factor of the claim's twelve order-5 instances: `H[X] over all 16 order-2 X: min 45 max 920; X[H]: min 256 max 512` (one instance: `min 43 max 880`).
4. Order-10 sub-instances of larger published instances: `ong_n11_1690.prefs: order 11 with 1690 stable matchings; order-10 sub-instances tried: 121 of 121 (all); largest count: 512`; for the merged order-13 instance with 9836, a time-limited partial pass: `order-10 sub-instances tried: 18876 of 81796 (time limit reached); largest count: 572`.
5. Order-10 sub-instances of the doubled published order-7 instance (hill climbing, not exhaustive): `H[K2] of ong_n7_81.prefs: order 14 with 23744 stable matchings; ... 114 restarts, 22769 evaluations, largest count 920` and `K2[H] of ong_n7_81.prefs: order 14 with 13216 stable matchings; ... 114 restarts, 32567 evaluations, largest count 546`.

Reading: none of the trivial ways of producing an order-10 instance from smaller or larger published ones that I could program comes near 1008 (the best is 920, which is 88 below, `1008 - 920 = 88`). So the result is not subsumed by direct sums, by lexicographic products with an order-2 instance, or by sub-instances of the larger published instances I tried. The same numbers show that these null models also stay below the table's own 1000, so they say nothing about the rule that produced 1000.

## Hidden quantifiers and stretched definitions found

- "the best value known for n = 10" in the claim sentence stands for "the largest value in the tables and merged results that were read, plus a sample of the literature". The criterion's bar is wider.
- "Compositions evaluated for the bar" covers two of the composition kinds named by the criterion; the third, Thurber's, is declared unevaluated. PREREG.md T5 made the same restriction before the run, so this is an honest restriction, but it is a restriction of the criterion, not a fulfilment of it.
- "is not a composition of smaller instances" is supported by tests for direct sums and lexicographic products only.
- The order-5 instances fed to the audit are the claimant's own search output, not "published instances"; A357269 as fetched states that there are 176130 reduced order-5 instances with 16 stable matchings, and twelve were tried (my searches above widen this, without exhausting it).
- The pre-registration is honest that it could not pre-register the discovery (the object and its count were known before); it froze only the judging rule. I found no sign that the rule was bent after the fact: thresholds T1 to T4 and T6 hold on my recount, T5 holds for what T5 lists.

## What would change this verdict

An evaluation of Thurber's Appendix C composition rules on the instances of orders 5 to 9 that are published today (including the order-7 instances with 81 and 85 and the order-9 instance with 365), showing that none yields 1008 or more at order 10 and that the object is not itself an output of those rules; or a ruling by the owner of the criterion that for n = 10 the bar is the table value 1000.

confirmed_scope: The order-10 instance in object.prefs (sha256 39a0719f980e99a55b830a1b6b8059db8ee8b9358ef7c12c8d6573a7647bfd79) has exactly 1008 stable matchings by five exact counts that agree (three programs of the claim and two written by this reviewer, two of the five passing over all 3628800 perfect matchings), which is 8 more than the value 1000 listed for n = 10 in OEIS A357271 and A069156 as re-fetched at review time, more than the largest direct sum of best published part values (536) and more than every lexicographic product with an order-2 instance that the claim or this reviewer evaluated (at most 920), and the instance is neither a direct sum nor a lexicographic product; it is not established that 1008 exceeds the full composition closure named by the criterion, because Thurber's composition rules were evaluated by nobody and the literature check was a sample.

pass: false
