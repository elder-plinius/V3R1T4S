"""Recreate the canonical object from raw engine output, without opening any object."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "inputs" / "original"))
from aggregate import read_chunk, combine, moves, as_text
from reference import exact

def generate(files):
    n = 26
    def blocks():
        cursor = 0
        for path in files:
            raw = Path(path).read_text(encoding="ascii")
            width, lo, hi, *_ = map(int, raw.splitlines()[0].split())
            if width != n or lo != cursor:
                raise ValueError("wrong cell, gap or overlap")
            yield read_chunk(raw, n, lo, hi)
            cursor = hi
    best, mask, counts = combine(blocks(), n)
    if exact(moves(n, mask))[1] != best:
        raise ValueError("witness has a different period")
    return as_text(n, best, mask, counts)

if __name__ == "__main__":
    sys.stdout.buffer.write(generate(sys.argv[1:]).encode("ascii"))
