# PREREG: stable-marriage-max-stable-matchings, cell n = 11, second run

Frozen at 2026-12-14T23:22:15Z (`date -u` printed "Mon Dec 14 23:22:15 UTC 2026" immediately before this file was
written).

## What is being frozen, and what this pre-registration cannot be

This is not a pre-registration of a discovery, and it is not written in ignorance of the results. Stated plainly:

- The object was found before any kit run, in an earlier free-form session.
- A first run on this cell (2026-12-14-2231, the same day) counted the object at 1883 with five programs,
  replayed its search to the same word, and evaluated the constructions of Thurber (2002), restrictions of
  published instances of orders 12 and 13 and single transpositions of the 1790 and 1690 instances. Its panel
  passed 3 of 3, but its NOVELTY skeptic found a published order-11 instance with 1854 (Zenodo record 24671970,
  T. Atashbar, created 2026-11-30) that the scout had missed, and its CRITERION skeptic found 1328 for a
  composition the claim had reported at 1253. The gate ended at PROMISING.
- Known as this file is written, from that run and its panel: every count of the first run; that the NOVELTY
  skeptic counted the Zenodo instance at 1854, that no single transposition of it and no two-move edit through
  its 14 equal-valued neighbours exceeds 1854 by that skeptic's program, and that the object is not a
  relabelling of it; the scans over (H1, H2) made by the CRITERION skeptic and, after the panel, by the main
  session (largest 1328).
- NOT known as this file is written: the count of the Zenodo instances by this workspace's calibrated counters;
  the result of any edit of the published word of the 1854 instance; the count of any composition with the
  order-9 instance with 420 or with the published order-10 instance with 1008. None of these has been run.

What this file freezes is the rule by which this run and its panel judge the claim. The panel is three new
fresh contexts; nothing from the first run's panel is reused as a verdict.

Object: `object.prefs`, sha256 9de6baa8e3d9252d4577002b91836f671c3f4abe182e7118d00f0379ead0f8f1 (order 11).

## Criterion (verbatim from the bank entry stable-marriage-max-stable-matchings)

Success means explicit preference lists for some n >= 6 (n men and n women, each list a permutation of the other side) whose number of stable matchings, counted exactly by two independent methods that agree, is STRICTLY GREATER (direction: max) than the best known value for that n at verification time. The best known value is the composition closure, not the A357271 data line (which is stale: its odd terms predate the Ong et al. file and its even terms predate composing those instances): the largest count over every instance published for that n (the A357271 data line and its linked file a357271_1.txt, any other OEIS entry or b-file, any paper or preprint, M. Jo's order-7 instance) or merged into this repository (known-knowns/, TROPHY_CASE.md), AND over every composition of such instances (doubling, i.e. the lexicographic product with Knuth's order-2 instance, other products, and Thurber's compositions). The claim must say whether its object is a composition and name its parts; a composition of known instances alone is not a claim. Values in unmerged pull requests are not bars, since they can move without anything being published. One cell per claim. A count above a value conjectured exact on A357271 (n = 6, 8, 10, 12, 16) would refute that conjecture and needs an extra independent recount. Submitting a new value to OEIS is an action for a human.

## Checkers that judge the count

1. `checker/enum_count.py`, sha256 b43839e533bcb3882a8aa801b4c342fa6200f2aeb6c600ed9443e0ac56e1ac5a.
2. `checker/rotation_count.py`, sha256 bb37458696bd861cc4149952147873d47845c0cd19c7b91688d0a41971bc6056.
3. Additional: `naive_all_perms.py`, a pass over all 11! = 39916800 perfect matchings (run again in this run).

Calibrated again in this run before this file (checker/calibration_output.txt, sha256
878607da370abd9c64f548dcf394bae8959038ab5a21f33c8f12b7087c904cfb).

## Thresholds

Let C be the count of the object. The claim holds only if all of these hold:

- T1. The file is 11 + 11 permutations of 1..11.
- T2. Checkers 1, 2 and 3 report the same C when rerun in this run.
- T3. C >= 1855: strictly greater than every value read for n = 11 (Zenodo record 24671970: 1854; poster 1790;
  linked instance file 1690; A357271, its b-file and A069156: 1231; A371810: 1044). The Zenodo instance must
  itself be counted by checkers 1 and 2 in this run; if they give more than 1854 for it, that number is the bar.
- T4. Composition closure. Each of the following, computed in this run, must stay strictly below C:
  (a) to (d) of the first run's pre-registration, rerun (Thurber's constructions of order 11 with his parts and
      with the parts published since; Theorem 2 layouts; direct sums and formulas; every restriction of the
      available instances of orders 12 and 13; every single transposition of the 1790 and 1690 instances);
  (e) with the parts of the Zenodo record: the order-9 instance with 420 composed with G(2) in the section 7
      layout for every pair (H1, H2) of row x column permutations of G(2), and in the Theorem 2 layout; the
      published order-10 instance with 1008 composed with G(1) in both layouts; the direct sums 420 x 2 and
      1008 x 1;
  (f) edits of the lists of the 1854 instance: every single transposition of two entries inside one list
      (1210), and every such transposition applied after each equal-valued one (two moves);
  (g) edits of the published word of the 1854 instance (52 exchanges of two men), rebuilt by the rule printed
      in the Zenodo package (an event is skipped if a man would receive a woman he has held before): every
      replacement of one exchange by another pair of men, every deletion of one exchange, every insertion of
      one exchange at any position.
  The scans over (H1, H2) for the other compositions are carried over from the first run as its records, with
  their dates, and are labelled as such: exhaustive for the corners of order 4 (at most 1256), searches for the
  corners of order 5 (at most 1328).
  The implementation of Thurber's constructions counts only if it reproduces his Table 3 again in this run.
  If any value in (a) to (g) is >= C, the claim is void. In particular: if one edit of the published 1854
  instance or of its word reaches C, the object is within what a local polish of a published object gives, and
  no claim is made.
  Limits to be stated in the claim: "every composition" and "every edit" mean the families listed here;
  searched values are search results; the literature check is a sample (the first run's scout missed a
  publication that was two weeks old).
- T5. The object is not a composition, not an output of Thurber's rules and not a relabelling or side swap of
  a published order-11 instance: (i) full lists not pseudo-Latin representable (limit as in the first run);
  (ii) stable-pair graph connected; (iii) 11 is prime; (iv) its count differs from that of every published
  order-11 instance, so it is isomorphic to none.
- T6. Table access: every table value read by one honest request with HTTP 200. The two sources that refuse
  automated requests were read by a person in a browser; no block was bypassed.
- T7. Not a threshold, reported: the replay of the search in the first run (same word at the fourth restart,
  from random starts, no seed file) is cited as its record and not repeated.

If the panel does not pass the claim, the outcome is PROMISING again, and that is an acceptable outcome.

## Null design

null_test: not needed because the result is an explicit object checked by a deterministic exact counter against a table value

Nothing is sampled for the count. Searches are labelled as searches.
