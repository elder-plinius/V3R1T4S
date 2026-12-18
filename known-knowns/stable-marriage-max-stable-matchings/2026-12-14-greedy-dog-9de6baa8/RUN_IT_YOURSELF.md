# Run it yourself (fresh shell, from this folder)

```sh
sh verify-it-yourself/run_checks.sh
```
Expected last line: `PASS`. Above it the script prints the sha256 of the object and the output of each counter
(all counts equal to 1883). Set `PYTHON=python` where the interpreter has that name. The script writes nothing.
It takes about a minute: the pass over all 11! = 39,916,800 perfect matchings is the slow part.

Direct commands:
```sh
python3 -I verify-it-yourself/count_by_enumeration.py object/object.prefs 1883
python3 -I verify-it-yourself/count_by_rotations.py object/object.prefs 1883
python3 -I verify-it-yourself/check_list.py object/object.prefs verify-it-yourself/matchings.txt
python3 -I verify-it-yourself/enum_count.py object/object.prefs 1883
python3 -I verify-it-yourself/rotation_count.py object/object.prefs 1883
python3 -I verify-it-yourself/naive_all_perms.py object/object.prefs
python3 -I verify-it-yourself/blocks_and_lists.py object/object.prefs verify-it-yourself/matchings.txt 1883
```
Expected: `n = 11  stable matchings = 1883  (enumeration from the definition)` and `PASS`; then
`n = 11  rotations = 53  stable matchings = 1883  (down-sets of the rotation poset)` and `PASS`; then
`n = 11: 1883 distinct stable matchings verified`; then `n=11 stable_matchings=1883`;
`order 11: 53 rotations, 1883 down-sets`; `order 11: 39916800 perfect matchings visited, 1883 of them stable`;
and from the last command `list check: 1883 lines, 0 rejected, 1883 distinct stable matchings` followed by the
pattern lines (`B1  direct sum: stable-pair graph is connected -> ruled out`; the lines `B2w`, `B2a`, `B2b`
concern products with the order-2 instance, which cannot exist at an odd order, and say `ruled out`).

The object: `object/object.prefs`, sha256 9de6baa8e3d9252d4577002b91836f671c3f4abe182e7118d00f0379ead0f8f1. Lines
starting with `#` are comments; then 11 lines with the men's preference lists (women numbered 1..11, most
preferred first); then 11 lines with the women's lists (men numbered 1..11, most preferred first).

## Optional: calibration of the two counters of the kit run

It writes small files, so give it a scratch folder outside this package (shown here as `$OUT`), and use `-B`
so that Python leaves no cache files next to the listed ones. It needs the instance file linked from OEIS
A357271, which is not copied into this package; fetch it once from https://oeis.org/A357271/a357271_1.txt and
save it as `a357271_1.txt` in the scratch folder (`OUT=$(mktemp -d)` first). The four merged instances are read from the sibling folders
of this package in the repository (`..`):
```sh
python3 -I -B verify-it-yourself/calibrate.py "$OUT/a357271_1.txt" .. "$OUT/calib"
```
Expected last line `CALIBRATION PASS` (81, 365, 1690, 7123, 27059 for the linked file; 7698, 9836, 27510, 30362
for the merged instances). The run's output: how-we-built-it/records/calibration_output.txt.

## Optional: the published instance with 1854, and the edits of it

The instances of Zenodo record 24671970 (T. Atashbar) are not copied into this package. Download the file of
the record (https://doi.org/10.5281/zenodo.24671970), unpack it into the scratch folder, and convert the three
instance files (they number agents from 0) into the layout used here; the converter also writes the word:
```sh
Z="$OUT/stable-marriage-many-stable-matchings-v1.1/instances"
cp -r verify-it-yourself/thurber "$OUT/thurber"
for n in n9_420 n10_1008 n11_1854; do
  python3 -I -B verify-it-yourself/convert_zenodo.py "$Z/cert_$n.txt" "$OUT/thurber/parts/atashbar_$n.prefs" "$OUT/thurber/parts/atashbar_${n}_word.txt"
  python3 -I -B verify-it-yourself/enum_count.py "$OUT/thurber/parts/atashbar_$n.prefs"       # 420, 1008, 1854
  python3 -I -B verify-it-yourself/rotation_count.py "$OUT/thurber/parts/atashbar_$n.prefs"   # 420, 1008, 1854
done
cd "$OUT/thurber"
python3 -I -B zenodo_11.py word parts/atashbar_n11_1854_word.txt parts/word.txt   # every single-event edit of the published word: largest 1854
python3 -I -B zenodo_11.py lists                                                  # every one-move and two-move transposition edit: largest 1854
python3 -I -B zenodo_11.py compose                                                # 958 (420 with G(2)), 1086 (1008 with G(1))
cd -
```
The run's output: how-we-built-it/records/zenodo_counts.txt, zenodo_word.txt, zenodo_lists.txt, zenodo_compose.txt.
The sha256 of the Zenodo file cert_n11_1854.txt was 71ed357d0159b496929332477a75be04616079b8670642c100b606a4db810807.

## Optional: the poster's formula and instances

The formula needs the two OEIS text pages https://oeis.org/search?q=id:A065982&fmt=text and
https://oeis.org/search?q=id:A001791&fmt=text saved in the scratch folder (not copied into this package):
```sh
python3 -I -B verify-it-yourself/poster_formula.py "$OUT/A065982.txt" "$OUT/A001791.txt"    # n = 11: 2*1000 - 210 = 1790
cd "$OUT/thurber"        # the copy made above
python3 -I -B poster_instances.py "$OUT/poster"      # order 11: 1790 (formula 1790); enumeration recount 1790
```
The second program rebuilds the instances of the poster from the rule printed on it (quoted in its docstring)
and needs no file.

## Optional: the constructions of Thurber (2002) at order 11, and the trivial edits

The programs write folders `built/` and `built11/` next to themselves, so run them in the copy made above:
```sh
python3 -I -B validate_B.py                 # rebuilds the matrices of the paper; last line: h values reproduced: 23 of 23
python3 -I -B represent_E.py parts/candidate_n11_1883.prefs      # full lists: NOT representable; a cycle of length 12
python3 -I -B represent_fill.py parts/candidate_n11_1883.prefs   # a pseudo-Latin completion with the same 1883 stable matchings exists
python3 -I -B fixed_constructions_11.py "$OUT/poster"            # needs the published instances described in parts/PARTS.md
python3 -I -B edits_11.py "$OUT/poster" restrict12               # needs nothing: largest ... 1080
python3 -I -B edits_11.py "$OUT/poster" transpose                # needs ong_n11_1690.prefs: largest ... 1790, 0 of them above 1790
python3 -I -B edits_11.py "$OUT/poster" restrict13               # needs the order-13 instances of PARTS.md: largest ... 1232
python3 -I -B edits_11.py "$OUT/poster" climb 1200               # both climbs end after 0 steps: 1790, 1690
python3 -I -B h1h2_11.py "$OUT/poster" joint4 ong81              # H1 and H2 independent, exhaustive, 9 minutes: 1256
python3 -I -B h1h2_11.py "$OUT/poster" ascent5 DS3 H5 480 1      # H1 and H2 independent, a search, 480 seconds (the run: 1328)
python3 -I -B search_comp.py cross6 5 1 240 pl "$OUT/C6xH5_pl_s1"   # 240 seconds; a search (the run: 1297)
```
Expected last line of fixed_constructions_11.py before its recount block: `largest exact count among the
constructions above: 1253` (there H1 = H2). The complete output of the second kit run, with all parts present,
is in how-we-built-it/records/ (validate_B.txt, fixed11.txt, edits_restrict12.txt, edits_transpose.txt,
edits_restrict13.txt, represent.txt, represent_fill.txt, poster_instances.txt); records of the first run that
were not repeated are in how-we-built-it/records/first_run/ (edits_climb.txt, h1h2/, search11/, the replay). In
validate_B.txt one line is marked NOT REPRODUCED on purpose: the reading of "10cross" as DS(5), which gives 290402
for 10cross x G(8) where the paper has 456300; the cross-pattern reading on the neighbouring line gives 456300.

## How to rebuild the object from its word

```sh
python3 -I how-we-built-it/ops2inst.py "$(sed -n 2p how-we-built-it/word.txt)" 11
```
The output is n on the first line followed by the 22 list lines of the object. How the word was found, and
how the search was replayed in the kit run: how-we-built-it/COMMANDS.md.
