# How we found it

contributor text, unverified

The brief was the V3R1T4S target `sokoban-max-moves-small-boards`: find a Sokoban level with exactly n floor squares and k boxes whose minimum solution, in player steps, is strictly longer than the italic (best-guess) value listed for that cell on the Sokoban Max Moves Archive.

The search (`how-we-built-it/opt_sokoban.cpp`) starts from boards listed by the archive, changes the shape of the floor and the positions of the boxes, goals and player, and scores each candidate by an exact breadth-first search over player steps. It keeps candidates that beat the listed value. Boards found earlier in the search were used as seeds for later cells.

The board in this package, for the cell (2 boxes, 24 spaces), scored 130 against the listed 127. It was then checked by two separately written complete breadth-first searches (`verify-it-yourself/`), which also replay the saved 130-move solution.

Nothing here is a proof; the proof is the rerunnable check in `verify-it-yourself/`.
