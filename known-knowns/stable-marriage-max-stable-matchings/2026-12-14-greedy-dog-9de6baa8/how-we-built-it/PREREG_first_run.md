# PREREG: stable-marriage-max-stable-matchings, cell n = 11

Frozen at 2026-12-14T22:36:06Z (`date -u` printed "Mon Dec 14 22:36:06 UTC 2026" immediately before this file was
written).

## What is being frozen, and what this pre-registration cannot be

This is not a pre-registration of a discovery, and it is not written in ignorance of the count. Stated plainly:

- The object was found before any kit run, in an earlier free-form session, which counted it at 1883. This is
  the first kit run on the cell n = 11.
- The values this object has to beat were read by the scout of this run before this file was written: 1790
  (2025 poster), 1690 (instance file linked from OEIS A357271), 1231 (A357271 data line).
- The implementation of the constructions of Thurber (2002) that this run uses was written by a subagent on
  2026-11-28 for the cells n = 10 and n = 15 and reproduces Table 3 of the paper. The instances of the poster
  were rebuilt from its printed rule in the run 2026-11-29-0240; the order-11 one was counted there at 1790.
- NOT known as this file is written: the count of any construction of order 11 other than the paper's own
  table value 1231, the result of any restriction or transposition of a published instance to order 11, and
  whether the search replays to the same word on this machine. None of these has been run.

What this file freezes is the rule by which this run and its panel judge the claim.

Object: `object.prefs`, sha256 9de6baa8e3d9252d4577002b91836f671c3f4abe182e7118d00f0379ead0f8f1 (order 11).

## Criterion (verbatim from the bank entry stable-marriage-max-stable-matchings)

Success means explicit preference lists for some n >= 6 (n men and n women, each list a permutation of the other side) whose number of stable matchings, counted exactly by two independent methods that agree, is STRICTLY GREATER (direction: max) than the best known value for that n at verification time. The best known value is the composition closure, not the A357271 data line (which is stale: its odd terms predate the Ong et al. file and its even terms predate composing those instances): the largest count over every instance published for that n (the A357271 data line and its linked file a357271_1.txt, any other OEIS entry or b-file, any paper or preprint, M. Jo's order-7 instance) or merged into this repository (known-knowns/, TROPHY_CASE.md), AND over every composition of such instances (doubling, i.e. the lexicographic product with Knuth's order-2 instance, other products, and Thurber's compositions). The claim must say whether its object is a composition and name its parts; a composition of known instances alone is not a claim. Values in unmerged pull requests are not bars, since they can move without anything being published. One cell per claim. A count above a value conjectured exact on A357271 (n = 6, 8, 10, 12, 16) would refute that conjecture and needs an extra independent recount. Submitting a new value to OEIS is an action for a human.

## Checkers that judge the count

1. `checker/enum_count.py`, sha256 b43839e533bcb3882a8aa801b4c342fa6200f2aeb6c600ed9443e0ac56e1ac5a.
2. `checker/rotation_count.py`, sha256 bb37458696bd861cc4149952147873d47845c0cd19c7b91688d0a41971bc6056.
3. Additional, not required by the criterion for this cell (n = 11 is not conjectured exact): `naive_all_perms.py`,
   a pass over all 11! = 39916800 perfect matchings, run with a time cap of 2 hours. If it does not finish, T2
   rests on checkers 1 and 2 and the report says so.

Calibrated again in this run before this file (checker/calibration_output.txt, sha256
ff1ba44adf5fbfcc6c4b5fcee2a204bbf43c4e4206f01b89d29426d1fb57d06a): 81, 365, 1690, 7123, 27059 and 7698, 9836, 27510,
30362; 10; 2; 2800 random instances; known negatives rejected.

## Thresholds

Let C be the count. The claim holds only if all of these hold:

- T1. The file is 11 + 11 permutations of 1..11.
- T2. Checkers 1 and 2 report the same C when rerun in this run (and checker 3, if it finishes, the same C).
- T3. C >= 1791: strictly greater than every value read for n = 11 by the scout of this run (poster 1790, linked
  instance file 1690, A357271 data line and b-file 1231, A069156 1231, A371810 1044).
- T4. Composition closure. Computed in this run, each of the following must stay strictly below C:
  (a) every construction of Thurber that yields order 11, with his own parts: 6cross x H(5) (the entry of his
      Table 3), 10cross x G(1), DS(5) x G(1), H(9) x G(2), G(8) x S(3), H(7) x G(4), DS(3) x H(5), H5pf2 x G(1), and
      the Theorem 2 layout for every split of 11;
  (b) the same constructions with the parts published since, wherever such a part enters: the order-7
      instances with 85 (Jo) and 81 (Ong et al.; poster), the order-9 instances with 365 (Ong et al.) and 388
      (poster, rebuilt), the order-5 instance of the poster as a part; and, although an unmerged pull request
      is not a bar under the criterion, the order-10 instance with 1008 of draft pull request 1288 composed
      with G(1);
  (c) the Theorem 2 formula f(k)(f(n)+1) and the direct-sum products f(a)f(b) with the best values published
      today for every split of 11 (with 1008 for order 10 as well as with 1000);
  (d) trivial edits of published objects: every restriction to order 11 (one man and one woman deleted) of
      the available instances of order 12, every restriction to order 11 (two men and two women deleted) of
      the available instances of order 13 (Ong 7123, merged 7698 and 9836, poster 8048), and every single
      transposition of two entries inside one list of each published order-11 instance (Ong 1690, poster 1790).
  Lexicographic products: 11 is prime, so the only product of order 11 has a factor of order 1 and is the
  other factor itself; nothing to evaluate.
  The implementation counts only if it first reproduces Thurber's Table 3 again in this run (h(1..23) and the
  other column).
  If any value in (a) to (d) is >= C, the claim is void.
  In addition, reported but a search and not a proof: a greedy climb by single transpositions from each of
  the two published order-11 instances (time cap 20 minutes each) and searches over the base part of each
  composition. If a climb from a published instance reaches C or more, no claim is made for this object in
  this run.
  Limits to be stated in the claim: searched values are search results, not proven maxima; where the paper
  leaves a choice open (the permutation that makes H1, the rows taken by a partial copy) the evaluation
  reports his choice and the best over all single row or column permutations; the poster's instances are
  rebuilt from a screenshot of its printed rule and identified by reproducing its formula values.
- T5. The object is not a composition and not an output of Thurber's rules: (i) every instance his sections 3
  to 11 produce is pseudo-Latin, and the object's full lists must fail the pseudo-Latin representability test;
  (ii) its stable-pair graph must be connected (not a direct sum); (iii) 11 is prime (no product).
  A limit known in advance and to be stated: (i) excludes the object as written (and any relabelling of it); it
  does not exclude that some pseudo-Latin instance has the same stable matchings.
- T6. Table access: every table value read by one honest request with HTTP 200. The two sources that refuse
  automated requests were read by a person in a browser; no block was bypassed.
- T7. Not a threshold, reported either way: whether the search source (sa2.cpp, which reads no instance)
  replays to the word of the object on this machine. If it does not, the object is still judged by T1 to T6
  and the report says that the replay differed.

If the panel does not pass the claim, the outcome is PROMISING, and that is an acceptable outcome.

## Null design

null_test: not needed because the result is an explicit object checked by a deterministic exact counter against a table value

Nothing is sampled for the count. The searches in T4 are labelled as searches.
