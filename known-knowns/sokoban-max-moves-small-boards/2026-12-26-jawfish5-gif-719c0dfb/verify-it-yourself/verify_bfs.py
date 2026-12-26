#!/usr/bin/env python3
"""verify_bfs.py -- independent Sokoban checker (Python 3, standard library only).

Usage:  python3 verify_bfs.py <board.sok> <solution.txt> <claim.txt>

Written separately from verify_bfs.cpp. It uses absolute (x, y) coordinates, a frozenset of box
positions, and a deque breadth-first search that expands whole levels, so the first level at which a
solved state appears is the minimum number of player steps.

Checks: standard XSB characters; exactly one player; boxes = goals >= 1; one enclosed floor component
containing every box and goal; spaces = all non-wall squares of that component; claim.txt names this
cell and a claimed optimum; solution.txt is one LURD line (lowercase walk, uppercase push) that replays
legally and ends solved; the complete BFS minimum equals the claimed count and the solution length;
the claimed count strictly exceeds the archive value in claim.txt.

Exit status: 0 = accepted, 1 = mathematical rejection (a line "REJECT: ..."), 2 = usage or I/O error.
"""
import sys
from collections import deque

DIRS = {"u": (0, -1), "d": (0, 1), "l": (-1, 0), "r": (1, 0)}
BOARD_CHARS = set("# @+-$*.")


def reject(msg):
    sys.stdout.write("REJECT: " + msg + "\n")
    return 1


def read_text_lines(path):
    with open(path, "rb") as f:
        data = f.read().decode("utf-8")
    data = data.replace("\r\n", "\n")
    lines = data.split("\n")
    if lines and lines[-1] == "":
        lines.pop()
    return lines


def main(argv):
    if len(argv) != 4:
        sys.stderr.write("usage: verify_bfs.py <board.sok> <solution.txt> <claim.txt>\n")
        return 2
    try:
        board = read_text_lines(argv[1])
        sol_lines = read_text_lines(argv[2])
        claim_lines = read_text_lines(argv[3])
    except (OSError, UnicodeDecodeError) as e:
        sys.stderr.write("cannot read input: %s\n" % e)
        return 2

    # claim
    claim = {}
    for raw in claim_lines:
        t = raw.strip()
        if not t or t.startswith("#"):
            continue
        if ":" not in t:
            return reject("claim.txt line is not 'key: value': " + t)
        k, v = t.split(":", 1)
        claim[k.strip()] = v.strip()
    vals = {}
    for key in ("boxes", "spaces", "optimal_moves", "archive_italic_moves"):
        v = claim.get(key, "")
        if not (v.isascii() and v.isdigit() and len(v) <= 9):
            return reject("claim.txt lacks a non-negative integer '%s'" % key)
        vals[key] = int(v)

    # board
    while board and not board[-1].strip():
        board.pop()
    if not board or max(len(r) for r in board) == 0:
        return reject("board is empty")
    width = max(len(r) for r in board)
    grid = [r.ljust(width) for r in board]
    height = len(grid)
    players = []
    nbox = ngo = 0
    for y, row in enumerate(grid):
        for x, ch in enumerate(row):
            if ch not in BOARD_CHARS:
                shown = "tab" if ch == "\t" else "'%s'" % ch
                return reject("invalid board character %s at row %d, column %d" % (shown, y + 1, x + 1))
            if ch in "@+":
                players.append((x, y))
            nbox += ch in "$*"
            ngo += ch in ".+*"
    if len(players) != 1:
        return reject("player count %d is not 1" % len(players))
    if nbox == 0:
        return reject("board has no boxes")
    if nbox != ngo:
        return reject("box count %d differs from goal count %d" % (nbox, ngo))

    start_p = players[0]
    seen = {start_p}
    frontier = [start_p]
    while frontier:
        nxt = []
        for (x, y) in frontier:
            for dx, dy in DIRS.values():
                qx, qy = x + dx, y + dy
                if not (0 <= qx < width and 0 <= qy < height):
                    return reject("floor is not enclosed: the player region reaches the outside from row %d, column %d" % (y + 1, x + 1))
                if grid[qy][qx] != "#" and (qx, qy) not in seen:
                    seen.add((qx, qy))
                    nxt.append((qx, qy))
        frontier = nxt
    floor = frozenset(seen)
    boxes0 = frozenset((x, y) for (x, y) in floor if grid[y][x] in "$*")
    goals = frozenset((x, y) for (x, y) in floor if grid[y][x] in ".*+")
    all_boxes = sum(row.count("$") + row.count("*") for row in grid)
    all_goals = sum(row.count(".") + row.count("+") + row.count("*") for row in grid)
    if len(boxes0) != all_boxes or len(goals) != all_goals:
        return reject("a box or goal lies outside the player's floor component")
    spaces = len(floor)
    if nbox != vals["boxes"]:
        return reject("board has %d boxes, claim says %d" % (nbox, vals["boxes"]))
    if spaces != vals["spaces"]:
        return reject("board has %d spaces, claim says %d" % (spaces, vals["spaces"]))

    # solution
    if len(sol_lines) != 1:
        return reject("solution.txt must hold exactly one line, found %d" % len(sol_lines))
    sol = sol_lines[0]
    for i, ch in enumerate(sol):
        if ch.lower() not in DIRS or not ch.isascii() or not ch.isalpha():
            return reject("illegal move character '%s' at position %d" % (ch, i + 1))
    if len(sol) != vals["optimal_moves"]:
        return reject("solution length %d differs from claimed optimal_moves %d" % (len(sol), vals["optimal_moves"]))
    p = start_p
    bx = set(boxes0)
    pushes = 0
    for i, ch in enumerate(sol):
        dx, dy = DIRS[ch.lower()]
        q = (p[0] + dx, p[1] + dy)
        at = " at move %d ('%s')" % (i + 1, ch)
        if q not in floor:
            return reject("solution walks into a wall" + at)
        if ch.isupper():
            if q not in bx:
                return reject("solution pushes where there is no box" + at)
            beyond = (q[0] + dx, q[1] + dy)
            if beyond not in floor:
                return reject("solution pushes a box into a wall" + at)
            if beyond in bx:
                return reject("solution pushes a box into another box" + at)
            bx.remove(q)
            bx.add(beyond)
            pushes += 1
        elif q in bx:
            return reject("solution walks into a box without pushing" + at)
        p = q
    if frozenset(bx) != goals:
        return reject("solution of %d moves does not end with every box on a goal" % len(sol))

    # complete level-by-level BFS
    goal_set = goals
    if boxes0 == goal_set:
        opt = 0
        states = 1
    else:
        opt = -1
        visited = {(start_p, boxes0)}
        level = [(start_p, boxes0)]
        depth = 0
        while level and opt < 0:
            depth += 1
            nxt_level = []
            for (pos, bs) in level:
                for dx, dy in DIRS.values():
                    q = (pos[0] + dx, pos[1] + dy)
                    if q not in floor:
                        continue
                    nbs = bs
                    if q in bs:
                        beyond = (q[0] + dx, q[1] + dy)
                        if beyond not in floor or beyond in bs:
                            continue
                        nbs = frozenset((bs - {q}) | {beyond})
                    st = (q, nbs)
                    if st in visited:
                        continue
                    visited.add(st)
                    if nbs == goal_set:
                        opt = depth
                        break
                    nxt_level.append(st)
                if opt >= 0:
                    break
            level = nxt_level
        states = len(visited)
    if opt < 0:
        return reject("board is unsolvable: complete BFS exhausted the state space")
    if opt != vals["optimal_moves"]:
        return reject("complete BFS minimum is %d moves, claimed optimal_moves is %d" % (opt, vals["optimal_moves"]))
    if vals["optimal_moves"] <= vals["archive_italic_moves"]:
        return reject("claimed optimal_moves %d is not strictly greater than the archive value %d" % (vals["optimal_moves"], vals["archive_italic_moves"]))
    sys.stdout.write("ACCEPT: boxes=%d spaces=%d enclosed=yes optimal_moves=%d solution_moves=%d pushes=%d states=%d archive_italic_moves=%d margin=%d\n" % (
        nbox, spaces, opt, len(sol), pushes, states, vals["archive_italic_moves"], vals["optimal_moves"] - vals["archive_italic_moves"]))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
