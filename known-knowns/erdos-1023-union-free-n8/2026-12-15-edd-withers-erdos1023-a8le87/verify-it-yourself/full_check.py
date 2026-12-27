#!/usr/bin/env python3
"""Strict full proof-replay check for PR #1506 (a(8) <= 87, LRAT certificate).

Unlike run_checks.sh (which is explicitly scoped to fast integrity checking of
the CNF encoder and shipped logs), this script MUST FAIL if the LRAT proof
certificate is missing, truncated, corrupted, or fails lrat-check replay — even
if both saved solver and verifier logs remain intact.
"""
from __future__ import annotations

import hashlib
import os
import shutil
import subprocess
import sys
import tempfile
import threading
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
EXPECTED_CNF_SHA = "8a88d32307539a593de10ff5845c9bcda09e62dab9acd111d2c33a5b92393d78"


def fail(msg: str) -> None:
    print(f"FAIL: {msg}")
    raise SystemExit(1)


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for blk in iter(lambda: f.read(1 << 22), b""):
            h.update(blk)
    return h.hexdigest()


def main() -> int:
    if len(sys.argv) < 2:
        fail("usage: python3 verify-it-yourself/full_check.py <path/to/n8_k88.lrat.zst|n8_k88.lrat> [expected_sha256] [lrat-check-binary]")
    proof_path = Path(sys.argv[1])
    expected_proof_sha = sys.argv[2] if len(sys.argv) >= 3 and sys.argv[2] not in ("", "-") else None
    lrat_check = sys.argv[3] if len(sys.argv) >= 4 else (shutil.which("lrat-check") or "")

    # 1. Fail loudly if proof is missing or empty/tiny (even if saved logs exist!)
    if not proof_path.is_file():
        fail(f"LRAT proof file missing: {proof_path}")
    size = proof_path.stat().st_size
    if size < 1_000_000:
        fail(f"LRAT proof file suspiciously small/truncated ({size} bytes): {proof_path}")

    # 2. Verify pinned SHA-256 if provided (or if certificate.json pins one)
    cert_meta = ROOT / "object" / "lrat_certificate.json"
    if expected_proof_sha is None and cert_meta.is_file():
        import json
        expected_proof_sha = json.loads(cert_meta.read_text(encoding="utf-8")).get("proof_sha256")
    actual_proof_sha = sha256_file(proof_path)
    if expected_proof_sha and actual_proof_sha != expected_proof_sha:
        fail(f"LRAT proof SHA-256 mismatch: got {actual_proof_sha}, expected {expected_proof_sha}")

    # 3. Verify CNF deterministically matches shipped n8_k88.cnf.gz
    if not lrat_check or not Path(lrat_check).is_file():
        fail("lrat-check binary not found; pass path as 3rd argument or add lrat-check to PATH")

    with tempfile.TemporaryDirectory() as td:
        d = Path(td)
        regen_cnf = d / "regen.cnf"
        subprocess.run([sys.executable, str(ROOT / "verify-it-yourself" / "gen_cnf.py"), "8", "88", str(regen_cnf)], check=True)
        regen_sha = sha256_file(regen_cnf)
        if regen_sha != EXPECTED_CNF_SHA:
            fail(f"regenerated CNF SHA-256 mismatch: {regen_sha}")

        shipped_cnf_bytes = subprocess.check_output(["gunzip", "-c", str(ROOT / "object" / "n8_k88.cnf.gz")])
        shipped_sha = hashlib.sha256(shipped_cnf_bytes).hexdigest()
        if shipped_sha != EXPECTED_CNF_SHA:
            fail(f"shipped n8_k88.cnf.gz SHA-256 mismatch: {shipped_sha}")

        # 4. Replay the proof with lrat-check (streaming FIFO if .zst)
        if proof_path.suffix == ".zst":
            if not shutil.which("zstd"):
                fail("zstd required to decompress .lrat.zst proof")
            fifo = d / "proof.lrat"
            os.mkfifo(fifo)
            lp = subprocess.Popen([lrat_check, str(regen_cnf), str(fifo)], stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
            dec_rc = [None]
            def feed() -> None:
                with open(fifo, "wb") as w:
                    dr = subprocess.run(["zstd", "-dc", str(proof_path)], stdout=w, stderr=subprocess.DEVNULL)
                    dec_rc[0] = dr.returncode
            thr = threading.Thread(target=feed)
            thr.start()
            chk_out, _ = lp.communicate()
            thr.join()
            if dec_rc[0] != 0:
                fail(f"zstd decompression failed (rc={dec_rc[0]}; proof may be truncated/corrupt)")
        else:
            res = subprocess.run([lrat_check, str(regen_cnf), str(proof_path)], capture_output=True, text=True)
            lp = res
            chk_out = (res.stdout or "") + (res.stderr or "")

        if lp.returncode != 0 or "c VERIFIED" not in chk_out:
            fail(f"lrat-check did NOT verify proof (rc={lp.returncode}): {chk_out.strip()[-400:]}")

    print(f"PASS: full LRAT replay verified (cnf_sha256={EXPECTED_CNF_SHA}, proof_bytes={size}, proof_sha256={actual_proof_sha})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
