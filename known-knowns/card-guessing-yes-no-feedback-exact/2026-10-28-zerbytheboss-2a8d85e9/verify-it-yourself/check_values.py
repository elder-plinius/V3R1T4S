#!/usr/bin/env python3
"""Independent verification harness for card guessing (m = 2, yes/no feedback).

Verifies from first principles with zero hardcoded exact answers:
1. Parses object/values.txt for all n = 2..16 and checks GCD irreducibility,
   64-bit float consistency, Diaconis-Graham-Spiro Table 3 calibration
   (n = 2..10 within 0.0001), Luo's analytical bounds (n >= 3), and strict
   rational monotonicity for n >= 5.
2. Compiles verify-it-yourself/bellman_verify.c into a temporary directory
   (cleaned up automatically; no binary is left in the package).
3. Verifies all 27 stored certificate chunks under object/
   (n11.tsv.gz.part00..07 and n12.tsv.gz.part00..18): exact chunk inventory,
   gzip stream + CRC32 integrity, complete state coverage across L = 1..2n,
   exact inclusion-exclusion counts C(s), terminal values at L = 1, exact
   Bellman recurrence against each table's own stored L-1 layer, optimal
   action attainment, and root fraction match against object/values.txt.
4. Reproducibly generates and independently verifies the exact Bellman DP
   tables from Luo's Appendix A definition for all n = 2..16 (state coverage,
   count conservation, terminal values, Bellman recurrence on every state,
   and exact root match against object/values.txt).

Optional table export:
  python3 verify-it-yourself/check_values.py --dump-table N OUT_TSV_PATH
"""

from __future__ import annotations

import argparse
from fractions import Fraction
import math
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
import zlib

# Published calibration baseline: Diaconis, Graham, and Spiro (2022), Table 3
# (Amer. Math. Monthly 129(7), arXiv:2012.04019), rounded to 4 decimal places.
DGS_TABLE3 = {
    2: 2.8333,
    3: 3.0111,
    4: 3.0452,
    5: 3.0467,
    6: 3.0376,
    7: 3.0323,
    8: 3.0260,
    9: 3.0219,
    10: 3.0186,
}

# Expected stored gzip chunk inventories in object/ (27 chunks total).
STORED_CHUNK_COUNTS = {
    11: 8,   # object/n11.tsv.gz.part00 .. part07
    12: 19,  # object/n12.tsv.gz.part00 .. part18
}

PKG_ROOT = Path(__file__).resolve().parent.parent


def find_compiler() -> str:
    env_cc = os.environ.get("CC")
    if env_cc and shutil.which(env_cc):
        return env_cc
    for candidate in ("cc", "clang", "gcc"):
        found = shutil.which(candidate)
        if found:
            return found
    raise RuntimeError("No C99 compiler found (tried $CC, cc, clang, gcc)")


def compile_verifier(tmpdir: Path) -> Path:
    src = PKG_ROOT / "verify-it-yourself" / "bellman_verify.c"
    if not src.is_file():
        raise RuntimeError(f"Missing verifier source: {src}")
    cc = find_compiler()
    out_bin = tmpdir / "bellman_verify"
    cmd = [cc, "-O3", "-std=c99", "-Wall", "-Wextra", "-pthread", str(src), "-o", str(out_bin)]
    proc = subprocess.run(cmd, capture_output=True, text=True)
    if proc.returncode != 0:
        raise RuntimeError(f"Failed to compile {src.name}: {proc.stderr.strip()}")
    return out_bin


def parse_and_check_values(val_path: Path) -> dict[int, tuple[int, int, float]]:
    if not val_path.is_file():
        raise RuntimeError(f"{val_path.name} missing")

    parsed: dict[int, tuple[int, int, float]] = {}
    with val_path.open("r", encoding="utf-8") as fh:
        for lineno, raw in enumerate(fh, 1):
            line = raw.strip()
            if not line or line.startswith("#"):
                continue
            m = re.fullmatch(r"n\s*=\s*(\d+)\s*:\s*(\d+)\s*/\s*(\d+)\s*=\s*([0-9]+\.[0-9]+)", line)
            if not m:
                raise RuntimeError(f"Malformed line {lineno} in values.txt: {line}")
            n = int(m.group(1))
            num = int(m.group(2))
            den = int(m.group(3))
            dec = float(m.group(4))
            if den <= 0:
                raise RuntimeError(f"Non-positive denominator for n = {n}")
            if n in parsed:
                raise RuntimeError(f"Duplicate entry for n = {n} in values.txt")
            parsed[n] = (num, den, dec)

    expected_ns = set(range(2, 17))
    if set(parsed.keys()) != expected_ns:
        missing = sorted(expected_ns - set(parsed.keys()))
        extra = sorted(set(parsed.keys()) - expected_ns)
        raise RuntimeError(f"values.txt n set mismatch (missing={missing}, extra={extra})")

    prev_frac: Fraction | None = None
    for n in range(2, 17):
        num, den, dec = parsed[n]
        if math.gcd(num, den) != 1:
            raise RuntimeError(f"n = {n} fraction {num}/{den} is not reduced (gcd = {math.gcd(num, den)})")
        frac = Fraction(num, den)
        expected_f = float(frac)
        if dec != expected_f:
            raise RuntimeError(f"n = {n} decimal {dec} diverges from float(num/den) {expected_f}")
        if n in DGS_TABLE3:
            diff = abs(dec - DGS_TABLE3[n])
            if diff > 0.0001:
                raise RuntimeError(f"n = {n} calibration diff {diff:.6f} exceeds 0.0001")
        if n >= 3 and not (2.91 <= dec <= 2.0 * (math.e - 1.0)):
            raise RuntimeError(f"n = {n} value {dec} outside Luo bounds [2.91, 2(e-1)]")
        if n >= 5:
            if prev_frac is not None and frac >= prev_frac:
                raise RuntimeError(f"n = {n} monotonicity violated ({float(frac)} >= {float(prev_frac)})")
            prev_frac = frac

    return parsed


def decompress_stored_chunks(n: int, expected_parts: int, out_tsv: Path) -> int:
    obj_dir = PKG_ROOT / "object"
    prefix = f"n{n}.tsv.gz.part"
    expected_names = [f"{prefix}{i:02d}" for i in range(expected_parts)]
    actual_names = sorted(p.name for p in obj_dir.glob(f"{prefix}*"))

    if actual_names != expected_names:
        missing = sorted(set(expected_names) - set(actual_names))
        extra = sorted(set(actual_names) - set(expected_names))
        raise RuntimeError(
            f"Stored chunk inventory mismatch for n={n}: expected {expected_parts} chunks, "
            f"missing={missing}, extra={extra}"
        )

    decomp = zlib.decompressobj(16 + zlib.MAX_WBITS)
    total_compressed = 0
    with out_tsv.open("wb") as out_fh:
        for name in expected_names:
            part_path = obj_dir / name
            if not part_path.is_file() or part_path.stat().st_size == 0:
                raise RuntimeError(f"Missing or empty stored chunk: object/{name}")
            with part_path.open("rb") as in_fh:
                while True:
                    chunk = in_fh.read(1 << 18)
                    if not chunk:
                        break
                    total_compressed += len(chunk)
                    out_fh.write(decomp.decompress(chunk))
        out_fh.write(decomp.flush())

    if not decomp.eof or decomp.unused_data:
        raise RuntimeError(
            f"Gzip stream integrity check failed for n={n} "
            f"(eof={decomp.eof}, trailing_bytes={len(decomp.unused_data)})"
        )
    return total_compressed


def run_verifier_cmd(cmd: list[str]) -> None:
    proc = subprocess.run(cmd, capture_output=True, text=True)
    if proc.stdout:
        print(proc.stdout.rstrip())
    if proc.returncode != 0:
        err = proc.stderr.strip() or f"verifier exited with status {proc.returncode}"
        raise RuntimeError(err)


def verify_all() -> None:
    val_path = PKG_ROOT / "object" / "values.txt"
    parsed = parse_and_check_values(val_path)
    print("values.txt syntax, GCD irreducibility, DGS Table 3 calibration, Luo bounds, and monotonicity: OK")

    with tempfile.TemporaryDirectory(prefix="card_guess_verify_") as td:
        tmpdir = Path(td)
        verifier_bin = compile_verifier(tmpdir)

        # 1. Verify all 27 stored chunks for n = 11 and n = 12 row by row.
        total_chunks = 0
        for n, n_parts in STORED_CHUNK_COUNTS.items():
            tsv_path = tmpdir / f"n{n}.tsv"
            cbytes = decompress_stored_chunks(n, n_parts, tsv_path)
            total_chunks += n_parts
            num, den, _ = parsed[n]
            print(f"Verifying stored n={n} certificate ({n_parts} chunks, {cbytes} compressed bytes)...")
            run_verifier_cmd([str(verifier_bin), "--verify-stored", str(n), str(tsv_path), str(num), str(den)])
            tsv_path.unlink(missing_ok=True)
        print(f"All {total_chunks} stored chunks (n=11, 12) verified against state coverage, terminal values, recurrence, and roots.")

        # 2. Reproducibly generate and verify exact Bellman DP tables for all n = 2..16.
        print("Reproducibly generating and verifying exact Bellman DP tables for n = 2..16...")
        run_verifier_cmd([str(verifier_bin), "--verify-all", "16", str(val_path)])

    print("All stored certificates and reproducible Bellman DP tables (n = 2..16) verified.")


def dump_table_cli(n: int, out_path: Path) -> None:
    with tempfile.TemporaryDirectory(prefix="card_guess_dump_") as td:
        verifier_bin = compile_verifier(Path(td))
        run_verifier_cmd([str(verifier_bin), "--dump-table", str(n), str(out_path)])


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(description="Verify card-guessing yes/no Bellman certificates (n = 2..16).")
    parser.add_argument(
        "--dump-table",
        nargs=2,
        metavar=("N", "OUT_TSV_PATH"),
        help="Reproducibly generate and write the full Bellman certificate TSV for N in 2..16.",
    )
    args = parser.parse_args(argv)

    try:
        if args.dump_table:
            n = int(args.dump_table[0])
            if not (2 <= n <= 16):
                raise RuntimeError("N must be between 2 and 16")
            dump_table_cli(n, Path(args.dump_table[1]))
            print("PASS")
            return 0
        verify_all()
        print("PASS")
        return 0
    except Exception as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        print("FAIL")
        return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
