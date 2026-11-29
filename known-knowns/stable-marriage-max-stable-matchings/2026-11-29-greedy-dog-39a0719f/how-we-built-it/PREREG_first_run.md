# PREREG: stable-marriage-max-stable-matchings, cell n = 10

Frozen at 2026-11-28T05:11:12Z (`date -u` printed "Sat Nov 28 05:11:12 UTC 2026" immediately before this file
was written). Nothing in this run has scored, counted or otherwise evaluated the candidate at this point.

## What is being frozen, and what is not

The candidate object was not found by this run. It was found earlier, in a free-form chat session outside the
V3R1T4S kit, and handed to this workspace as a file together with search sources and notes. Those notes say it
has 1008 stable matchings; the main session of this run knew that number when it wrote this file. A
pre-registration cannot be claimed for the discovery. What this file freezes, before any checker of this run
is run on the candidate, is the rule by which the candidate will be judged in this run.

Candidate file: `object.prefs` of the hand-over material, sha256
39a0719f980e99a55b830a1b6b8059db8ee8b9358ef7c12c8d6573a7647bfd79 (from `sha256sum`). The same file is the
object of the unmerged pull request 1256 of the record repository, opened on 2026-11-27 from the account of
this workspace's human.

## Criterion (verbatim from the bank entry stable-marriage-max-stable-matchings)

Success means explicit preference lists for some n >= 6 (n men and n women, each list a permutation of the other side) whose number of stable matchings, counted exactly by two independent methods that agree, is STRICTLY GREATER (direction: max) than the best known value for that n at verification time. The best known value is the composition closure, not the A357271 data line (which is stale: its odd terms predate the Ong et al. file and its even terms predate composing those instances): the largest count over every instance published for that n (the A357271 data line and its linked file a357271_1.txt, any other OEIS entry or b-file, any paper or preprint, M. Jo's order-7 instance) or merged into this repository (known-knowns/, TROPHY_CASE.md), AND over every composition of such instances (doubling, i.e. the lexicographic product with Knuth's order-2 instance, other products, and Thurber's compositions). The claim must say whether its object is a composition and name its parts; a composition of known instances alone is not a claim. Values in unmerged pull requests are not bars, since they can move without anything being published. One cell per claim. A count above a value conjectured exact on A357271 (n = 6, 8, 10, 12, 16) would refute that conjecture and needs an extra independent recount. Submitting a new value to OEIS is an action for a human.

## Checkers that judge

1. `checker/enum_count.py`, sha256 b43839e533bcb3882a8aa801b4c342fa6200f2aeb6c600ed9443e0ac56e1ac5a
   (enumeration from the definition, every completed matching re-checked).
2. `checker/rotation_count.py`, sha256 bb37458696bd861cc4149952147873d47845c0cd19c7b91688d0a41971bc6056
   (rotation poset, number of down-sets). It shares no code with the first.

Both were calibrated before this file was written (checker/calibration_output.txt, sha256
33997eb50be3feb18d56c636335653775e48c9167618575550ce957a77b0e850): the five published instances of the file
linked from A357271 give 81, 365, 1690, 7123, 27059, and the four merged instances give 7698, 9836, 27510, 30362.

3. Extra independent recount, required because a(10) is conjectured exact: a third program, to be written
   after this file, that passes over all 10! = 3,628,800 perfect matchings and tests each one against the
   definition, sharing no code with 1 and 2.

The counters that came with the candidate are untrusted; they may be run and reported, but they do not judge.

## Thresholds

Let C be the count. The candidate meets the criterion for the cell n = 10 only if all of these hold:

- T1. The file parses as 10 + 10 lists and each list is a permutation of 1..10 (both checkers enforce this).
- T2. Checkers 1 and 2 report the same number C.
- T3. The extra recount (checker 3) reports the same C.
- T4. C >= 1001, that is, C is strictly greater than the bar B = 1000. B is the largest value read by the scout
  of this run for n = 10 (A357271 data line and b-file 1000, A069156 1000, A371810 656; no order-10 instance in
  the linked file; no merged package for n = 10).
- T5. Composition closure: no composition of published instances evaluated in this run reaches C. Evaluated
  will be: direct sums over a + b = 10 with the best known values of the parts, and the two lexicographic
  products of order-5 instances with the order-2 instance (exhibited order-5 instances with 16 stable
  matchings, plus a search over order-5 words for the largest doubled count). If any of these gives a value
  >= C, the claim is void. The other composition rules of Thurber (2002) will not be re-evaluated; the report
  and the claim must say so, and the scope of any claim is limited accordingly.
- T6. The object is not a composition: it must show neither the stable-pair pattern of a direct sum nor that
  of a doubling. If it shows one, there is no claim.
- T7. Table access: every table value used was read from a page fetched once, honestly, with HTTP 200.

If T2 or T3 fails, the outcome is "counters disagree": no claim, reported as such. If T4 fails, no claim.
A tie with the bar is not a claim.

## What the lenses may change

- If the replay of the search does not reproduce the stored word, that is reported as a finding about the
  recipe; it does not by itself void the object, whose count rests on T1 to T4.
- If the regenerated instance differs from the candidate file, the object claimed is the candidate file as
  hashed above, and the discrepancy is reported.
- If any lens finds an order-10 instance with a count above C (by checkers 1 and 2), the candidate is
  superseded: nothing is claimed for it in this run, and the better instance becomes a live lead for a new
  run with its own pre-registration.

## Null design

null_test: not needed because the result is an explicit object checked by a deterministic exact counter against a table value

No statistic is estimated and nothing is sampled: the count is exact and the comparison is with integers read
from tables. No benchmark baseline applies (kit/RUN.md step 3c: an explicit object checked by a deterministic
checker against a table value needs none).
