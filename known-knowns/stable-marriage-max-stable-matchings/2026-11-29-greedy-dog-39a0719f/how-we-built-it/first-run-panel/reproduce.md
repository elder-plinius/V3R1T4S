# Panel verdict: REPRODUCE (cell n = 10, stable-marriage-max-stable-matchings)

context: I am a subagent that was started through the Claude Code Agent tool with a fresh context. I saw nothing of how the claim was produced. I was given only a copy of the claim folder (claim/) and the REPRODUCE instruction quoted below, and I worked only inside my room (claim/ read only, my own programs in work/, this file in panel/).

Instruction I worked under: "Before reading the author's code, write your own checker from the definition (quote it). Verify every property and the claimed value from the saved files; re-derive every proof step. For an exhaustive search, a sample is a spot check and cannot pass. Fail on any mismatch, missing object or non-determinism."

Clock (`date -u`): first command `Sat Nov 28 05:32:41 UTC 2026`, last check before writing this file `Sat Nov 28 05:55:00 UTC 2026`. Interpreter: `3.13.9 (tags/v3.13.9:8183fa5, Oct 14 2025, 14:09:13) [MSC v.1944 64 bit (AMD64)]`, always run as `python3 -I`.

## 1. The definition I coded from (written before I opened anything in checkers/ or how-built/)

Quoted from the claim (REPRODUCE.md, section 2): "it is a stable matching if no man and woman prefer each other to their partners." Quoted from the criterion in CLAIM.md: "explicit preference lists for some n >= 6 (n men and n women, each list a permutation of the other side)".

My reading, as written in the docstring of work/my_check.py: an instance of order n has n men and n women, each with a strict list that is a permutation of the n persons of the other side; a matching is a bijection p from men to women; a pair (m, w) with p(m) != w is blocking if m prefers w to p(m) and w prefers m to the man she is matched to; a matching is stable if it has no blocking pair.

Order of work: I read CLAIM.md, PREREG.md, REPRODUCE.md, TABLE_RECORD.md and the data files (object.prefs, matchings.txt, tables/, calibration/merged/, closure/order5_words.txt, how-built/word.txt), wrote and ran work/my_check.py, then ran the author's commands on a copy (work/claim_copy), and only then read the author's programs.

## 2. The object and its count, by my own programs

work/my_check.py has four counters that I wrote: `perms` (visits every bijection, tests each man against the women he lists before his partner), `literal` (visits every bijection, literal double loop over all pairs), `backtrack` (depth-first assignment, a branch is cut only when two assigned couples already contain a blocking pair), `lattice` (Gale-Shapley, then repeated elimination of exposed rotations; every matching reached is re-tested with the literal double loop).

```
$ sha256sum claim/object.prefs claim/matchings.txt
39a0719f980e99a55b830a1b6b8059db8ee8b9358ef7c12c8d6573a7647bfd79 *claim/object.prefs
7789de1b374e2c76c5d64b366a93a901a9f5e1cd6e8fb77df6ce4c72dcd95e56 *claim/matchings.txt
$ python3 -I work/my_check.py parse claim/object.prefs
bytes=646 sha256=39a0719f980e99a55b830a1b6b8059db8ee8b9358ef7c12c8d6573a7647bfd79
CR bytes=0 LF bytes=23 comment lines=3
order n=10: 10 men's lists and 10 women's lists, each a permutation of 1..10
$ python3 -I work/my_check.py perms claim/object.prefs
perms: order 10, bijections visited=3628800, stable=1008, of those failing the literal re-check=0, set sha256=7789de1b374e2c76c5d64b366a93a901a9f5e1cd6e8fb77df6ce4c72dcd95e56
$ python3 -I work/my_check.py literal claim/object.prefs
literal: order 10, bijections visited=3628800, stable=1008, set sha256=7789de1b374e2c76c5d64b366a93a901a9f5e1cd6e8fb77df6ce4c72dcd95e56
$ python3 -I work/my_check.py backtrack claim/object.prefs
backtrack: order 10, nodes=35285, stable=1008, distinct=1008, failing the literal re-check=0, set sha256=7789de1b374e2c76c5d64b366a93a901a9f5e1cd6e8fb77df6ce4c72dcd95e56
$ python3 -I work/my_check.py lattice claim/object.prefs
lattice: order 10, man-optimal=1 2 3 4 5 6 7 8 9 10, matchings reached=1008, failing the literal re-check=0, distinct rotations=43, set sha256=7789de1b374e2c76c5d64b366a93a901a9f5e1cd6e8fb77df6ce4c72dcd95e56
```

The count is an exhaustive result, not a sample: both passes visit all 3628800 bijections (`python3 -I -c` printed `3628800` for `math.factorial(10)`). The "set sha256" is the hash of the sorted list of stable matchings written one per line; it equals the sha256 of matchings.txt, so the saved list is byte for byte the set my programs find.

The explicit list:

```
$ python3 -I work/my_check.py list claim/object.prefs claim/matchings.txt
list file: bytes=21168 sha256=7789de1b374e2c76c5d64b366a93a901a9f5e1cd6e8fb77df6ce4c72dcd95e56 CR bytes=0 LF bytes=1008 ends with LF=True
bytes other than digits, space, LF: 0
lines=1008 malformed or not a permutation=0 unstable by the literal definition=0 distinct=1008 sorted ascending=True
all-bijections set: visited=3628800 stable=1008; equal to the set of the list file: True
in list but not stable set: 0; in stable set but not in list: 0
```

Result: the object has exactly 1008 stable matchings. 1008 is greater than 1000.

### Calibration and controls of my own counters

```
$ python3 -I work/my_calib.py claim/tables/oeis_a357271_1.txt claim/calibration/merged
instances in oeis_a357271_1.txt: orders [7, 9, 11, 13, 15]
oeis file: order 7, stated 81: lattice=81 (literal re-check failures 0, rotations 18); backtrack=81 (same set: True); all 5040 bijections=81 (same set: True) -> MATCH
oeis file: order 9, stated 365: lattice=365 (literal re-check failures 0, rotations 32); backtrack=365 (same set: True); all 362880 bijections=365 (same set: True) -> MATCH
oeis file: order 11, stated 1690: lattice=1690 (literal re-check failures 0, rotations 50); backtrack=1690 (same set: True) -> MATCH
oeis file: order 13, stated 7123: lattice=7123 (literal re-check failures 0, rotations 71); backtrack=7123 (same set: True) -> MATCH
oeis file: order 15, stated 27059: lattice=27059 (literal re-check failures 0, rotations 94); backtrack=27059 (same set: True) -> MATCH
merged 3a7359d3: order 15, stated 27510: lattice=27510 (literal re-check failures 0, rotations 94); backtrack=27510 (same set: True) -> MATCH
merged ec9b2daf: order 13, stated 7698: lattice=7698 (literal re-check failures 0, rotations 72); backtrack=7698 (same set: True) -> MATCH
merged 30437fed: order 13, stated None: lattice=9836 (literal re-check failures 0, rotations 72); backtrack=9836 (same set: True) -> n/a
merged ed514711: order 15, stated 30362: lattice=30362 (literal re-check failures 0, rotations 95); backtrack=30362 (same set: True) -> MATCH
MY CALIBRATION: all agree
$ python3 -I work/my_negative.py claim
order-4 Latin-square instance: lattice/backtrack/all 24 = (10, 10, 10) (10 expected)
identical lists of order 4: lattice/backtrack/all 24 = (1, 1, 1) (1 expected)
malformed instance: refused (list 2 is not a permutation of 1..4: [1, 1, 4, 3])
object: (1008, 1008); 180 instances obtained by exchanging two neighbouring entries of one list: count differs from 1008 in 172, largest count among them 1008, smallest 832
list lines with the first two entries exchanged: 144 tried, 144 either rejected by the literal test or equal to another listed matching
MY CONTROLS: pass
```

(The merged file with 9836 carries no count in its text, hence "stated None"; 9836 is the value TABLE_RECORD.md and PREREG.md give for it.)

## 3. The bar, read from the saved files

```
$ python3 -I work/my_tables.py claim
rows in TABLE_RECORD.md: 5
  tables/oeis_A357271.html: recorded HTTP 200, recorded sha256 5afe8f776f90b50b, file sha256 equal: True
  tables/oeis_b357271.txt: recorded HTTP 200, recorded sha256 0d0e95042f30b2f8, file sha256 equal: True
  tables/oeis_a357271_1.txt: recorded HTTP 200, recorded sha256 95735e185c5435e7, file sha256 equal: True
  tables/oeis_A069156_text.txt: recorded HTTP 200, recorded sha256 a0b564cfb51317f9, file sha256 equal: True
  tables/oeis_A371810_text.txt: recorded HTTP 200, recorded sha256 fb71c17c72ac94a4, file sha256 equal: True
files in tables/ not in the record: []; in the record but absent: []
A357271 data line: 28 terms, term 10 = 1000
A357271 terms 1..10: [1, 2, 3, 10, 16, 48, 71, 268, 330, 1000]
A357271 comment(s) with 'conjectured to be exact': [", also from Thurber's Appendix C, which uses only the first column, making for looser bounds for n &gt; 11. a(6), a(8), a(10), a(12), and a(16) are also conjectured to be exact."]
A357271 page title: ['A357271 - OEIS']
b-file lines whose index is 10: ['10 1000']
b-file equals the data line term by term: True
A069156 term 10 = 1000; A371810 term 10 = 656
orders of the instances in the linked file (lines 'n = ..;'): [7, 9, 11, 13, 15]; order 10 present: False
lower bounds stated in the linked file: [('7', '81'), ('9', '365'), ('11', '1690'), ('13', '7123'), ('15', '27059')]
largest value for n = 10 over these tables: 1000
values used for the parts: {1: 1, 2: 2, 3: 3, 4: 10, 5: 16, 6: 48, 7: 85, 8: 268, 9: 365}
partitions of 10 with at least two parts: 41; largest product: 536 with parts [8, 2]
MY TABLE CHECK: consistent with the claim
```

Every value TABLE_RECORD.md gives for n = 10 is in the saved files as stated, and the five recorded hashes match the files.

Extra cross-checks against the live sources (not required by my instruction; one plain `curl` each, at `Sat Nov 28 05:50:47 UTC 2026` and after):

- the b-file of A357271 fetched live: `http=200`, sha256 `0d0e95042f30b2f8be60174047a5a03ea45bf70203d39e40b1665d0085b32b4a`, identical to tables/oeis_b357271.txt; its line 11 reads `10 1000`;
- the record repository named in CLAIM.md, through the public GitHub API: the folder of merged results for this target lists four directories and nothing else (`http=200`); pull request 1256 reads `'state': 'open', 'merged': False, 'draft': True, 'created_at': '2026-11-27T10:06:16Z'`; the head of main is `0275a5cad67695986f880918b9dd80022d4402c2 2026-11-28T00:16:49Z`, the commit TABLE_RECORD.md pins;
- bank/targets.json at that commit: `field 'success_criterion': 1368 characters; found verbatim in CLAIM.md: True; in PREREG.md: True`.

## 4. The author's commands (REPRODUCE.md), run on a copy of the claim folder

Sections 1 and 2, output exactly as expected in REPRODUCE.md, each with `exit=0`:

```
n=10 stable_matchings=1008
order 10: 43 rotations, 1008 down-sets
order 10: 3628800 perfect matchings visited, 1008 of them stable
list check: 1008 lines, 0 rejected, 1008 distinct stable matchings
stable pairs: 96; lengths of the men's stable lists: [8, 8, 10, 10, 10, 10, 10, 10, 10, 10]
B1  direct sum: stable-pair graph is connected -> ruled out
B2w weak twin test: men without a twin 0, women without a twin 0 -> present (proves nothing, see the docstring)
B2a doubling H[K2] (consistent adjacent couples on both sides): ruled out
B2b product K2[H] (stable lists split half and half by a 2-colouring, both sides): ruled out
```

Section 3: 18 lines beginning with `ok`, none with `FAIL`, last line `CALIBRATION PASS`, `exit=0`; among them `ok   random instances of orders 2..8: 2800 trials, 2000 also against a pass over all n! matchings (orders 2..6), 0 disagreements, largest count seen 9`. The two negative cases:

```
n=4 stable_matchings=1
MISMATCH: expected 10
exit=1
MALFORMED: list line 2 is not a permutation of 1..4
exit=1
```

Section 4: first line `1. direct sums: largest product of best known values over partitions of 10 = 536 (parts [8, 2])`, last line `CLOSURE AUDIT: largest composition value evaluated = 920`, `exit=0`; H[K2] gives 920 for eleven words and 880 for word 4, K2[H] gives 512 for all twelve.

Section 5: printed `IDENTICAL` (sha256 of the rebuilt lists and of the lists of object.prefs, both `ec06fbc02d54b3e6f7d3a184e729341992acba07010a2dfc9f28e0e17bd145d8`).

Section 6 (optional replay of the search): not attempted, there is no C++ compiler on the PATH of this environment (`which` found no g++, clang++, gcc or cl). I read how-built/sa2.cpp: its generator is seeded from the command line and it reads no seed file in the command of REPRODUCE.md. That the object was found this way is therefore not something I confirmed; nothing below depends on it.

Hashes named in PREREG.md: checkers/enum_count.py `b43839e533bcb3882a8aa801b4c342fa6200f2aeb6c600ed9443e0ac56e1ac5a` and checkers/rotation_count.py `bb37458696bd861cc4149952147873d47845c0cd19c7b91688d0a41971bc6056`, both equal to the files in the package.

After reading the author's programs: the three counters compute their results (no stored answers), they share no code with each other, and none of my programs shares code with them.

## 5. Proof steps re-derived

**The word.** With my own reading of how-built/word.txt (man i starts with woman i; an op moves each named man to the woman held by the next one, cyclically):

```
word of the object: 43 ops; matchings on its chain 44, distinct 44, unstable in object.prefs 0; steps that are eliminations of one exposed rotation 43; first = man-optimal True; last has no exposed rotation True
instance rebuilt from the word by my own reading equals object.prefs: True
```

So the word is a chain of 44 stable matchings from the man-optimal one to one with no exposed rotation, each step one rotation, which agrees with the 43 rotations both the author's counter and mine report.

**Direct sums.** 41 partitions of 10 into at least two parts; largest product of the best known values 536 (parts 8 and 2), as in the claim. I took the same part values as the claim (data line of A357271, the linked file, and 85 for order 7 as named in the bank entry).

**Products with the order-2 instance.** I wrote my own lexicographic product (work/my_closure.py) and rebuilt the twelve order-5 instances from the words myself. For each of the twelve: the order-5 instance has 16 stable matchings by three of my counters; my product lists equal the files the author's program wrote; and each of the 24 products was counted by lattice, by backtrack and by a full pass over all 10! bijections. Lines for words 1 and 4 (the other ten read like word 1):

```
  word  1: order-5 lattice/backtrack/all 120 = 16/16/16 (same lists as the author's file True) | H[K2] lattice/backtrack/all 10! = 920/920/920, sets equal True, same lists as the author's file True | K2[H] lattice/backtrack/all 10! = 512/512/512, sets equal True, same lists as the author's file True
  word  4: order-5 lattice/backtrack/all 120 = 16/16/16 (same lists as the author's file True) | H[K2] lattice/backtrack/all 10! = 880/880/880, sets equal True, same lists as the author's file True | K2[H] lattice/backtrack/all 10! = 512/512/512, sets equal True, same lists as the author's file True
distinct order-5 tables: 12; largest product count over these words: 920
MY CLOSURE CHECK: consistent with the claim (largest evaluated value below 1008)
```

A spot check of my own beyond the twelve words (a sample with a fixed seed; it proves nothing about all compositions and I do not count it as more than that):

```
$ python3 -I work/my_sample.py 20000 150
random order-5 words drawn: 20000; stable-matching counts seen (count: words): {5: 3, 6: 67, 7: 1029, 8: 1940, 9: 2752, 10: 2998, 11: 3155, 12: 2579, 13: 1855, 14: 2096, 15: 831, 16: 695}
largest order-5 count seen: 16
distinct order-5 tables with 16: 319; with 10..15: 11060
order-5 tables with 16 stable matchings, 150 evaluated: H[K2] counts (count: tables) {880: 33, 920: 117}; K2[H] counts {512: 150}
disagreements between my two counters on the products: 0
largest product count in this sample: 920 (the claimed value is 1008)
```

(One long line of that output, the counts for the 150 tables with 10 to 15 stable matchings, is left out here; its largest H[K2] count is 848 and its largest K2[H] count is 536.)

**Not a composition.** My own tests, from work/my_check.py `structure` and work/my_modules.py:

```
stable matchings (all bijections visited=3628800): 1008
stable pairs: 96
lengths of the men's stable lists: [10, 10, 10, 10, 10, 10, 10, 10, 8, 8]
lengths of the women's stable lists: [10, 10, 8, 10, 8, 10, 10, 10, 10, 10]
connected components of the stable-pair graph: 1
literal direct-sum splits (both blocks closed on top of all four groups of lists): 0
common intervals of women, read in the men's lists: full lists 2 [[7, 8], [9, 10]]; stable lists 2 [[7, 8], [9, 10]]
  women, read in the men's lists, stable lists: half/half splits with at most one colour change per list: 0 of 126; pairings with twins adjacent wherever both occur: 0 of 945
  women, read in the men's lists, full lists: half/half splits: 0 of 126; pairings with twins adjacent in every list: 0 of 945
common intervals of men, read in the women's lists: full lists 3 [[1, 6], [7, 8], [9, 10]]; stable lists 3 [[1, 6], [7, 8], [9, 10]]
  men, read in the women's lists, stable lists: half/half splits with at most one colour change per list: 0 of 126; pairings with twins adjacent wherever both occur: 0 of 945
  men, read in the women's lists, full lists: half/half splits: 0 of 126; pairings with twins adjacent in every list: 0 of 945
```

```
$ python3 -I work/my_modules.py claim/object.prefs
common intervals of women: [[7, 8], [9, 10]]
common intervals of men: [[1, 6], [7, 8], [9, 10]]
maximal ones overlap: women False, men False
  men 1 and 6 (common interval [1, 6]): same order of the other side's blocks: False
  men 7 and 8 (common interval [7, 8]): same order of the other side's blocks: False
  men 9 and 10 (common interval [9, 10]): same order of the other side's blocks: False
  women 7 and 8 (common interval [7, 8]): same order of the other side's blocks: False
  women 9 and 10 (common interval [9, 10]): same order of the other side's blocks: False
pairs tested: 5; pairs that could lie in one block of a block composition: 0
```

What these establish:

- Direct sum: in a direct sum no stable pair joins the two parts; the stable-pair graph of the object has 1 component, so it is not a direct sum, whatever the entries outside stable pairs are.
- K2[H] (blocks of 5): every list of a product with blocks of 5 is one block followed by the other, so restricted to stable partners it changes colour at most once. No half and half split of the women (0 of 126) or of the men (0 of 126) has that property, on the stable lists or on the full lists.
- H[K2] (blocks of 2): every list of such a product keeps the two members of a block adjacent, so two twins that are both stable partners of a person are adjacent in that person's stable list. No pairing of the women (0 of 945) or of the men (0 of 945) has that property.
- Blocks of any sizes: a block of a block composition is a set that is consecutive in every list of the other side, and two persons of one block rank the other side's blocks in the same order. The only sets of 2 to 9 persons consecutive in every list are the pairs shown, and in none of them do the two members agree on the order of the other side once the pairs are contracted. So the object has no block of two or more persons at all: it is not a direct sum, a lexicographic product, or any other substitution of smaller instances into blocks, with equal or unequal block sizes.

My half/half and twin tests answer as they should on known products (work/claim_copy/closure/out, built by the author's program and equal to my own products): on order5_01_H_K2 and order5_04_H_K2 the twin test finds `1 of 945` on both sides and the half/half test `0 of 126`; on order5_01_K2_H and order5_04_K2_H the half/half test finds `1 of 126` on both sides and the twin test `0 of 945`.

A remark on the author's tests: B2a and B2b in checkers/blocks_and_lists.py rest on a property the docstring asserts without proof (a man has both copies of a woman as stable partners, or neither; the same stable partners in both copies of H). The program validates it only on the 24 products of the audit. My tests above do not need that property and reach the same conclusion, so the step holds.

## 6. Determinism

I ran my seven `my_check.py` sub-commands twice and the author's commands of sections 1, 2, 4 and 5 twice, and compared the complete outputs:

```
5a6ec9731ae5db859050395396223e8679c195d40392803609c4595420d62e32 *work/out_mine_run1.txt
5a6ec9731ae5db859050395396223e8679c195d40392803609c4595420d62e32 *work/out_mine_run2.txt
20a95aab1f1364d5a26a69bef4527683683bbe2d6265b29fa1ac15b2463fa9dc *work/out_theirs_run1.txt
20a95aab1f1364d5a26a69bef4527683683bbe2d6265b29fa1ac15b2463fa9dc *work/out_theirs_run2.txt
MINE_SAME
THEIRS_SAME
```

The output of checkers/calibrate.py hashed to `4eeba3a7433c7fcfefaceb11d8139f79afcd3e11c2783cdfdee96ef7cdf8869d` on two separate runs. My calibration, sample, closure and block programs were each run twice more with the complete output saved, and the two outputs of each are identical:

```
196e16218f2383790fa2093cfb1711d02af4484f071770c35befb687cafc83ac *work/out_calib_run2.txt
196e16218f2383790fa2093cfb1711d02af4484f071770c35befb687cafc83ac *work/out_calib_run3.txt
e4ef81053feff91d1392ec7d56a4c2e2ea29761324668a20a7c4837487982099 *work/out_sample_run2.txt
e4ef81053feff91d1392ec7d56a4c2e2ea29761324668a20a7c4837487982099 *work/out_sample_run3.txt
8f3c85818d0cda2b1695d42fdeb78287046a3200ae72e51bbdd78701e28ba7ec *work/out_closure_run2.txt
8f3c85818d0cda2b1695d42fdeb78287046a3200ae72e51bbdd78701e28ba7ec *work/out_closure_run3.txt
dc4b04f6fe86943471f907776dd5027423f39c4b9a05ccedcad147930016a5d4 *work/out_modules_run1.txt
dc4b04f6fe86943471f907776dd5027423f39c4b9a05ccedcad147930016a5d4 *work/out_modules_run2.txt
```

(These reruns ended at `Sat Nov 28 05:58:21 UTC 2026`.) No non-determinism seen. claim/ was not modified (0 files newer than my first program; object.prefs and matchings.txt hash as at the start).

## 7. Mismatches, missing items, limits

No mismatch between the claim and anything I computed.

Notes that do not change the verdict:

1. The line "lengths of the men's stable lists: [8, 8, 10, ...]" printed by checkers/blocks_and_lists.py is sorted. In the order of the men the lengths are [10, 10, 10, 10, 10, 10, 10, 10, 8, 8]: the two short lists belong to men 9 and 10. The label does not say the list is sorted.
2. PREREG.md cites a file `checker/calibration_output.txt` by sha256 (beginning 33997eb5). That file is not in the package and is not listed in the file table of CLAIM.md, so this one hash cannot be checked. The calibration itself re-runs and passes (section 4), and its values are the ones PREREG.md lists. PREREG.md and some docstrings write `checker/` where the package has `checkers/`.
3. Section 6 of REPRODUCE.md was not run (no compiler). The provenance of the object (found by simulated annealing, before the run) is taken from the claim, not confirmed by me.
4. Limits that the claim states itself and that I did not go beyond: the compositions evaluated are the direct sums and the two lexicographic products of order-5 instances with the order-2 instance; "the other composition rules of Thurber (2002) were not re-evaluated". My re-derivation covers exactly the evaluated ones in full (41 partitions; all 24 products, each over all 10! bijections) plus a labelled spot check. I cannot say from the saved files that no composition rule of Thurber, applied to instances published since, reaches 1008. Likewise "the best value known" is confirmed here against the saved tables, the live b-file and the record repository, not against the whole literature.
5. The object is not a block composition, but it is close to a doubling in appearance: women 7, 8 and 9, 10, and men 1, 6, 7, 8 and 9, 10 form adjacent pairs in every list of the other side. The tests above show these pairs do not extend to a product structure.

## 8. Verdict

Confirmed from the saved files, by my own programs written from the definition: object.prefs has the stated sha256, is a valid instance of order 10, and has exactly 1008 stable matchings (two full passes over all 3628800 bijections, a backtracking count and a rotation-elimination count agree, and matchings.txt is exactly that set); the saved tables give 1000 for n = 10, with a(10) among the terms the A357271 page calls conjectured exact; 1008 is strictly greater than 1000; the composition values of the claim (536, 920, 880, 512) reproduce; the object is not a direct sum or a product in blocks; every command of REPRODUCE.md that I could run gives the expected output, twice.

pass: true
