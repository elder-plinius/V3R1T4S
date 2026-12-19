# PREREG: stable-marriage-max-stable-matchings, cell n = 10, second run

Frozen at 2026-11-29T02:12:29Z (`date -u` printed "Sun Nov 29 02:12:29 UTC 2026" immediately before this file was
written).

## What is being frozen, and what this pre-registration cannot be

This is not a pre-registration of a discovery, and it is not written in ignorance of the results. Stated plainly:

- The object was found before any kit run, in an earlier free-form session.
- A first run on this cell (2026-11-28-0502) counted the object at 1008 and ended PROMISING: its CRITERION skeptic
  did not pass it because the composition rules of Thurber (2002), which the criterion names as part of the
  bar, had been evaluated by nobody.
- Since then a person opened two sources in a browser and handed them over (received 2026-11-29T00:17Z): the
  paper of Thurber (PDF, sha256 f89d03438fe05f7ea83384a687528c0727fb77472219238d6e22738793dd9731) and two
  screenshots of the poster of Haselman, Rockwell, Eilers and Marks (2025).
- Between the two runs a subagent implemented Thurber's constructions from the paper, reproduced his Table 3,
  and evaluated them at order 10. The main session has read its results (largest order-10 value: 1000). They
  are known as this file is written.

What this file freezes is therefore only the rule by which this run and its panel judge the claim. The panel
is three new fresh contexts; nothing from the first run's panel is reused as a verdict.

Object: `object.prefs`, sha256 39a0719f980e99a55b830a1b6b8059db8ee8b9358ef7c12c8d6573a7647bfd79. It is also the object
of the unmerged pull request 1256 of the record repository, opened on 2026-11-27 from the account of this
workspace's human.

## Criterion (verbatim from the bank entry stable-marriage-max-stable-matchings)

Success means explicit preference lists for some n >= 6 (n men and n women, each list a permutation of the other side) whose number of stable matchings, counted exactly by two independent methods that agree, is STRICTLY GREATER (direction: max) than the best known value for that n at verification time. The best known value is the composition closure, not the A357271 data line (which is stale: its odd terms predate the Ong et al. file and its even terms predate composing those instances): the largest count over every instance published for that n (the A357271 data line and its linked file a357271_1.txt, any other OEIS entry or b-file, any paper or preprint, M. Jo's order-7 instance) or merged into this repository (known-knowns/, TROPHY_CASE.md), AND over every composition of such instances (doubling, i.e. the lexicographic product with Knuth's order-2 instance, other products, and Thurber's compositions). The claim must say whether its object is a composition and name its parts; a composition of known instances alone is not a claim. Values in unmerged pull requests are not bars, since they can move without anything being published. One cell per claim. A count above a value conjectured exact on A357271 (n = 6, 8, 10, 12, 16) would refute that conjecture and needs an extra independent recount. Submitting a new value to OEIS is an action for a human.

## Checkers that judge the count

1. `checker/enum_count.py`, sha256 b43839e533bcb3882a8aa801b4c342fa6200f2aeb6c600ed9443e0ac56e1ac5a.
2. `checker/rotation_count.py`, sha256 bb37458696bd861cc4149952147873d47845c0cd19c7b91688d0a41971bc6056.
3. Extra independent recount (the cell is conjectured exact): `naive_all_perms.py`, a pass over all 10! perfect
   matchings.

Calibrated again in this run before this file (checker/calibration_output.txt, sha256
e88e512862134019c958beeba2211c78fbc9edea4a08d10d527d89d348ca33e9): 81, 365, 1690, 7123, 27059 and 7698, 9836, 27510, 30362.

## Thresholds

Let C be the count. The claim holds only if all of these hold:

- T1. The file is 10 + 10 permutations of 1..10.
- T2. Checkers 1, 2 and 3 report the same C, when rerun in this run.
- T3. C >= 1001: strictly greater than every value read for n = 10 by the scout of this run (A357271 data line
  and b-file, A069156; the poster's formula applies to odd orders only and gives no order-10 value).
- T4. Composition closure. With Thurber's paper read, the following are computed in this run by rerunning the
  programs of the audit, and each must stay strictly below C:
  (a) every construction of Thurber that yields order 10, with his own parts: 10cross, G(8) x G(2), 6cross x G(4),
      DS(3) x G(4), H(7) x S(3), H(9) x G(1), H5pf2, and the Theorem 2 layout for every split of 10;
  (b) the same constructions with today's published parts wherever a part of order 7 or 9 enters (the order-7
      instances with 85 and 81, the order-9 instance with 365);
  (c) the formulas of Theorem 2, Theorem 9 and section 11 with today's best published values, including the
      poster's 388 for order 9 (its instance is not available; only the formula can use it);
  (d) doubling (H5pf2) maximised by search over order-5 pseudo-Latin matrices, and direct sums.
  The implementation counts only if it first reproduces Thurber's Table 3 (h(1..23) and the other column).
  If any value in (a) to (d) is >= C, the claim is void.
  Limits to be stated in the claim: values under (d) and any "searched" value are search results, not proven
  maxima; the poster's order-9 and order-11 instances are not available as objects; where the paper leaves a
  choice open (the permutation that makes H1, the rows taken by a partial copy) the audit reports his choice
  and the best over all single row or column permutations.
- T5. The object is not an output of Thurber's rules and not a composition: (i) every instance his sections 3
  to 11 produce is pseudo-Latin, and the object's full lists must fail the pseudo-Latin representability test;
  (ii) its stable-pair graph must be connected (not a direct sum); (iii) the tests B2a and B2b of the first run
  (not a lexicographic product with the order-2 instance, in either order) must still rule both out.
  A limit known in advance and to be stated: (i) excludes the object as written (and any relabelling of it); it
  does not exclude that some pseudo-Latin instance has the same stable matchings.
- T6. Table access: every table value read by one honest request with HTTP 200. The two sources that refuse
  automated requests were read by a person in a browser; no block was bypassed.

If the panel does not pass the claim, the outcome is PROMISING again, and that is an acceptable outcome.

## Null design

null_test: not needed because the result is an explicit object checked by a deterministic exact counter against a table value

Nothing is sampled for the count. The searches in T4 are labelled as searches.
