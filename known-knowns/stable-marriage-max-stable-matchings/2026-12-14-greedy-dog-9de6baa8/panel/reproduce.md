# REPRODUCE verdict, cell n = 11 (claimed 1883 against the published 1854)

context: subagent started through the Claude Code Agent tool with a fresh context, given only a copy of claim/ and the kit's REPRODUCE instruction. I read claim/CLAIM.md and claim/REPRODUCE.md, read the rebuilding rule of tables/zenodo_24671970_package/tools/rebuild_from_word.py as data, and wrote and tested my own counters before opening or running anything in claim/checkers, claim/thurber or claim/how-built.

## Definition used

"A matching M of n men and n women (complete strict preference lists) is unstable if there are a man m and a woman w, not matched to each other in M, who each prefer the other to their partner in M; otherwise M is stable" (Gale and Shapley, 1962; the same wording appears in the Zenodo README: "a man and a woman block a matching if each prefers the other to the partner the matching gives; a matching is stable if no pair blocks it").

## Own code (work/mine.py and helpers, Python standard library only)

- Counter A: depth-first search over the men with a bitmask of forbidden pairs. Two disjoint pairs (i,w), (j,v) are declared incompatible iff (i,v) or (j,w) blocks; a perfect matching is stable iff its couples are pairwise compatible (a blocking pair (m,w) is always witnessed by the couple of m and the couple of w).
- Counter B: depth-first search over the women, assigning men, testing blocking pairs directly with rank arrays against the partial matching (no conflict table; different side, different code path).
- Counter C: all n! permutations, each tested directly against the definition (no pruning across matchings).
- Rebuilder: implements the rule printed in the Zenodo package (start: man i holds woman i; an event exchanges women, cyclically for longer events; skipped if a man would receive a woman he held before; men rank women in the order held, women rank holders in reverse order, never-met agents last by number).
- Tests (work/test_small.py): Knuth's order-4 instance gives 10 with A, B and C; 2x2 hand cases (2 and 1); 600 random and Latin-type instances of orders 1..7 with A = B = C on every one, and every matching listed by A passes the direct test and is distinct.

## Results of own code

| check | result |
|---|---|
| sha256 of object.prefs | 9de6baa8e3d9252d4577002b91836f671c3f4abe182e7118d00f0379ead0f8f1 (matches the claim) |
| sha256 of tables/zenodo_24671970_package/instances/cert_n11_1854.txt | 71ed357d0159b496929332477a75be04616079b8670642c100b606a4db810807 (matches the claim) |
| object.prefs: 22 lists, every list a permutation of 1..11 | True |
| object, counter A / B / C | 1883 / 1883 / 1883 (C: 39916800 perfect matchings tested, 93 s) |
| matchings.txt | 1883 lines, 1883 distinct, every line stable by the direct test, set equal to the set enumerated by counter A |
| published 1854 instance (parsed from the 0-based file myself), lists are permutations | True |
| published instance, counter A / B / C | 1854 / 1854 / 1854 (C: 39916800 tested, 111 s) |
| published word (52 events) rebuilt by my rebuilder equals the published lists | True |
| object's word how-built/word.txt (53 events) rebuilt by my rebuilder equals object.prefs | True |
| object stable pairs; men's stable-list lengths; stable-pair graph | 117; [10,10,10,10,11,11,11,11,11,11,11]; connected |

Single-event edits of the published word, complete (work/edits.py, own rebuilder and counter A; 32 s):
replacements of one exchange by another pair 2808 words, largest 1854 (1 equal 1854); deletions 52, largest 1834; insertions at every position of every pair 2915, largest 1854 (1913 equal 1854); swaps of adjacent events 51, largest 1854 (40 equal 1854); 0 words above 1854.

Transpositions of the published lists, complete: 1210 single transpositions inside one list, largest 1854, 14 equal 1854, 0 above; then every single transposition after each of these 14 (16940), largest 1854 (210 equal), 0 above (701 s, slowed by parallel runs).

Since the object counts 1883 and the published instance 1854 (by three own counters each), the object is not a relabelling of it.

## Claim's own commands, rerun on copies in work/

Sections 1, 2, 3, 4, 5, 6 (poster_instances, validate_B, fixed_constructions_11 only), 7, 8, 9 (poster_formula only) and 10 (rebuild and compare_words, not the C++ replay) of claim/REPRODUCE.md. Every output was compared with its file in claim/records/ (after removing carriage returns). Differences found, all of them timing figures or wrapper lines:
- records/zenodo_word.txt: "(10 s)" in the record, "(16 s)" here; records/zenodo_lists.txt: "(21 s)" in the record, "(42 s)" here (machine load from my parallel runs).
- every record has extra `$ date -u`, command, `exit status: 0` lines; records/calibration_output.txt additionally holds runs of the three files in checkers/cases/, which I ran separately with the same output (1 and 0 rotations; MALFORMED twice; 10 and 6 rotations).
- section 1: the naive_all_perms.py command of the author was not rerun (my own full pass replaced it); the other outputs equal records/recount.txt line for line.
No other difference. Key outputs here: 1883, 53 rotations; 1854, 52 rotations; 420 and 1008 for the other Zenodo instances; SAME FILE; CALIBRATION PASS; word edits largest 1854 and list edits largest 1854; compositions up to 1086 and 958; h values reproduced 23 of 23; largest construction 1253; restrictions 1080 and 1232; largest single transposition of a published order-11 instance 1790; full lists NOT representable, completion with the same 1883 matchings; IDENTICAL; SAME WORD; 2*1000 - 210 = 1790.

## What I verified with my own code, what only with the author's, what not

- Own code: hash; permutation check; 1883 for the object (three counters) and equality with matchings.txt; 1854 for the published instance (three counters); the rebuilding rule on both words; all single-event edits of the published word and all one- and two-move transposition edits of its lists (complete, not sampled); stable pairs and connectivity; not a relabelling.
- Author's code only (reran, output equal to the records): counts 420 and 1008; calibration; compositions with the Zenodo parts; Thurber constructions and Table 3 validation; poster instance 1790 and poster formula; restrictions of order-12 and order-13 instances; transpositions of the 1790, 1690, 1231 instances; pseudo-Latin tests; the B2 product tests; rotation counts.
- Not checked: the 9-minute (H1, H2) scans and the 240/480-second searches of records/first_run/ (not rerun); the C++ search replay (no compiler); the literature/novelty survey and the date the object was found; whether the author's Thurber implementation is a correct reading of the paper; two-event edits of the word (not claimed either).

pass: true
