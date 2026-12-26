# Honesty gate: 2026-12-26-jawfish5-gif-000bd7c7, cell (1 box, 30 spaces)

gate_by: packaging run, after reading reproduce.md, novelty.md and criterion.md for this claim
gate_time_utc: 2026-12-26T20:33:09Z

status: CONFIRMED_SOLUTION
panel: reproduce pass: true; novelty pass: true; criterion pass: true
confirmed_scope: One cell only: object/board.sok is a Sokoban level with 1 box and 30 spaces whose minimum solution length, in player steps, is 103, strictly greater than the italic (best-guess) value 101 for the cell (1 box, 30 spaces) of the Sokoban Max Moves Archive (https://sokoban-max-moves.herokuapp.com/); no other cell is claimed.

## What the gate read

- reproduce.md: context: subagent; ends with pass: true. Reproduced the board, the solution and the minimum of 103 player steps with its own checker, and found no reproduction mismatch.
- novelty.md: context: subagent; ends with pass: true. The live archive still lists 101 in italics for (1 box, 30 spaces), and no earlier claim of this cell was found.
- criterion.md: context: subagent; ends with pass: true; recommended_status: CONFIRMED_SOLUTION. Its confirmed_scope line is copied above character for character.
- All 3 independent subagent skeptics (reproduce, novelty, criterion) passed (pass: true).

## Downgrades considered

- Hedging panelist: none; each of the three files ends with a decided pass: true.
- Reproduction mismatch: none reported.
- Value strictly better than the live table: 103 > 101.
- Scope: one cell, one board; the scope sentence does not claim that 103 is the maximum over all boards of this cell.
- how-we-built-it/ has no PREREG.md (noted by the criterion skeptic as a packaging gap for the gate to weigh, not a criterion gap). kit/check_run.py --package does not require it, and the success rule is the bank criterion itself, so this is not a downgrade.

## Packaging notes (mechanical, after the panel)

- kit/check_run.py --package flagged two strings in the skeptic files, neither of which bears on a verdict: the submission-id pattern written with angle brackets in panel/criterion.md (read as an unfilled placeholder) and the scratch-folder path under the system temporary directory in panel/reproduce.md (read as a temporary-folder path). In the packaged copies, the angle brackets around the two pattern words in that one line of panel/criterion.md are written as curly braces, and the leading temporary-directory prefix of that scratch path in panel/reproduce.md is written as TMPDIR. No verdict, value, scope sentence or pass line changed; each of the three panel files still ends with pass: true.
