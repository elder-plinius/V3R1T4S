# Reproduce lens — improved G_3({0,2,7}) certificate

context: fresh-context AI reviewer within this run

## What I did

Wrote an independent checker from Definition 18 as quoted in `CLAIM.md`
(no peeking at the author's Checker A/B first), then cross-checked with two
further implementations of the same enumeration (my own awk one-liner, and
the author's Python and C checkers).

Parsing note: the directory I was given is `claim/`, so `colouring_100.txt`
is `claim/colouring_100.txt` and the checkers are `claim/check_1d.py`,
`claim/check_1d.c`.

## Numbers

| check | result |
|---|---|
| lines / parse | 100 lines, 5 integer fields each; LF, no stray lines |
| positions | exactly 0,1,...,99 once each, ascending |
| colour column | last field only; distinct values {0,1,2}; usage 0:35, 1:32, 2:33 |
| all other fields | columns 1-3 are identically 0 (extra key fields, see caveat 1) |
| homothets enumerated | 665 = sum_{k=1..14}(100-7k); boundary k=14,c=1 includes {1,29,99} |
| monochromatic triples | 0 |
| determinism | identical output over repeated runs and 4 PYTHONHASHSEED values; sha256(colouring)=1fd73a01..., sha256(status_page.html)=178061cb... matches `status_source.md` |
| prefix sanity | windows 0..86 through 0..99 each have 0 violations, so the file contains a valid 87-window certificate as a prefix |

Independent implementations used: my Python (exhaustive over all (c,k)),
my awk (same space, opposite loop order), author's `check_1d.py`, author's
`check_1d.c`; all report 665 checked, 0 bad, PASS.

Logic of the claimed value: a 100-point colouring with no monochromatic
`{c,c+2k,c+7k}` (k>=1, c+7k<=99) shows G_3({0,2,7}) > 100, hence >= 101.
Arithmetic: 101 - 87 = 14.

## Caveats (do not affect the object check)

1. Format mismatch: `CLAIM.md` and `REPRODUCE.md` describe "100 lines
   `position colour`", but each line is `position 0 0 0 colour`. The
   author's checkers document "extra key fields are ignored, the last
   field is the colour", and only the last column is non-constant, so the
   decoding is unambiguous; the three leading zero columns are redundant
   filler. A naive two-column reader would misread the file, so the prose
   should be corrected.
2. The cached `status_page.html` is the arXiv abstract page only. It
   contains no Table 3, no `{0,2,7}` row, and no `87` bound (the one "87"
   is inside 4,387,...,901). So the "published >= 87, open" baseline is
   not evidenced by the stated status source; only the "by fourteen"
   comparison depends on that unverified fact. The claimed improvement's
   *magnitude* is therefore not reproduced from the saved files, even
   though G_3 >= 101 is.

## Verdict

Every check required by this lens passes: the saved file contains a
3-colouring of exactly {0,...,99} with no monochromatic {0,2,7}-homothet
among all 665, reproduced by four independent implementations. The
unverified items are outside the object check: the cached status page does
not itself display Table 3 / the 87 bound, and the file-format prose is
imprecise. Neither changes the verified object or the implication
G_3({0,2,7}) >= 101; the 87-baseline comparison still needs a source that
contains Table 3.

pass: true
