---
role: reproduce
context: subagent
date: 2026-12-26
package: 2026-12-26-jawfish5-gif-719c0dfb
cell: (2 boxes, 24 spaces)
claimed_value: 130
baseline_value: 127
---

# Reproduce skeptic report: 2026-12-26-jawfish5-gif-719c0dfb

Verdict: every reproduce check passed. The board `object/board.sok` has exactly 2 box(es) and 24 interior spaces, its minimum solution length in player steps is 130, and `object/solution.txt` is a legal solution of exactly 130 moves. 130 > 127, the archive's italic value for this cell.

## 1. Clean-copy run of the package checks

Commands (clean copy made with `cp -a` into `TMPDIR/skeptic-reproduce/`):

```sh
cp -a /workspace/v3r1t4s-hunt/sokoban-packages/2026-12-26-jawfish5-gif-719c0dfb TMPDIR/skeptic-reproduce/
cd TMPDIR/skeptic-reproduce/2026-12-26-jawfish5-gif-719c0dfb
bash verify-it-yourself/run_checks.sh
sha256sum -c SHA256SUMS
find . -type f | sort   # compared before and after the run
```

Results:

- `run_checks.sh` exit status 0, last line `PASS`.
- Step 1: `SHA256SUMS: all OK`. Step 2: C++ verifier compiled with `g++ -O2 -Wall -Wextra -std=c++17`, no compiler warnings.
- Step 3, positive checks, all three runs identical: `ACCEPT: boxes=2 spaces=24 enclosed=yes optimal_moves=130 solution_moves=130 pushes=26 states=4498 archive_italic_moves=127 margin=3`.
- Step 4, negative controls, each rejected by the C++ verifier, the Python verifier and the Python verifier under `python3 -O`, exit status 1 with the exact rejection line:
  - (a) solution truncated to 129 moves: `REJECT: solution length 129 differs from claimed optimal_moves 130`
  - (b) boundary wall at row 1, column 3 replaced by a space: `REJECT: floor is not enclosed: the player region reaches the outside from row 1, column 3`
  - (c) first solution character replaced by `x`: `REJECT: illegal move character 'x' at position 1`
  - (d) one goal `.` replaced by a floor space: `REJECT: box count 2 differs from goal count 1`
  - usage errors exit 2 in both verifiers.
- Step 5: no `__pycache__`, `*.pyc`, compiled binary, `.DS_Store` or hidden file left; `SHA256SUMS` still all OK. An independent file listing before and after the run showed no file added or removed, and a separate search found no `__pycache__`, `*.pyc` or `*.o`.

## 2. Checksums

`sha256sum -c SHA256SUMS` on the clean copy and on the package directory: every listed file OK (14 files). `object/board.sok` sha256 `719c0dfb95c29321e299ff97c0dd189eacfd63c246ec1a6a9949bfc9a1f106c0`, which matches the `sha256` column of `INDEX.csv` and the id suffix of the package name. No `panel/*.md` files from other reviewers were present when this was checked.

## 3. Independent verifier

A separate checker, `TMPDIR/skeptic-reproduce/indep_check.py` (Python standard library only), was written for this review from the rules of Sokoban. It does not import or call `verify_bfs.cpp` or `verify_bfs.py`. Command:

```sh
cd TMPDIR/skeptic-reproduce && python3 indep_check.py 2026-12-26-jawfish5-gif-719c0dfb
```

Method:

- The board is padded with a one-cell border. Exterior cells are found by flooding from the border through non-wall cells. Interior spaces are the non-wall cells not reached from the outside. This is compared with the cells reachable from the player, so a leak or an unreachable interior pocket would show up as a mismatch.
- Complete forward BFS over (player cell, sorted tuple of box cells), one player step per edge, exploring the whole reachable state graph (it does not stop at the first solved state).
- A second, backward BFS starts from every solved reachable state and walks predecessor moves (undoing walks and pushes) to get the distance of the start independently.
- A third enumeration counts push-normalised configurations (player position reduced to the minimum cell of its reachable region).
- The solution is replayed move by move with explicit checks: lowercase move into a box, uppercase push with no box, push into a wall or box, walk into a wall.

Board: 8 rows x 9 cols; sha256 `719c0dfb95c29321e299ff97c0dd189eacfd63c246ec1a6a9949bfc9a1f106c0`.

Space and object counts:

- Interior spaces (non-wall, not reachable from outside): 24. Player-reachable cells: 24. Equal, so the floor is enclosed and no exterior cell is counted.
- Interior is a single 4-connected component of 24 cells. Diagonal contacts between interior and exterior non-wall cells: 0.
- Row-by-row recount of interior spaces: [0, 4, 2, 6, 5, 5, 2, 0], sum 24.
- All non-wall characters in the file: 38; the 14 outside the walls are exterior padding and are correctly excluded.
- Boxes: 2. Goals: 2. Players: 1. Only standard XSB characters. Every box and goal lies inside the interior.

Solution length:

- Forward BFS minimum: 130 moves.
- Backward BFS distance of the start: 130 moves. Agrees with the forward BFS.
- `object/solution.txt`: one newline-terminated line, 130 characters, replays legally, 26 pushes, ends with every box on a goal. The board is solved for the first time exactly at move 130; no shorter prefix is solved. The solution truncated to 129 moves is not solved.
- Claimed `optimal_moves` 130 equals the BFS minimum and the solution length.

BFS state counts (independent):

- Distinct states reachable from the start: 4537.
- States at distance < 130: 4497. States at distance exactly 130: 4.
- Solved states among all reachable states: 22.
- States reached by the backward BFS from solved states: 1313 (states that cannot reach any solved state are not reached backwards, as expected).
- Push-normalised configurations reachable: 223, of which 1 is solved.
- The package verifiers report `states=4498`. That equals the number of states at distance <= 130 that their search stored before stopping; it is a bookkeeping count, not part of the claim, and the minimum length agrees.

Adversarial checks (independent):

- Removing the boundary wall at row 1, column 3: interior count drops to 0 and the player-reachable region grows to 77 cells, so the leak is detected and the space count changes.
- Replacing one goal `.` by a floor space: boxes 2, goals 1, mismatch detected.
- The solution with every letter lowercased is rejected (lowercase move into a box at move 12).
- `x` as the first solution character is rejected as an illegal character.
- Off-by-one space counting: the interior count, the player-reachable count and the row-by-row sum all give 24; counting every non-wall character in the file would give 38, which would wrongly include exterior padding.

Checker self-test: on the tiny board `#####/#@$.#/#####` the checker gives spaces 3, forward minimum 1, backward distance 1.

## 4. Baseline

The archive page https://sokoban-max-moves.herokuapp.com/ was fetched again during this review (HTTP 200). Its sha256 is `a15ddd27927f8cb3d0ed7f113d2360af67fa9b5f293546ab27e29ec9fa8c27fe`, identical to the snapshot hash recorded in `the-record-we-beat/TABLE_SNAPSHOT.md`. Reading the table with the row-header colspan taken into account, the cell (2 boxes, 24 spaces) shows 127 in italics, and the cell's link label decodes to "1.24 Spaces, 2 Boxes.qqwref.". `claim.txt` and `INDEX.csv` give the same baseline 127.

## 5. Caveats

- This report covers reproduction only: board counts, legality and optimality of the solution, and the comparison value. Whether the result is new, and whether it meets the target's criterion, are for the other reviewers.
- The claim checked is that this board's minimum solution length is 130, which is above the listed 127. It is not a claim that 130 is the maximum over all boards with this cell.
- The independent checker and its outputs were kept in `TMPDIR/skeptic-reproduce/`, outside the package, and that folder is removed after the review.

pass: true
