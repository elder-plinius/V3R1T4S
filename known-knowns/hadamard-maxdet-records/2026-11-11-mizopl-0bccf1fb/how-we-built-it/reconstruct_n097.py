#!/usr/bin/env python3
"""
Compact Algebraic Reconstruction Script for order n = 97 (`object/M097.txt`).

Rebuilds the exact 97 x 97 {+1, -1} matrix directly from `generator_params` stored in
`object/record_n097.json` and verifies Hadamard orthogonality of its order-96 core.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
PKG_ROOT = HERE.parent
sys.path.insert(0, str(PKG_ROOT / "verify-it-yourself"))

from verify import reconstruct_and_check_params  # noqa: E402


def main() -> None:
    rec = json.loads((PKG_ROOT / "object" / "record_n097.json").read_text(encoding="utf-8"))
    rows = reconstruct_and_check_params(rec["n"], rec["generator_params"])
    assert rows == rec["matrix_rows"], f"Reconstruction mismatch at n={rec['n']}"
    print(f"Reconstructed n={rec['n']} ({rec['generator_params']['kind']}) -> {rec['factored_D_norm']} bit-for-bit.")


if __name__ == "__main__":
    main()
