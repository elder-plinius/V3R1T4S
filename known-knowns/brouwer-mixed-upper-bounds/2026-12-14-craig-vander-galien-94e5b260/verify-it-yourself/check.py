"""Check the mixed-code theorem in a fresh build directory. Requires Python 3.10+ and Elan."""
from hashlib import sha256
from itertools import product
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import tempfile
import sys
from time import perf_counter

ROOT = Path(__file__).resolve().parent.parent
MODULES = ["MixedBound.Distance", "MixedBound.Kernel", "MixedBound.Shell", "MixedBound"]


def run(*args, quiet=False):
    start = perf_counter()
    print("$", *args, flush=True)
    proc = subprocess.run(args, text=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    if proc.returncode or not quiet:
        print(proc.stdout.rstrip())
    print(f"exit {proc.returncode} in {perf_counter() - start:.2f} s", flush=True)
    proc.check_returncode()
    return proc.stdout


def compare(rows):
    """Product order in Python, independent of the base-three decoder used by Lean."""
    tests = 0
    lines = iter(rows.splitlines())
    for n in (0, 1, 2, 3, 8):
        words = list(product(range(2), *([range(3)] * n)))
        for i in (range(len(words)) if n < 8 else [0, 9876]):
            line = next(lines)
            x = words[i]
            expected = "".join(str(sum(a != b for a, b in zip(x, y))) for y in words)
            if line != f"{n} {i} {expected}":
                raise ValueError(f"Distance mismatch at ternary length {n}, row {i}")
            tests += len(words)
    if next(lines, None) is not None:
        raise ValueError("Unexpected distance output")
    print(f"Matched {tests} Lean distances to direct coordinate counts.")


# Reject a damaged dependency description before invoking Elan, Git or Lake.
PINS = {
    "lean-toolchain": "ca5f1f601d34c49079e38d7e7041eb0f2a9c227fbc1df0f404820069a052330c",
    "lakefile.toml": "5062e785a20d10c1d3d12be1a30c90779ecbb5c09baca1564bbee790b1251b09",
    "lake-manifest.json": "2962e749961eecd3ad9817b32150e6b49ee418c4f9f4f51c2462def8e63ad98f",
}


def check_record():
    data = json.loads((ROOT / "the-record-we-beat/record.json").read_text())
    if (data["row_m_binary"], data["column_n_ternary"], data["d"]) != (1, 8, 3):
        raise ValueError("Wrong table cell")
    lo, hi = map(int, data["cell"].split("-"))
    if data["http_status"] != 200 or (lo, hi) != (486, 666) or not lo <= 656 < hi:
        raise ValueError("Table comparison failed")
    print(f"Snapshot N(1,8,3): {lo} <= 656 < {hi}")


def reject_stronger_claim():
    # Ask Lean itself, bypassing all file hashes, using the very same imports.
    main = Path("MixedBound.lean")
    good = main.read_text()
    if good.count("C.card ≤ 656") != 1:
        raise ValueError("Expected a unique conclusion")
    main.write_text(good.replace("C.card ≤ 656", "C.card ≤ 655"))
    bad = subprocess.run(["lake", "env", "lean", str(main)], text=True,
                         stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    if bad.returncode != 1 or "omega" not in bad.stdout or "error:" not in bad.stdout:
        print(bad.stdout)
        raise ValueError("Did not see the expected arithmetic failure")
    print("Negative control: Lean rejected the same proof with 655 (omega, exit 1).")


def check():
    start = perf_counter()
    check_record()
    os.environ.setdefault("LEAN_NUM_THREADS", "12")
    for name, digest in PINS.items():
        if sha256((ROOT / "object" / name).read_bytes()).hexdigest() != digest:
            raise ValueError(f"Changed dependency file: {name}")
    # Copy only source files. Do not reuse any local build products.
    lean = [m.replace(".", "/") + ".lean" for m in MODULES]
    for name in [*PINS, *lean]:
        dest = Path(name)
        dest.parent.mkdir(exist_ok=True)
        shutil.copyfile(ROOT / "object" / name, dest)
        print(sha256(dest.read_bytes()).hexdigest(), name)
    for name in ["Audit.lean", "Sample.lean"]:
        shutil.copyfile(ROOT / "verify-it-yourself" / name, name)
    print("LEAN_NUM_THREADS =", os.environ["LEAN_NUM_THREADS"])
    if "version 4.35.0," not in run("lean", "--version"):
        raise ValueError("Wrong Lean toolchain")
    run("lake", "--version")
    imports = {line.split()[-1] for path in lean for line in Path(path).read_text().splitlines()
               if line.startswith("public import Mathlib.")}
    run("lake", "exe", "cache", "get", *sorted(imports), quiet=True)
    for pkg in json.loads((ROOT / "object/lake-manifest.json").read_text())["packages"]:
        checkout = Path(".lake/packages") / pkg["name"]
        if run("git", "-C", str(checkout), "rev-parse", "HEAD").strip() != pkg["rev"]:
            raise ValueError("Wrong revision for " + pkg["name"])
    run("lake", "build")
    audit = run("lake", "env", "lean", "Audit.lean")
    names = re.findall(r"'MixedBound\.bound' depends on axioms:\s*\[([^\]]*)\]", audit)
    if len(names) != 1 or set(re.split(r",\s*", names[0])) != {
            "propext", "Classical.choice", "Quot.sound"}:
        raise ValueError("Unexpected axioms")
    run("lake", "env", "leanchecker", *MODULES)
    compare(run("lake", "env", "lean", "--run", "Sample.lean", quiet=True))
    reject_stronger_claim()
    print(f"Total elapsed {perf_counter() - start:.2f} s")


if __name__ == "__main__":
    try:
        with tempfile.TemporaryDirectory() as build:
            os.chdir(build)
            try:
                check()
            finally:
                os.chdir(ROOT)
    except Exception as exc:
        print(f"{type(exc).__name__}: {exc}")
        sys.exit(1)
