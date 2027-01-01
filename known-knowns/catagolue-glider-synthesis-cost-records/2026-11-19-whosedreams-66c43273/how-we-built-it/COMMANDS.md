# Commands (from the harvest run folder; RUN_DIR is that folder)

Environment: Python 3.13 venv with python-lifelib 2.5.6, numpy, tqdm; Shinjuku at data/Shinjuku (commit
3615babf001146507a1e9ec901cb3eabba9f5fd0). All jobs ran with nice -n 19.

1. Sweep (5 shards; this object came from shard 0):
   `LT_MEM=150 nice -n 19 venv/bin/python code/sweep1g.py --inputs attempts/sweep1g/inputs_xs24-28.txt --shard 0 --nshards 5 --out attempts/sweep1g/out_0.txt`
   Output line (data/sweep1g_out_0_hits.txt): `xs27_3lkmz01iu1u8zw1221 10 3 12 0 1 xs26_oo0o4qabqiczx321`
2. Lookup against cached Catagolue cost tables (code/lookup1g.py) gave the candidate line in
   data/candidate_line_1010.txt: `IMPROVE xs26_oo0o4qabqiczx321 new 11 cur 35 from xs27_3lkmz01iu1u8zw1221 10 rot 3 lane 12 ph 0 per 1`
3. Shinjuku route of the input (code/extract_paths.py writes attempts/multistage/paths.json; the entry used is
   data/paths_entry_xs27_3lkmz01iu1u8zw1221.json, 3 stages, 10 gliders).
4. Stitch and verify (the earlier driver of the same two commands, with compose_ms.py's default stage-0 spacing,
   i.e. no --pre; batch_ms2.sh in code/ is the later driver that adds --pre 32/0/128 and gives the same RLE logic):
   `nice -n 19 venv/bin/python code/compose_ms.py --in-apg xs27_3lkmz01iu1u8zw1221 --rot 3 --lane 12 --ph 0 --target xs26_oo0o4qabqiczx321 --out attempts/compose_tmp/xs26_oo0o4qabqiczx321.ms.rle`
   `nice -n 19 venv/bin/python code/verify_synthesis.py --rle attempts/compose_tmp/xs26_oo0o4qabqiczx321.ms.rle --target xs26_oo0o4qabqiczx321 --out attempts/compose_tmp/xs26_oo0o4qabqiczx321.ms.json`
   Logs: data/xs26_oo0o4qabqiczx321.mlog, data/xs26_oo0o4qabqiczx321.ms.json. The stitched RLE is byte-identical to object/xs26_oo0o4qabqiczx321.rle.
The only change to the copied code is the first `cd` line of batch_ms2.sh, whose absolute path was replaced by RUN_DIR.
Two earlier single-stage attempts for this object (code not packaged) failed, because the input's Catagolue RLE is
multi-stage; the multi-stage stitch above is what produced the claimed RLE.

## Rebuild from a clean copy of this package

The commands in steps 1-4 above are the harvest run's own commands. They ran in the harvest run folder, and
step 4 relies on attempts/multistage/paths.json, which compose_ms.py reads by default and which this package
does not contain. To rebuild object/xs26_oo0o4qabqiczx321.rle from this package alone, with no attempts/ folder, run the
following from the how-we-built-it/ folder, in a fresh shell. It needs git, python3 with python-lifelib 2.5.6 (numpy is
installed with it) and network access once, to clone Shinjuku.

The Shinjuku checkout goes at data/Shinjuku inside how-we-built-it/, beside code/; compose_ms.py loads it from
there, pinned to commit 3615babf001146507a1e9ec901cb3eabba9f5fd0. --paths names the route of the input xs27_3lkmz01iu1u8zw1221
(3 stages, 10 gliders) packaged in data/paths_entry_xs27_3lkmz01iu1u8zw1221.json. The stitched RLE is written to a fresh temporary directory, with compose_ms.py's default stage-0 spacing (no --pre), as in the harvest run.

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

Expected: rev-parse prints 3615babf001146507a1e9ec901cb3eabba9f5fd0; compose_ms.py ends with a line
"wrote $OUT/xs26_oo0o4qabqiczx321.rle"; both sha256sum lines are
66c43273daaa92e779282668a88799fa6971a1499e02933f3e33e93c4c2a800f,
the sha256 of object/xs26_oo0o4qabqiczx321.rle in INDEX.csv and SHA256SUMS; cmp prints IDENTICAL; the last line of run_checks.sh is PASS.
