# PREREG — knight-covering-large-boards

date_utc: 2026-12-16T00:19:00Z
criterion: Success means a list of knight squares on an n x n board (n among 22..30, 35, 40, 45, 50, or the 31x32 board) such that every square is occupied or attacked by a knight, checked by an independent exact checker, with STRICTLY fewer knights than the smallest of: Rubin's count for that board on https://www.contestcen.com/knight.htm and its linked board page (e.g. https://www.contestcen.com/kn27.htm), the upper bounds in OEIS A006075 (https://oeis.org/A006075), and any newer published covering found by a literature search, all re-fetched live immediately before claiming. For n = 22, a covering with 74 or fewer knights also settles that A006075's listed upper bound is not optimal.
checker: standalone exact closed-neighborhood domination check on integer board coordinates: every (r,c) in [0,R)x[0,C) is in S or differs from some s in S by one of the eight knight offsets; coordinates must be distinct and in range.
threshold: for a board (R,C), |S| strictly less than the live minimum listed in scout.md, i.e. <= 74 (22x22), 81 (23x23), 87 (24x24), 95 (25x25), 101 (26x26), 110 (27x27), 118 (28x28), 125 (29x29), 134 (30x30), 147 (31x32), 181 (35x35), 229 (40x40), 290 (45x45), 349 (50x50).
null_test: not needed because the result is an explicit deterministic object (a set of knight squares) checked exhaustively against a live table value; no statistical or cipher inference is involved.
budget: local CPU, <= 10 GiB RAM and <= 20 GB disk; no external delegation.
