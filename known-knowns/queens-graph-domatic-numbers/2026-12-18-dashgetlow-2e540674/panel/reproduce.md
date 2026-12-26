# REPRODUCE — p1 lower bound for Q12

context: fresh subagent

**Verdict.** The saved partition proves tdom(Q12) ≥ 19. In the saved Corrigendum, Table 1 on p. 34 gives 18–20 for this entry (`../claim/sources/Lauri.txt`). This raises the table's lower endpoint by one. This report tests the construction only. It does not certify current novelty, exclude 20 or determine an exact value.

## Independent check

From `../claim/REPRODUCE.md`:

> For every target square and every label, require a DIFFERENT square of that label in its row, column or either diagonal. Intervening squares do not block. This includes the target's own label. No independence.

I wrote and ran `reproduce.py` before reading either supplied Python file. Run `python3 reproduce.py` from this directory. The checker reads `../claim/board.txt` and enforces a 12 × 12 grid of integer tokens whose set is exactly 0 through 18. One token per coordinate implies disjointness and complete coverage. Eight classes have size 7 (labels 0–7) and eleven have size 8 (8–18), for 144 squares.

From each square I stepped along all eight directions, starting one step away and continuing to the edge. Each ray covers exactly the squares in that direction. I checked for repeated neighbors and self-inclusion, then counted every label among these neighbors. For neighbor counts 1 through 7, the respective frequencies were 1324, 780, 376, 148, 64, 40 and 4. These sum to 2,736 = 144 × 19, with zero misses. Of the 144 own-label checks, 72 saw one other member, 60 saw two, 8 saw three and 4 saw four. Thus each class totally dominates Q12.

## Reproduction

From `../claim` I ran the following commands with Python 3.9.6, each in fresh processes with PYTHONHASHSEED set to 0, 1234 and random.

```
python3 ../panel/reproduce.py
python3 literal.py 19 board.txt
python3 rebuild.py board.txt
python3 rebuild.py
```

All exited zero with empty stderr and byte-identical stdout across runs of each command. The literal check reported the same sizes and zero misses. The six-seed check passed. The last command regenerated all 360 bytes exactly, and the independent checker accepted those bytes. I also checked the six seed lists against the board by mapping each index to (row, column) and rotating (r, c) to (c, 11−r). All 19 classes matched, each seed had distinct indices, and each returned to itself at its declared period.

Board SHA-256 `2e54067420fefa69de81c35d58cda330f6385200d3b3f3907374c7710cd549fe`

## Negative controls

The independent checker rejected a removed row, extra token, nonnumeric token, label 19, missing class and a single valid-alphabet substitution. Replacing the upper-left 10 with 11 kept all 19 labels but left 11 targets without a 10. The literal check agreed on every missed target. Both supplied programs rejected the changed board and truncated board while accepting the original via the same input stream. Separately, a synthetic class of 12 mutually nonattacking queens, one per row, dominated every outside square. The independent test found exactly the 12 queens themselves uncovered, detecting the distinction between ordinary and total domination.

pass: true
