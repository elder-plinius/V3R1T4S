# Run it yourself

## Standard-library check (no installs)
From this folder, in a fresh shell:
```
sh verify-it-yourself/run_checks.sh
```
Expected output (also in verify-it-yourself/RECEIPTS.md):
```
gen0: population 55, 11 components, all gliders
rewind T=2816: ok
rewind T=3980: ok
forward: exact repeat from generation 1752, period 1, population 26
final object: matches xs26_oo0o4qabqiczx321 exactly, nothing else live
cost: 11 gliders < table cost 35
result: {'ok': True, 'target': 'xs26_oo0o4qabqiczx321', 'n_gliders': 11, 'rewind_ok': True, 'periodic_from': 1752, 'period': 1, 'final_population': 26, 'final_matches_target': True, 'table_cost': 35}
PASS
```
The `result:` line is the checker's summary; the last line is PASS.

Controls: `python3 verify-it-yourself/life_check.py --rle object/xs26_oo0o4qabqiczx321.rle --target xs26_oo0o4qabqiczx321 --table-cost 35 --controls --controls-skip-rewind --control-positive xs27_3lkmz01iu1u8zw1221`
drops each glider in turn (none of the 11 sub-patterns should build the target; leaving out the one added glider
should build xs27_3lkmz01iu1u8zw1221, the published 10-glider route). Output from this run is in verify-it-yourself/RECEIPTS.md.

## Live cost
Open https://catagolue.hatsya.com/object/xs26_oo0o4qabqiczx321/b3s23 and read the `#CSYNTH xs26_oo0o4qabqiczx321 costs N gliders` line. The claim
holds while N is greater than 11.

## lifelib route (as the finder ran it)
Needs python-lifelib 2.5.6 and a Shinjuku checkout (https://gitlab.com/parclytaxel/Shinjuku, commit
3615babf001146507a1e9ec901cb3eabba9f5fd0, 2026-10-27) at `data/Shinjuku` beside `code/`:
```
python how-we-built-it/code/verify_synthesis.py --rle object/xs26_oo0o4qabqiczx321.rle --target xs26_oo0o4qabqiczx321
```
Expected: JSON with "ok": true, "n_gliders": 11, "rewind_ok": true, "final_apgcode": "xs26_oo0o4qabqiczx321", "period": 1 and the live
cost (35 on 2026-11-19; see how-we-built-it/data/verify_xs26_oo0o4qabqiczx321_rerun.json).

## Rebuild the object
how-we-built-it/COMMANDS.md records the sweep, lookup, stitching and verification commands of the harvest run.
Those stitching commands ran in the harvest run folder and read attempts/multistage/paths.json, which is not in
this package. To rebuild object/xs26_oo0o4qabqiczx321.rle from a clean copy of this package, with no attempts/ folder, run from
the how-we-built-it/ folder (details and expected output: "Rebuild from a clean copy of this package" in
how-we-built-it/COMMANDS.md):
```
test -e data/Shinjuku || git clone https://gitlab.com/parclytaxel/Shinjuku.git data/Shinjuku
git -C data/Shinjuku checkout 3615babf001146507a1e9ec901cb3eabba9f5fd0
git -C data/Shinjuku rev-parse HEAD
OUT=$(mktemp -d)
nice -n 19 python3 code/compose_ms.py --paths data/paths_entry_xs27_3lkmz01iu1u8zw1221.json --in-apg xs27_3lkmz01iu1u8zw1221 --rot 3 --lane 12 --ph 0 --target xs26_oo0o4qabqiczx321 --out "$OUT/xs26_oo0o4qabqiczx321.rle"
sha256sum "$OUT/xs26_oo0o4qabqiczx321.rle" ../object/xs26_oo0o4qabqiczx321.rle
cmp "$OUT/xs26_oo0o4qabqiczx321.rle" ../object/xs26_oo0o4qabqiczx321.rle && echo IDENTICAL
cd ..
sh verify-it-yourself/run_checks.sh
```
Expected: the rebuilt RLE has sha256 66c43273daaa92e779282668a88799fa6971a1499e02933f3e33e93c4c2a800f, the same as
object/xs26_oo0o4qabqiczx321.rle in INDEX.csv, cmp prints IDENTICAL, and the last line is PASS.
