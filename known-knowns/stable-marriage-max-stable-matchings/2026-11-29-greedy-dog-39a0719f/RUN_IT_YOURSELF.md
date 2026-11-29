# Run it yourself (fresh shell, from this folder)

```sh
sh verify-it-yourself/run_checks.sh
```
Expected last line: `PASS`. Above it the script prints the sha256 of the object and the output of each counter
(all counts equal to 1008). Set `PYTHON=python` where the interpreter has that name. The script writes nothing.

Direct commands:
```sh
python3 -I verify-it-yourself/count_by_enumeration.py object/object.prefs 1008
python3 -I verify-it-yourself/count_by_rotations.py object/object.prefs 1008
python3 -I verify-it-yourself/check_list.py object/object.prefs verify-it-yourself/matchings.txt
python3 -I verify-it-yourself/enum_count.py object/object.prefs 1008
python3 -I verify-it-yourself/rotation_count.py object/object.prefs 1008
python3 -I verify-it-yourself/naive_all_perms.py object/object.prefs
python3 -I verify-it-yourself/blocks_and_lists.py object/object.prefs verify-it-yourself/matchings.txt 1008
```
Expected: `n = 10  stable matchings = 1008  (enumeration from the definition)` and `PASS`; then
`n = 10  rotations = 43  stable matchings = 1008  (down-sets of the rotation poset)` and `PASS`; then
`n = 10: 1008 distinct stable matchings verified` and `PASS`; then `n=10 stable_matchings=1008`;
`order 10: 43 rotations, 1008 down-sets`; `order 10: 3628800 perfect matchings visited, 1008 of them stable`;
and from the last command `list check: 1008 lines, 0 rejected, 1008 distinct stable matchings` followed by the
pattern lines (`B1 ... ruled out`, `B2a ... ruled out`, `B2b ... ruled out`; the line `B2w` is a weak test kept
for the record and proves nothing either way).

The object: `object/object.prefs`, sha256 39a0719f980e99a55b830a1b6b8059db8ee8b9358ef7c12c8d6573a7647bfd79. Lines
starting with `#` are comments; then 10 lines with the men's preference lists (women numbered 1..10, most
preferred first); then 10 lines with the women's lists (men numbered 1..10, most preferred first).

## Optional: the audits of the kit run

These two write small files, so give them a scratch folder outside this package (shown here as `$OUT`), and
use `-B` so that Python leaves no cache files next to the listed ones.

Compositions evaluated for the bar (one second):
```sh
OUT=$(mktemp -d)
python3 -I -B verify-it-yourself/closure_audit.py verify-it-yourself/closure/order5_words.txt "$OUT"
```
Expected first line `1. direct sums: largest product of best known values over partitions of 10 = 536 (parts [8, 2])`
and last line `CLOSURE AUDIT: largest composition value evaluated = 920`.

Calibration of `enum_count.py` and `rotation_count.py` (about 15 seconds). It needs the instance file linked
from OEIS A357271, which is not copied into this package; fetch it once from
https://oeis.org/A357271/a357271_1.txt and save it as `a357271_1.txt` in the scratch folder. The four merged
instances are read from the sibling folders of this package in the repository (`..`):
```sh
python3 -I -B verify-it-yourself/calibrate.py "$OUT/a357271_1.txt" .. "$OUT/calib"
```
Expected last line `CALIBRATION PASS` (81, 365, 1690, 7123, 27059 for the linked file; 7698, 9836, 27510, 30362
for the merged instances).

## Optional: the constructions of Thurber (2002) at order 10

The programs write a folder `built/` next to themselves, so run them in a copy outside this package:
```sh
cp -r verify-it-yourself/thurber "$OUT/thurber" && cd "$OUT/thurber"
python3 -I -B validate_B.py                 # rebuilds the matrices of the paper; last line: h values reproduced: 23 of 23
python3 -I -B represent_E.py parts/candidate_n10_1008.prefs      # full lists: NOT representable; a cycle of length 12
python3 -I -B represent_fill.py parts/candidate_n10_1008.prefs   # a pseudo-Latin completion with the same 1008 stable matchings exists
python3 -I -B search_comp.py G8 5 7 150 pf2 "$OUT/H5pf2_s7"      # 150 seconds; BEST ... mode=pf2 count=920 (a search)
python3 -I -B fixed_constructions.py 10     # needs the three published instances described in parts/PARTS.md
```
Expected last line of the last command: `largest exact count among the constructions above: 1000`. The complete
output of the kit run is in how-we-built-it/records/ (validate_B.txt, fixed10.txt, represent.txt,
represent_fill.txt, search_H5pf2_s7.txt, search_H5pf2_s8.txt, audit_search10/). In validate_B.txt one line is
marked NOT REPRODUCED on purpose: the reading of "10cross" as DS(5), which gives 290402 for 10cross x G(8) where
the paper has 456300; the cross-pattern reading on the neighbouring line gives 456300.

## How to rebuild the object from its word

```sh
python3 -I how-we-built-it/ops2inst.py "$(sed -n 2p how-we-built-it/word.txt)" 10
```
The output is n on the first line followed by the 20 list lines of the object. How the word was found, and
how the search was replayed in the kit run: how-we-built-it/COMMANDS.md.
