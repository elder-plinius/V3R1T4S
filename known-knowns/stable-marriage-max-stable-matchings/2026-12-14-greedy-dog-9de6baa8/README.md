# 2026-12-14-greedy-dog-9de6baa8: order-11 stable marriage instance with 1883 stable matchings

## What
The order-11 instance object.prefs (sha256 9de6baa8e3d9252d4577002b91836f671c3f4abe182e7118d00f0379ead0f8f1) has exactly 1883 stable matchings by four agreeing counters, which is strictly more than 1854, the largest published order-11 count found (T. Atashbar, Zenodo DOI 10.5281/zenodo.24671970), and more than every composition (largest 1328, a search value) and every edit of published instances that was evaluated, and it is no one-event edit or single transposition of that 1854 instance; not established are the absence of a larger unfound publication, of a larger composition outside the evaluated families or searches, or of a larger multi-step edit, and anything about the maximum for n = 11.

The sentence above is the `confirmed_scope` of panel/gate.md, word for word. File names in it are relative to the
claim folder the panel saw; in this package `object.prefs` is object/object.prefs.

This is the second kit run on this object, made the same day as the first. The first run ended unconfirmed
(PROMISING): its scout had taken 1790 (the 2025 poster of Haselman, Rockwell, Eilers and Marks) for the largest
published order-11 value, and its NOVELTY skeptic found a newer publication with 1854 (T. Atashbar, Zenodo,
2026-11-30). The second run took 1854 as the bar, evaluated the parts and the edits of that publication, and
asked a new panel. The first panel's files and gate are in how-we-built-it/first-run-panel/, unedited.

The object itself was found earlier, in a free-form session outside the kit.

## Check it yourself
`sh verify-it-yourself/run_checks.sh` (run from this folder). Expected last line: `PASS` (about a minute on a
laptop, nearly all of it the pass over all 11! matchings; Python 3 standard library only).
The script checks the sha256 of the object against INDEX.csv and then counts the stable matchings of
object/object.prefs with five programs; all must report 1883:
- `count_by_enumeration.py` and `count_by_rotations.py`, the two counters written in the session that found
  the object;
- `enum_count.py` (enumeration from the definition, every completed matching re-checked) and
  `rotation_count.py` (rotation poset, number of down-sets), written independently in an earlier kit run and
  calibrated again before each run's rule was frozen;
- `naive_all_perms.py`, a pass over all 11! = 39,916,800 perfect matchings.

It also checks the explicit list of all 1883 stable matchings in `verify-it-yourself/matchings.txt` one by one
against the definition, without any search (twice, with two programs), and tests the stable pairs for the
pattern a direct sum would show (absent).

The comparison with the published instance with 1854, the edit scans of that instance, and the evaluation of
Thurber's constructions are in verify-it-yourself/thurber/ and are run separately (RUN_IT_YOURSELF.md).

## Compared to
| table | cell | table value | our value | URL | fetched (UTC) |
|---|---|---|---|---|---|
| T. Atashbar, "Instances of the stable marriage problem with 420 stable matchings at n = 9 and 1854 at n = 11", Zenodo, v1.1 (the bar) | n = 11 | 1854 | 1883 | https://doi.org/10.5281/zenodo.24671970 | 2026-12-14T23:19:49Z (record), 23:20:32Z (file) |
| 2025 poster of Haselman, Rockwell, Eilers and Marks: 2*A065982(5) - A001791(5) | n = 11 | 1790 | 1883 | https://www.jstor.org/stable/community.42242816 | read by a person in a browser on 2026-11-29 |
| instance file linked from OEIS A357271 (Ong, Ang, Ho, Eilers, Marks, Buzi) | n = 11 | 1690 | 1883 | https://oeis.org/A357271/a357271_1.txt | 2026-12-14T22:33:05Z |
| OEIS A357271, data line (the status source; also its b-file and A069156) | n = 11 | 1231 | 1883 | https://oeis.org/A357271 | 2026-12-14T23:19:45Z |

The largest published value found for n = 11 is 1854; the margin is 29. The published instance was counted
here with the two calibrated counters (1854 both ways). The cell is not among those A357271 calls conjectured
exact. No package merged in this repository is for n = 11 and no pull request is (the-record-we-beat/RECORD.md).

The closest prior work is that Zenodo record. Its instances, like this object, are built from words of
exchanges (the representation of the order-13 package merged in this repository). Its search programs are not
published.

Is the object an edit of the published 1854 instance? Evaluated, all exhaustive:
- every word at distance one from the published word (2808 replacements of one exchange, 52 deletions, 2915
  insertions, 51 swaps of adjacent events), rebuilt by the rule printed in the Zenodo package: at most 1854;
- every single transposition inside one list of the published instance (1210) and every second one after
  each of the 14 equal-valued ones (16940): at most 1854.
The search that found the object reads no instance unless a seed file is given; its command gives none, and a
replay on another compiler and operating system reached the same word from random starts (counts of the four
restarts: 1838, 1838, 1854, 1883).

Compositions and other edits evaluated for the bar, all below 1883:
- Thurber (2002), Table 3, n = 11: 6cross x H(5), 1231; with H1 = H2 over all row or column permutations: 1253;
  with H1 and H2 chosen independently: at most 1328 (exhaustive for corners of order 4: at most 1256; a search
  for corners of order 5). Every other construction of the paper of order 11, with his parts and with the
  parts published since (orders 5, 7, 9, 10): below that.
- With the parts of the Zenodo record: the order-9 instance with 420 and G(2), every pair (H1, H2): at most 958;
  the order-10 instance with 1008 and G(1): 1086. With the order-10 instance with 1008 of this contributor's
  pull request 1288: 1064.
- Direct sums: at most 1008. Formula values with the best published values: at most 1009.
- Lexicographic products: none of order 11 (11 is prime).
- Every restriction to order 11 of eight order-12 instances (at most 1080) and of six order-13 instances (at
  most 1232); every single transposition inside one list of the 1790, 1690 and 1231 instances (none improves).

Is the object a composition? No. It was found by local search over words of exchanges and is not built from
smaller instances; it is not a direct sum, 11 is prime so it is not a lexicographic product, and its lists as
written are not pseudo-Latin, while every construction of sections 3 to 11 of Thurber's paper yields a
pseudo-Latin matrix.

## Not claimed
- Nothing about the maximum f(11) itself: this is a lower bound (an explicit instance), not a proof of optimality.
- Nothing about any other order n; one cell per package.
- No claim that the instance is unique or that the search space was exhausted. In the session that found it,
  1883 came up once in ten restarts of the search; the others ended at 1838 and 1854.
- The literature check is a sample, not a survey, and it failed once on this cell: the first run missed a
  publication that was two weeks old.
- Not every conceivable composition was evaluated: see the list above; for corners of order 5 the scan over
  (H1, H2) is a search; not every lower-count published part was tried in every layout.
- Not every conceivable edit of a published instance was evaluated: two-event edits of the published word,
  longer chains of edits, and restrictions of instances of order 14 or more were not scanned.
- When the object was found. The contributor states that it was found on or before 2026-11-27, before the
  Zenodo record was created (2026-11-30); nothing in this package lets a stranger check that date. The claim
  does not depend on it: it rests on the counts and on the edit scans.
- The poster's instances are not published as files; they were rebuilt from the rule printed on the poster
  and identified by reproducing its formula values.
- The implementation of Thurber's constructions is one reading of the paper. It reproduces his Table 3,
  including the entry for n = 11. Where the paper is ambiguous the reading is stated in
  how-we-built-it/COMMANDS.md.
- Values marked "search" are search results, not proven maxima.
- A pseudo-Latin instance with exactly the same 1883 stable matchings exists; "not pseudo-Latin" is a statement
  about the lists as written.
- The discovery was not pre-registered. The two pre-registrations (how-we-built-it/PREREG.md and
  PREREG_first_run.md) freeze only the rule by which each run judged the object, and say what was known when
  they were written.

## Credits
- Tohid Atashbar, "Instances of the stable marriage problem with 420 stable matchings at n = 9 and 1854 at n = 11", preprint, Zenodo (2026), whose order-11 instance with 1854 is the bar here and whose instances of orders 9 and 10 were used as parts: https://doi.org/10.5281/zenodo.24671970 (repository: https://github.com/tatashbar/stable-marriage-many-stable-matchings)
- Ella Haselman, Ethan Rockwell, Dan Eilers, Justin Marks, "Constructing Odd-Sized Preference Profiles in the Stable Marriage Problem with Exponential Growth in the Number of Stable Matchings" (2025 poster; order 11: 1790): https://www.jstor.org/stable/community.42242816
- Ryan Ong, Bethany Ang, Abigail Ho, Dan Eilers, Justin Marks, Genti Buzi, "Improved Hill Climbing for the Stable Marriage Problem" (IFoRE 2024 poster) and the instance file linked from A357271 (order 11: 1690), used for calibration, as parts and as objects of the edit tests: https://oeis.org/A357271/a357271_1.txt
- Dan Eilers, OEIS A357271 and A357269 (the table of lower bounds and the exact values): https://oeis.org/A357271
- Edward G. Thurber, "Concerning the maximum number of stable matchings in the stable marriage problem", Discrete Mathematics 248 (2002) 195-219, whose constructions and Table 3 are part of the bar: https://doi.org/10.1016/S0012-365X(01)00194-7
- Myunglae Jo, "A computer-assisted proof that the maximum number of stable matchings of order seven is 85", Zenodo (2026), whose order-7 instance was used as a part: https://doi.org/10.5281/zenodo.23329599
- Robert W. Irving, Paul Leather, "The complexity of counting stable marriages", SIAM J. Computing 15 (1986) 655-667 (rotations; used by the rotation counters and by the search)
- Dan Gusfield, Robert W. Irving, The Stable Marriage Problem: Structure and Algorithms, MIT Press (1989)
- Donald E. Knuth, Mariages stables (1976)
- The merged packages of this repository for the same target (credit r-nikhil), used to calibrate the counters (7698, 9836, 27510, 30362) and, for the two of order 13, in the restriction test; the order-13 package 2026-10-15-r-nikhil-30437fed already builds an instance from a word of rotations, the representation used by the search here: https://github.com/elder-plinius/V3R1T4S/tree/main/known-knowns/stable-marriage-max-stable-matchings
- The skeptics of the first run's panel, who found the missed publication and the wider composition value (how-we-built-it/first-run-panel/).
- Human direction and submission: greedy-dog, who also opened the two sources that refuse automated requests. Search programs, counters, instance and text: Claude (Anthropic), first in a chat session (the discovery), then in V3R1T4S kit runs on the contributor's machine (rebuild, recounts, the evaluation of Thurber's constructions and of the edits, two panels of three fresh subagents each, this package).
