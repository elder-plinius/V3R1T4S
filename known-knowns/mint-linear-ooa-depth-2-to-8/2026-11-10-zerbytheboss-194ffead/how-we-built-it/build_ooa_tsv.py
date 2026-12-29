#!/usr/bin/env python3
"""Convert search_ooa_f3 printed column pairs into object/ooa_b3_T2_m8_s8_k7.tsv.

Reads `Block b: u=[...] v=[...]` lines from stdin (or a file path argument),
assembles the 8 x 16 generator matrix G over F_3, computes the canonical nullspace
basis H over F_3 using free columns [7, 9, 10, 11, 12, 13, 14, 15] (0-based,
in order), verifies G * H^T == 0 (mod 3), and writes the TSV object file.
"""
import argparse
import hashlib
import re
import sys
from pathlib import Path

FREE_COLS = [7, 9, 10, 11, 12, 13, 14, 15]
BLOCK_RE = re.compile(r"Block\s+(\d+):\s+u=\[([0-2,]+)\]\s+v=\[([0-2,]+)\]")


def parse_pairs(text: str):
    blocks = {}
    for line in text.splitlines():
        m = BLOCK_RE.search(line)
        if m:
            b = int(m.group(1))
            u = [int(x) for x in m.group(2).split(",")]
            v = [int(x) for x in m.group(3).split(",")]
            blocks[b] = (u, v)
    if len(blocks) != 8 or sorted(blocks) != list(range(8)):
        raise ValueError(f"Expected 8 blocks 0..7 in input, got {sorted(blocks)}")
    return [blocks[b] for b in range(8)]


def build_g_and_h(pairs):
    G = [[0] * 16 for _ in range(8)]
    for b, (u, v) in enumerate(pairs):
        if len(u) != 8 or len(v) != 8:
            raise ValueError(f"Block {b} vector length != 8")
        for r in range(8):
            G[r][2 * b] = u[r] % 3
            G[r][2 * b + 1] = v[r] % 3

    piv_cols = [c for c in range(16) if c not in FREE_COLS]
    M = [[G[r][c] for c in piv_cols] + [(-G[r][fc]) % 3 for fc in FREE_COLS] for r in range(8)]
    for col in range(8):
        piv = next((r for r in range(col, 8) if M[r][col] != 0), None)
        if piv is None:
            raise ValueError(f"Pivot columns {piv_cols} are singular over F_3")
        M[col], M[piv] = M[piv], M[col]
        inv = 1 if M[col][col] == 1 else 2
        M[col] = [(x * inv) % 3 for x in M[col]]
        for r in range(8):
            if r != col and M[r][col] != 0:
                fac = M[r][col]
                M[r] = [(M[r][j] - fac * M[col][j]) % 3 for j in range(16)]

    H = [[0] * 16 for _ in range(8)]
    for row_idx, fc in enumerate(FREE_COLS):
        H[row_idx][fc] = 1
        for p_idx, pc in enumerate(piv_cols):
            H[row_idx][pc] = M[p_idx][8 + row_idx]

    for i in range(8):
        for j in range(8):
            if sum(G[i][c] * H[j][c] for c in range(16)) % 3 != 0:
                raise AssertionError(f"Orthogonality failed at ({i}, {j})")
    return G, H


def format_tsv(G, H) -> bytes:
    lines = [
        "# Linear OOA(3^8, 8, F_3, 2, 7) and Dual Euclidean Nullspace [(8, 2), 8, 8]-NRT Basis over F_3",
        "# Parameters: b=3\tT=2\tm=8\ts=8\tk=7\tt=1\td_RT=8",
        "matrix\trow\t" + "\t".join(f"b{bi}_c{ci}" for bi in range(8) for ci in range(2)),
    ]
    for r in range(8):
        lines.append("G\t" + str(r) + "\t" + "\t".join(str(x) for x in G[r]))
    for r in range(8):
        lines.append("H\t" + str(r) + "\t" + "\t".join(str(x) for x in H[r]))
    return ("\n".join(lines) + "\n").encode("utf-8")


def main():
    ap = argparse.ArgumentParser(description="Build OOA TSV from search_ooa_f3 output")
    ap.add_argument("--input", type=Path, help="Optional file containing search_ooa_f3 stdout (default: stdin)")
    ap.add_argument("--output", type=Path, default=Path("object/ooa_b3_T2_m8_s8_k7.tsv"))
    args = ap.parse_args()

    text = args.input.read_text(encoding="utf-8") if args.input else sys.stdin.read()
    pairs = parse_pairs(text)
    G, H = build_g_and_h(pairs)
    payload = format_tsv(G, H)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_bytes(payload)
    digest = hashlib.sha256(payload).hexdigest()
    print(f"Wrote {args.output} ({len(payload)} bytes, sha256={digest})")


if __name__ == "__main__":
    main()
