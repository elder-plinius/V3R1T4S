role: novelty
context: subagent
date: 2026-12-26
package: 2026-12-26-jawfish5-gif-000bd7c7
cell: (1 box, 30 spaces)
claimed_value: 103
baseline_value: 101

# Novelty review: (1 box, 30 spaces)

Independent novelty check of the claim that this package's board has optimal length 103, against the archive baseline 101.

## Live archive check

- URL checked: https://sokoban-max-moves.herokuapp.com/
- First fetch: 2026-12-26T20:26:02Z (HTTP 200, `date: Sat, 26 Dec 2026 20:26:02 GMT`), sha256 `a15ddd27927f8cb3d0ed7f113d2360af67fa9b5f293546ab27e29ec9fa8c27fe`
- Refetch: 2026-12-26T20:30:30Z, HTTP 200, identical sha256
- Page legend: "Best guesses are in italics and proven best for the column are in bold."
- Cell (1 box, 30 spaces): displayed value **101**, markup italics (`<i>`), so it is a best guess / lower bound and the cell is open.
- Column alignment was confirmed from the cell link label, which decodes to the matching spaces and box count. The "2 Boxes" row header uses a colspan, so a naive cell count shifts that row; the label check avoids that shift.

## Archive board linked from the cell

The cell links to an archive board by Lego_by_Leo. Decoded from the builder URL with the site's own encoding:

```
#####  ####
#@  ####  #
#         #
###$####  #
  #  ### ##
  ##      #
   #.##   #
   ########
```

Package board:

```
 #####   
 #   #   
 # #$##  
 #    ###
 # ##  .#
 # ### ##
## ###  #
#       #
#   ## @#
#########
```

The two boards are different layouts. Their wall shapes are not equivalent under rotation or reflection. Both have the stated box count and the stated number of interior floor squares for this cell. The package board is therefore a different board, and its claimed optimal length 103 is strictly higher than the archive value 101 (+2).

## V3R1T4S prior claims

- Local checkout `/workspace/v3r1t4s-audit/repo` read only, HEAD `f74d96a764569e8c1b6c59984784c593bca07cc4` (2026-12-18), identical to `git ls-remote` of `https://github.com/elder-plinius/V3R1T4S.git` HEAD/main at check time.
- `known-knowns/` has no Sokoban submission directory. The only `known-knowns` hit for "sokoban" is a charter list that names the open target `sokoban-max-moves-small-boards`; it does not claim this cell.
- The target statement itself is in `known-unknowns/graphs-games-automata/sokoban-max-moves-small-boards.md`, which describes the open problem and does not record a solved cell.
- `gh` was not authenticated. Pull requests were checked another way:
  - Public PR search `https://github.com/elder-plinius/V3R1T4S/pulls?q=is%3Apr+sokoban` returned Open 0, Closed 0, 0 results. The issues search for "sokoban" returned "No results matched your search".
  - GitHub search API `repo:elder-plinius/V3R1T4S sokoban` returned `total_count: 0`.
  - All pull requests were listed through the GitHub connector (`state=all`, 16 pages, numbers 1 through 1604). No title, body, or head ref mentions sokoban or this package id.

## Web prior art

Targeted searches included `sokoban-max-moves`, Sokoban maximum moves for this cell, `sokoban-max-moves.herokuapp.com` updates, DeStefano/qqwref 2026 records, and GitHub/OEIS hits. Results pointed back to the live archive, OEIS A195667/A195668, Erich Friedman's March 2000 page, and MZRG rectangular puzzles. No newer published table or post updating these four cells was found.

- OEIS A195668 b-file (1 box), fetched 2026-12-26: terms run only through n = 20, ending a(20) = 57. It does not list n = 28 or n = 30.
- OEIS A195667 b-file (any number of boxes): terms run only through n = 20, ending a(20) = 146.
- Friedman, https://erich-friedman.github.io/mathmagic/0300.html, "Last updated 10/24/12": small-n tables stop at n = 13, and the page points to DeStefano's site for later results.
- MZRG, https://mzrg.com/sokoban/: longest rectangular puzzles with no internal walls, not the small-board (boxes, spaces) table.

## Verdict

The live archive still shows 101 in italics for (1 box, 30 spaces). The linked archive board is a different board. No V3R1T4S pull request or `known-knowns/` entry claims this cell, and no newer published record above 101 was found. The claimed 103 strictly beats the known record.

pass: true
