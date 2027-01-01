# Run it yourself

## Standard-library check (no installs)
From this folder, in a fresh shell:
```
sh verify-it-yourself/run_checks.sh
```
Expected output (also in verify-it-yourself/RECEIPTS.md):
```
gen0: population 105, 21 components, all gliders
rewind T=7016: ok
rewind T=9892: ok
forward: exact repeat from generation 3840, period 1, population 25
final object: matches xs25_69ar1mkiczx643 exactly, nothing else live
cost: 21 gliders < table cost 49
result: {'ok': True, 'target': 'xs25_69ar1mkiczx643', 'n_gliders': 21, 'rewind_ok': True, 'periodic_from': 3840, 'period': 1, 'final_population': 25, 'final_matches_target': True, 'table_cost': 49}
PASS
```
The `result:` line is the checker's summary; the last line is PASS.

Controls: `python3 verify-it-yourself/life_check.py --rle object/xs25_69ar1mkiczx643.rle --target xs25_69ar1mkiczx643 --table-cost 49 --controls --controls-skip-rewind --control-positive xs27_cikm1da4ozxd8711`
drops each glider in turn (none of the 21 sub-patterns should build the target; leaving out the one added glider
should build xs27_cikm1da4ozxd8711, the published 20-glider route). Output from this run is in verify-it-yourself/RECEIPTS.md.

## Live cost
Open https://catagolue.hatsya.com/object/xs25_69ar1mkiczx643/b3s23 and read the `#CSYNTH xs25_69ar1mkiczx643 costs N gliders` line. The claim
holds while N is greater than 21.

## lifelib route (as the finder ran it)
Needs python-lifelib 2.5.6 and a Shinjuku checkout (https://gitlab.com/parclytaxel/Shinjuku, commit
3615babf001146507a1e9ec901cb3eabba9f5fd0, 2026-10-27) at `data/Shinjuku` beside `code/`:
```
python how-we-built-it/code/verify_synthesis.py --rle object/xs25_69ar1mkiczx643.rle --target xs25_69ar1mkiczx643
```
Expected: JSON with "ok": true, "n_gliders": 21, "rewind_ok": true, "final_apgcode": "xs25_69ar1mkiczx643", "period": 1 and the live
cost (49 on 2026-11-19; see how-we-built-it/data/verify_xs25_69ar1mkiczx643_rerun.json).

## Rebuild the object
how-we-built-it/COMMANDS.md records the sweep, lookup, stitching and verification commands of the harvest run.
Those stitching commands ran in the harvest run folder and read attempts/multistage/paths.json, which is not in
this package. To rebuild object/xs25_69ar1mkiczx643.rle from a clean copy of this package, with no attempts/ folder, run from
the how-we-built-it/ folder (details and expected output: "Rebuild from a clean copy of this package" in
how-we-built-it/COMMANDS.md):
```
test -e data/Shinjuku || git clone https://gitlab.com/parclytaxel/Shinjuku.git data/Shinjuku
git -C data/Shinjuku checkout 3615babf001146507a1e9ec901cb3eabba9f5fd0
git -C data/Shinjuku rev-parse HEAD
OUT=$(mktemp -d)
nice -n 19 python3 code/compose_ms.py --paths data/paths_entry_xs27_cikm1da4ozxd8711.json --in-apg xs27_cikm1da4ozxd8711 --rot 1 --lane -2 --ph 0 --target xs25_69ar1mkiczx643 --out "$OUT/xs25_69ar1mkiczx643.rle" --pre 32
sha256sum "$OUT/xs25_69ar1mkiczx643.rle" ../object/xs25_69ar1mkiczx643.rle
cmp "$OUT/xs25_69ar1mkiczx643.rle" ../object/xs25_69ar1mkiczx643.rle && echo IDENTICAL
cd ..
sh verify-it-yourself/run_checks.sh
```
Expected: the rebuilt RLE has sha256 2dc7924d56593acd0b25c831b4ffe583fa5b35246901ca7b388abac7c73d43a7, the same as
object/xs25_69ar1mkiczx643.rle in INDEX.csv, cmp prints IDENTICAL, and the last line is PASS.
