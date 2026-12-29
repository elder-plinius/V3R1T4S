"""Run from the package root. Requires Python >= 3.8 and g++ with C++17.
The object order here is intentional: retain the solver's tile order, sort cells lexicographically.
"""
from pathlib import Path
from tempfile import TemporaryDirectory
from subprocess import run, check_output
from hashlib import sha256
import json

mask = '#./##/#./##/.#'
with TemporaryDirectory() as td:
    program = str(Path(td).resolve() / 'strip')
    run(['g++', '-std=c++17', '-O2', 'how-we-built-it/band.cpp', '-o', program], check=True)
    lines = check_output([program, mask, '11', '40', '90000000', '1700000', '1'], text=True).splitlines()
# Line zero is diagnostic output, including a machine-dependent time, not part of the witness.
tiles = []
for row in lines[1:]:
    cells = list(map(int, row.split()))
    if len(cells) != 14:
        raise SystemExit('bad row')
    tiles.append(sorted(zip(cells[::2], cells[1::2])))
figure = sorted(p for tile in tiles for p in tile)
result = dict(mask=mask, centre=[0, 0], figure=figure, tiles=tiles, k=len(tiles))
encoded = (json.dumps(result) + '\n').encode('ascii')
if sha256(encoded).hexdigest() != '46cc19b1eb6ea517a7c3b3450150609f0d44fae2a68cce7c3a5b6fdb85d678cf':
    raise SystemExit('unexpected intermediate solver output')
# Re-tile solver pieces 24 and 26 so that one becomes the half-turn of piece 23.
# Delete that pair. The other replacement is determined by set subtraction.
paired = {(-x,-y) for x,y in tiles[23]}
region = set(tiles[24]) | set(tiles[26])
if len(region)!=14 or not paired <= region:
    raise SystemExit('bad reduction')
remainder = sorted(region-paired)
tiles = [tile for i,tile in enumerate(tiles) if i not in (23,24,26)] + [remainder]
figure = sorted(p for tile in tiles for p in tile)
result = dict(mask=mask, centre=[0, 0], figure=figure, tiles=tiles, k=len(tiles))
encoded = (json.dumps(result) + '\n').encode('ascii')
print(len(tiles), 'tiles;', len(encoded), 'bytes;', sha256(encoded).hexdigest())
if encoded != Path('object/tiling.json').read_bytes():
    raise SystemExit('FAIL: different bytes')
print('Identical reconstruction: PASS')
