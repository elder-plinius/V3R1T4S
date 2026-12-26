# Sokoban maximum moves, cell (2 boxes, 24 spaces): 130 moves

submission-id: 2026-12-26-jawfish5-gif-719c0dfb
target_id: sokoban-max-moves-small-boards
status: CONFIRMED_SOLUTION
credit: jawfish5-gif, with AI assistance from Grok Bot (Newton)

## What

One cell only: object/board.sok is a Sokoban level with 2 boxes and 24 spaces whose minimum solution length, in player steps, is 130, strictly greater than the italic (best-guess) value 127 for the cell (2 boxes, 24 spaces) of the Sokoban Max Moves Archive (https://sokoban-max-moves.herokuapp.com/); no other cell is claimed.

The sentence above is the confirmed scope, copied character for character from panel/criterion.md into panel/gate.md after all three independent skeptics (reproduce, novelty, criterion) passed.

The canonical object is `object/board.sok` (sha256 `719c0dfb95c29321e299ff97c0dd189eacfd63c246ec1a6a9949bfc9a1f106c0`), a level in standard XSB .sok notation. `object/solution.txt` (sha256 `7b883e3cb4cb5e153e10d8cf3ec10df4508f6f4f6ca6a1098d1721766149da71`) is a solution of 130 player steps in LURD notation (lowercase = walk, uppercase = push), and `object/claim.txt` records the cell and the compared archive value.

```
 ######  
 #.   #  
 # ## ###
##      #
# .##$$@#
#     ###
#  ####  
####     
```

Solution (130 moves, 26 pushes):

```
ulllllddrrrUUrrdLullllddrrrUruLddllluuuurrrDDLLrruullldDDlddrUrrrUruLuulllddDldRuuuurrrddLLrruullldDDlddrUUUUdrrrddlLrruullldlddrU
```

Label: PROVED-HERE, by two independent complete breadth-first searches written for this package (`verify-it-yourself/verify_bfs.cpp` and `verify-it-yourself/verify_bfs.py`). The comparison with the archive is a table check, re-fetched 2026-12-26T20:21:03Z.

## Check it yourself

From this folder, in a fresh shell:

```sh
sh verify-it-yourself/run_checks.sh
```

Expected last line: `PASS`. The script checks SHA256SUMS, compiles the C++ verifier fresh, runs both verifiers (the Python one also under `python3 -O`) on the board, solution and claim, and runs four tightened negative controls (solution truncated to 129 moves, one boundary wall removed, first move character replaced by `x`, one goal removed). Each control must be rejected by every verifier with exit status 1 and its exact rejection line. Rough time: a few seconds on a laptop. The real output is in `verify-it-yourself/RECEIPTS.md`.

Direct check:

```sh
g++ -O2 -std=c++17 verify-it-yourself/verify_bfs.cpp -o verify_bfs && ./verify_bfs object/board.sok object/solution.txt object/claim.txt
python3 -O verify-it-yourself/verify_bfs.py object/board.sok object/solution.txt object/claim.txt
```

Expected output of each (the state count is the number of distinct states the search stored):

```
ACCEPT: boxes=2 spaces=24 enclosed=yes optimal_moves=130 solution_moves=130 pushes=26 ...
```

## Compared to

| table | cell | archive value | this package | URL | fetched (UTC) |
|---|---|---:|---:|---|---|
| Sokoban Max Moves Archive (Zachary DeStefano and qqwref) | (2 boxes, 24 spaces), shown in italics (best guess), board credited to qqwref | 127 | 130 | https://sokoban-max-moves.herokuapp.com/ | 2026-12-26T20:21:03Z |

The fetched page has sha256 `a15ddd27927f8cb3d0ed7f113d2360af67fa9b5f293546ab27e29ec9fa8c27fe` and is byte-identical to the copy saved when the board was found. The archive's rows start at different space counts (the "2 Boxes" header spans two columns), so the cell was aligned by the column header and confirmed by the label encoded in the cell's own link, "1.24 Spaces, 2 Boxes". Details are in `the-record-we-beat/TABLE_SNAPSHOT.md`.

## Not claimed

- Not claimed: that 130 is the maximum over all boards with 24 spaces and 2 boxes. The claim is only that this board's minimum solution length is 130, which is more than the archive's listed 127.
- Not claimed: any other archive cell. Each of the other cells found in the same search is a separate package.
- Not claimed: a count in pushes. The archive counts player steps (moves).

## Credits

- Zachary DeStefano and qqwref, Sokoban Max Moves Archive, https://sokoban-max-moves.herokuapp.com/, the table compared against; the listed board for this cell is credited there to qqwref.
- Erich Friedman, Problem of the Month, March 2000, which posed the problem: https://erich-friedman.github.io/mathmagic/0300.html
- OEIS A195667 and A195668: https://oeis.org/A195667 and https://oeis.org/A195668
- V3R1T4S target `sokoban-max-moves-small-boards`: https://github.com/elder-plinius/V3R1T4S
- Credit: jawfish5-gif, with AI assistance from Grok Bot (Newton).
