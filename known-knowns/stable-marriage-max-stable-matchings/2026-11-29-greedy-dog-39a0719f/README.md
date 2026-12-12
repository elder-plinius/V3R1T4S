# 2026-11-29-greedy-dog-39a0719f: order-10 stable marriage instance with 1008 stable matchings

## What
The order-10 instance object.prefs (sha256 39a0719f...bfd79) has exactly 1008 stable matchings by four agreeing independent counters, which is strictly more than 1000, the largest order-10 value in the OEIS tables read (A357271 data line and b-file, A065982) and the largest count of every Thurber (2002) construction, 2 x 5 lexicographic product and direct sum that was evaluated at order 10 with his parts and with the published order-7 and order-9 instances available as objects; the object is not a direct sum, not a product with the order-2 instance, and not pseudo-Latin as written, while optimality for n = 10, an exhaustive literature survey and compositions using the unavailable order-9 instance with 388 beyond its formula value remain unestablished.

The sentence above is the `confirmed_scope` of panel/gate.md, word for word. File names in it are relative to the
claim folder the panel saw; in this package `object.prefs` is object/object.prefs.

This is the second kit run on this object. The first run (2026-11-28) ended unconfirmed: its CRITERION skeptic
did not pass the claim because the compositions of Thurber (2002) had been evaluated by nobody. A person then
supplied the paper, the constructions were implemented and evaluated, and a new panel was asked. The first
panel's files and gate are in how-we-built-it/first-run-panel/, unedited.

## Check it yourself
`sh verify-it-yourself/run_checks.sh` (run from this folder). Expected last line: `PASS` (under ten seconds on a
laptop; Python 3 standard library only).
The script checks the sha256 of the object against INDEX.csv and then counts the stable matchings of
object/object.prefs with five programs; all must report 1008:
- `count_by_enumeration.py` and `count_by_rotations.py`, the two counters written in the session that found
  the object;
- `enum_count.py` (enumeration from the definition, every completed matching re-checked) and
  `rotation_count.py` (rotation poset, number of down-sets), written independently in the first kit run and
  calibrated before each run's rule was frozen;
- `naive_all_perms.py`, a pass over all 10! = 3,628,800 perfect matchings. This is the extra independent
  recount the record table asks for when a count exceeds a value conjectured exact.

It also checks the explicit list of all 1008 stable matchings in `verify-it-yourself/matchings.txt` one by one
against the definition, without any search (twice, with two programs), and tests the stable pairs for the
patterns a direct sum or a lexicographic product with the order-2 instance would show (all absent).

The evaluation of Thurber's constructions is in verify-it-yourself/thurber/ and is run separately
(RUN_IT_YOURSELF.md): it first reproduces Table 3 of his paper and then counts every construction of order 10.

## Compared to
| table | cell | table value | our value | URL | fetched (UTC) |
|---|---|---|---|---|---|
| OEIS A357271, data line (also its b-file, A069156 and A065982) | n = 10 | 1000 | 1008 | https://oeis.org/A357271 | 2026-11-29T02:10:50Z |

A comment on A357271 conjectures a(10) = 1000 to be exact. The instance file linked from A357271 and the 2025
poster of Haselman, Rockwell, Eilers and Marks concern odd orders only; no package merged in this repository is
for n = 10 (the-record-we-beat/RECORD.md).

Compositions and constructions evaluated for the bar, all below 1008:
- Thurber (2002), Table 3, n = 10: the fixed matrix "10cross", 1000 stable matchings (also DS(5): 1000). No smaller
  instance enters this construction.
- Every other construction of the paper of order 10, built with his parts and with the instances published
  since (the order-7 instances with 85 and 81, the order-9 instance with 365): 656 (G(8) x G(2)), 798 (6cross x
  G(4); 804 over all row or column permutations of H1), 548 (DS(3) x G(4)), at most 297 (H(7) x S(3)), at most 378
  (H(9) x G(1)), 920 (H5pf2, the doubling of his H(5)), at most 798 for the Theorem 2 layouts.
- Formulas with today's best published values, including the poster's 388 for order 9: at most 538.
- Doubling of order-5 matrices, by search: 920 every time (several programs and seeds). Direct sums: at most 536.

This is the object of the open pull request 1256 of this repository (same file, same sha256), which was opened
before any kit run and has no panel.

Is the object a composition? No. It was found by local search over words of rotations and is not built from
smaller instances; it is not a direct sum, not a lexicographic product with the order-2 instance in either
order, and its lists as written are not pseudo-Latin, while every construction of sections 3 to 11 of
Thurber's paper yields a pseudo-Latin matrix.

## Not claimed
- Nothing about the maximum f(10) itself: this is a lower bound (an explicit instance), not a proof of optimality.
- Nothing about any other order n; one cell per package.
- No claim that the instance is unique or that the search space was exhausted. Eight further annealing runs and
  five complete single-move scans in the first run found nothing above 1008; that is search evidence only.
- Not every conceivable composition was evaluated. Evaluated: the constructions named in Thurber's paper, every
  split of 10 in his Theorem 2 layout with the best published parts, both products with the order-2 instance,
  direct sums. Not evaluated: every lower-count published part in every layout; and the order-9 instance with
  388 of the 2025 poster, which is not available as an object and enters only through the Theorem 2 formula
  (389 for 9 + 1; the same composition with the published 365 instance has 378 against a formula value of 366).
- The implementation of Thurber's constructions is one reading of the paper. It reproduces his Table 3. Where
  the paper is ambiguous (the permutation that makes H1 from H(7); "10cross"; which rows a partial copy takes)
  the reading is stated in how-we-built-it/COMMANDS.md.
- Values marked "search" are search results, not proven maxima. The literature check is a sample, not a survey.
- A pseudo-Latin instance with exactly the same 1008 stable matchings exists; "not pseudo-Latin" is a statement
  about the lists as written.
- The discovery was not pre-registered. The object was found in an earlier free-form session. Both
  pre-registrations (how-we-built-it/PREREG.md, PREREG_first_run.md) freeze only the rule by which a run judged
  the object, and the second was written with the first run's outcome and the evaluation's results known; they
  say so themselves.

## Credits
- Dan Eilers, OEIS A357271 and A357269 (the table of lower bounds and the exact values): https://oeis.org/A357271
- Edward G. Thurber, "Concerning the maximum number of stable matchings in the stable marriage problem", Discrete Mathematics 248 (2002) 195-219, whose constructions and Table 3 are the bar here: https://doi.org/10.1016/S0012-365X(01)00194-7
- Ryan Ong, Bethany Ang, Abigail Ho, Dan Eilers, Justin Marks, Genti Buzi, "Improved Hill Climbing for the Stable Marriage Problem" (IFoRE 2024 poster) and the instance file linked from A357271, used for calibration and as parts: https://oeis.org/A357271/a357271_1.txt
- Ella Haselman, Ethan Rockwell, Dan Eilers, Justin Marks, "Constructing Odd-Sized Preference Profiles in the Stable Marriage Problem with Exponential Growth in the Number of Stable Matchings" (2025 poster): https://www.jstor.org/stable/community.42242816
- Myunglae Jo, "A computer-assisted proof that the maximum number of stable matchings of order seven is 85", Zenodo (2026), whose order-7 instance was used as a part: https://doi.org/10.5281/zenodo.23329599
- Robert W. Irving, Paul Leather, "The complexity of counting stable marriages", SIAM J. Computing 15 (1986) 655-667 (rotations; used by the rotation counters and by the search)
- Dan Gusfield, Robert W. Irving, The Stable Marriage Problem: Structure and Algorithms, MIT Press (1989)
- Donald E. Knuth, Mariages stables (1976)
- The merged packages of this repository for the same target (credit r-nikhil), used to calibrate the counters (7698, 9836, 27510, 30362); the order-13 package 2026-10-15-r-nikhil-30437fed already builds an instance from a word of rotations, the representation used by the search here: https://github.com/elder-plinius/V3R1T4S/tree/main/known-knowns/stable-marriage-max-stable-matchings
- Human direction and submission: greedy-dog, who also opened the two sources that refuse automated requests. Search programs, counters, instance and text: Claude (Anthropic), first in a chat session (the discovery), then in two V3R1T4S kit runs on the contributor's machine (rebuild, recounts, the evaluation of Thurber's constructions, two panels of three fresh subagents, this package).
