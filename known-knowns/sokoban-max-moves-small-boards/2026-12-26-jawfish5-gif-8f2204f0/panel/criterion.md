role: criterion
context: subagent
date: 2026-12-26
package: 2026-12-26-jawfish5-gif-8f2204f0
cell: (2 boxes, 26 spaces)
claimed_value: 155
baseline_value: 142
recommended_status: CONFIRMED_SOLUTION
confirmed_scope: One cell only: object/board.sok is a Sokoban level with 2 boxes and 26 spaces whose minimum solution length, in player steps, is 155, strictly greater than the italic (best-guess) value 142 for the cell (2 boxes, 26 spaces) of the Sokoban Max Moves Archive (https://sokoban-max-moves.herokuapp.com/); no other cell is claimed.

# Criterion review: 2026-12-26-jawfish5-gif-8f2204f0

Independent criterion audit of one package against the bank target `sokoban-max-moves-small-boards` (bank/targets.json and known-unknowns/graphs-games-automata/sokoban-max-moves-small-boards.md), kit/RULES.md, kit/SUBMIT.md, kit/check_run.py and the conventions of the Sokoban Max Moves Archive. Scratch work was done outside the package; no file in the package other than this one was written.

## 1. The criterion, read literally

Success criterion (bank): a Sokoban level with exactly n floor squares and k boxes, for a cell (n, k) that the live archive shows in italics (a best guess) at claim time, whose minimum number of player steps to solve, certified by a complete BFS over the level's state space, is strictly greater than the archive's value for that cell. Bold cells (proven column maxima) and plain cells (computed values) do not count.

Partial wins: p1 "Each further italic archive cell (n, k) beaten in the same way counts as one more partial win." p2 an exhaustive proof that an italic value is optimal.

Status mapping: the success criterion is stated for a single cell ("a cell (n, k)"), and p1 only covers cells beyond the first one beaten. Rule 4 requires one object or table cell per claim, so each package is judged on its own cell. This package beats one italic cell in the way the success criterion describes, so it meets the full success criterion and the recommended status is CONFIRMED_SOLUTION, not CONFIRMED_PARTIAL. p1 would apply only to extra cells bundled into one claim, which this package does not do. The honesty gate owns the final status word.

## 2. Archive conventions, checked against the live page

One plain GET of https://sokoban-max-moves.herokuapp.com/ with a User-Agent naming V3R1T4S: HTTP 200 at 2026-12-26T20:27:04Z, sha256 a15ddd27927f8cb3d0ed7f113d2360af67fa9b5f293546ab27e29ec9fa8c27fe, byte-identical to the sha256 recorded in the-record-we-beat/TABLE_SNAPSHOT.md (fetched 2026-12-26T20:21:03Z).

- Cell alignment: the "2 boxes" row header spans columns, so the cell was located by its column header and confirmed by the label encoded in the cell's own link. Cell (2 boxes, 26 spaces): value 142, wrapped in italics, listed board credited to qqwref. Italic, so the cell is open for this target.
- The page's own inline decoder for the /build/ links was used to decode all 129 linked archive boards. For every decoded board, the number of non-wall squares enclosed by walls (outside padding excluded) equals the spaces count in its label, and the box count equals the label's box count (one board, labelled "29 Spaces, 3 Boxes", decodes to 31 enclosed squares; it is not one of the four cells here and does not affect this package). Every archive board has exactly one player, goals equal to boxes, and one 4-connected floor region fully reachable by the player.
- Spaces include the squares under the player, boxes and goals. 21 archive boards start with the player on a goal (+) and 45 start with a box on a goal (*), so both are allowed; this package's board uses neither, which is also allowed.
- Moves: a breadth-first search written for this review, counting every one-step player movement including pushes, reproduces the listed values of the archive's own decoded boards for (1 box, 27 spaces) = 87, (1 box, 28 spaces) = 90, (1 box, 30 spaces) = 101, (2 boxes, 23 spaces) = 124, (2 boxes, 24 spaces) = 127 and (2 boxes, 26 spaces) = 142. So the archive counts player steps, not pushes.

## 3. This package's object

object/board.sok, sha256 8f2204f00bbf3f7ec93b350cc254dadae0c6821098a146e03f9200d9ac0017de:

- Enclosed floor squares (spaces), counted independently: 26. Boxes: 2. Goals: 2. Players: 1. One connected floor region, every floor square reachable by the player, standard XSB characters only. Matches the cell (2 boxes, 26 spaces).
- Independent complete BFS over (player cell, box set) states, one player step per edge: minimum 155 player steps (2444 states stored). 155 > 142.
- object/solution.txt replayed move by move: legal throughout, 155 steps, 16 pushes, ends with every box on a goal. Label PROVED-HERE in the README is consistent with a complete BFS.
- object/claim.txt, INDEX.csv, the-record-we-beat/TABLE_SNAPSHOT.md and README "## Compared to" all give cell (2 boxes, 26 spaces), value 155, archive value 142.

## 4. V3R1T4S submission rules

- Rule 4, one table cell per claim: the package holds one board and claims only (2 boxes, 26 spaces). Pass.
- Submission id: 2026-12-26-{credit}-{sha8} with credit jawfish5-gif and sha8 8f2204f0, equal to the first 8 hex digits of sha256(object/board.sok); the README submission-id line and the folder name agree. The UTC date of the recorded fetch is 2026-12-26. Pass.
- AI disclosure: README credit line and Credits both read "jawfish5-gif, with AI assistance from Grok Bot (Newton)". A scan of the package found no other model or provider name. Pass.
- README sections What, Check it yourself, Compared to, Not claimed, Credits are present; HOW_WE_FOUND_IT.md is marked "contributor text, unverified"; the-record-we-beat/TABLE_SNAPSHOT.md gives URL, UTC fetch time, HTTP 200 and page sha256. Credits name DeStefano and qqwref, the listed board's author qqwref, Friedman and OEIS. Pass.
- Status line in README is "PROMISING (pre-panel draft, ...)", which does not upgrade anything. No banned hype words found in the claim text.
- Proposed scope in README "## What" is exactly the confirmed_scope line above: one sentence, one cell, no claim that 155 is the maximum for the cell, no other cell.
- Rule 5, table access: the snapshot records one plain curl GET with User-Agent V3R1T4S-check, HTTP 200. This review's own fetch was also one plain request. Pass.

## 5. Notes that do not change the verdict

- how-we-built-it/ has no PREREG.md; BUILD.md says none was saved and that the exact seed files and commands of the original run were not recorded. SUBMIT.md lists PREREG.md among the how-we-built-it contents, but check_run.py --package does not require it, and the success rule here is the bank criterion itself. Packaging gap for the gate to weigh, not a criterion gap.
- SHA256SUMS matched every listed file when checked, but it does not yet list panel/ files (panel/reproduce.md is present). It must be regenerated after the panel and gate files are in place, before check_run.py --package.

## Verdict

The board meets the archive's conventions for (2 boxes, 26 spaces), its minimum in player steps is 155, and 155 is strictly greater than the italic archive value 142 on the live page. The package claims exactly this one cell, with the correct id and disclosure. This meets the full success criterion.

pass: true
