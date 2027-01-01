# REPRODUCE verdict: constant-weight-codes, cell A(25,6,11)
context: fresh subagent started for the REPRODUCE role only; saw only the claim sheet and the package
verdict_utc: 2027-01-01T12:21:00Z

## Definition checked (quoted from CLAIM.md)

"Success means an explicit list of M distinct binary vectors of length n, each with Hamming weight exactly w, with all pairwise distances >= d (d even), where M is STRICTLY GREATER (direction: max) than the lower bound shown at verification time in the (n,d,w) cell of https://aeb.win.tue.nl/codes/Andw.html (also checking the mirror cell A(n,d,n-w)), ... M must not exceed the tabulated upper bound; exceeding it means a bug."

Claim: object/A-25-6-11-8905words.txt is a code with n=25, w=11, d=6, M=8905.

## Own checker (mycheck.py, written before opening verify-it-yourself/)

Python 3 standard library, run as `python3 -I mycheck.py pkg/object/A-25-6-11-8905words.txt`. It decodes the file as strict ASCII, treats lines starting with `#` as comments, requires every other line to be exactly 25 characters from {0,1} (a stray CR or space would fail), parses each word as an int, checks every weight is 11, checks distinctness with a set, and computes popcount(x ^ y) for every one of the M(M-1)/2 pairs in a plain double loop (no sampling, no vectorized shortcut), counting the pairs and tallying the distance distribution. Wall time 3.07 s.

Real output:

```
file: pkg/object/A-25-6-11-8905words.txt
bytes: 231558
sha256: f5f0dc18d4403cd36770d6e7ca41b495edb0fb9dda6dd04636020aa39284d747
comment lines: 1
  line 1: # lineage: MEA-25-6-11-8882
word lines: 8905
weight distribution: {11: 8905}
pairs checked: 39645060 expected: 39645060
distance distribution: {6: 679730, 8: 2790143, 10: 8261604, 12: 12415460, 14: 9941195, 16: 4471552, 18: 976132, 20: 107567, 22: 1677}
min distance: 6
pairs with distance < 6 : 0
count: 8905
RESULT: OK
```

All distances are even, as they must be for two words of equal weight; the distribution sums to 39645060 = 8905*8904/2.

## Package checker (sh verify-it-yourself/run_checks.sh, run once from inside pkg/)

`python3` on this machine resolves to the same Homebrew Python 3.15.3 used for my checker (the script calls it without -I). Exit status 0, wall time 5.96 s.

```
== exact check of the code against the table cell
file sha256 f5f0dc18d4403cd36770d6e7ca41b495edb0fb9dda6dd04636020aa39284d747
n = 25, d = 6, w = 11, words read: 8905
pairs checked: 39645060 (all of them)
distance distribution: 6:679730 8:2790143 10:8261604 12:12415460 14:9941195 16:4471552 18:976132 20:107567 22:1677
minimum distance: 6
table lower bound 8867, upper bound 24630, size 8905: margin over the lower bound 38
PASS
== planted bugs (each must be rejected)
planted bug: pair moved too close (word 1: 1 moved from position 7 to 0) -> checker exit 1, last line FAIL (rejected, as required)
planted bug: changed weight (word 1, position 0, 0 -> 1) -> checker exit 1, last line FAIL (rejected, as required)
planted bug: duplicated word (word 1 written over the last word) -> checker exit 1, last line FAIL (rejected, as required)
PASS
PASS
```

## Comparison

| item | my checker | package checker | README.md | INDEX.csv | RECEIPTS.md |
|---|---|---|---|---|---|
| sha256 | f5f0dc18...d747 | f5f0dc18...d747 | f5f0dc18... | f5f0dc18...d747 | f5f0dc18...d747 |
| words | 8905 | 8905 | 8905 | 8905 | 8905 |
| pairs | 39645060 | 39645060 | 39645060 | n/a | 39645060 |
| min distance | 6 | 6 | 6 | n/a | 6 |
| distance distribution | identical 9 bins | identical | n/a | n/a | identical |
| table lower / upper | n/a | 8867 / 24630 | 8867 / 24630 | 8867 | 8867 / 24630 |

No mismatch in any number. The package checker's output is byte-identical to RECEIPTS.md in every result line (only the timing differs: 5.96 s here, 6.19 s recorded). The run is deterministic: two independent implementations give the same distance histogram down to each bin.

Size against the bounds: 8905 > 8867 (margin 38) and 8905 <= 24630, so the upper-bound sanity check holds. The mirror cell A(25,6,14) follows by complementing every word (complement preserves distances). I did not re-fetch the table (no network was permitted in this role); the bounds 8867 and 24630 are taken from the-record-we-beat/RECORD.md, whose quoted cell source `<td><a href="cwc/d6/a25.6.11.8867H">8867</a><sup>Mea</sup>-24630</td>` is internally consistent with README.md and INDEX.csv. Confirming the live table value is a task for another panel role.

## SHA256SUMS and how-we-built-it/COMMANDS.md

- pkg/SHA256SUMS does not exist, as expected before the panel.
- Object sha256 stated in COMMANDS.md step 7 (f5f0dc18...d747) matches the file.
- Final comment line: COMMANDS.md says the object's only comment line is `# lineage: MEA-25-6-11-8882`. The file has exactly one comment line, line 1, with that text. Confirmed.
- Intermediate hash in step 7: COMMANDS.md says the pwalk3 output file had sha256 33b6b82c...acdc and that it "plus the one comment line above is the object". Stripping line 1 from the object gives 30ceae89..., which does not match. Reading the writer in how-we-built-it/cwlib64.hpp (read only, not compiled): write_code emits a first line `# <header>`, and pwalk3.cpp line 88 passes the header `pwalk positive exchange seed <seed>`. Rebuilding that file as `# pwalk positive exchange seed 1060001` followed by the object's 8905 word lines gives exactly 33b6b82c67f946d43341bdc622a23baa3efdc379f1b231a95511a9bbab86acdc. So the object is the pwalk3 output with its header comment replaced by the lineage comment. The stated hash is correct; the wording "plus the one comment line" is loose (the comment line replaced the program's header rather than being added to a headerless file). This is a wording point, not a mismatch in the object.
- 72 insertions against 71 removals: consistent with the sizes (8904 + 72 - 71 = 8905). The 8904-word input is not in the package, so the exact 72/71 split cannot be re-derived from the saved files; nothing in the claim depends on it.
- Shared-word counts (7613 with the 8882-word start, 7638 with the 8867-word code) depend on files not in the package and were not checked; they are provenance, not part of the claim.

## Replay statement

COMMANDS.md ("What was not done") and README.md ("Not claimed") both say plainly that no end-to-end replay was run, and explain why a replay may not reproduce each sha256 (interactive steps 1 and 5, two threads in step 6, the orbrefill-fast binary built from a slightly earlier source). That is stated honestly and in two places. It does not affect the claim: the claim is an explicit finite object, and its validity and size follow from the exhaustive check of the file itself, which two independent checkers confirm. Per the instructions, nothing in how-we-built-it/ was compiled or run.

## Reasoning

The claim rests on one file. An independent checker written from the quoted definition, run before reading the package's checker, verified every line's format, every weight (11), distinctness, and all 39645060 pairwise distances with no sampling: minimum distance 6, count 8905, sha256 f5f0dc18...d747. The package's own checker and its recorded receipts agree bin for bin. The size exceeds the recorded table lower bound 8867 by 38 and stays under the upper bound 24630. The only item that first looked like a mismatch (the step 7 intermediate hash) was resolved by reconstructing the program's header line from the package's own source and matching the stated hash exactly. No missing object, no non-determinism, no numerical mismatch found.

pass: true
