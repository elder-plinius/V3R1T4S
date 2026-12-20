"""Read independently produced text counts. Each interval is [lo, hi)."""
from collections import Counter

def read_chunk(text, n, lo, hi):
    lines = text.strip().splitlines()
    if len(lines) < 2:
        raise ValueError("empty interval or censored output")
    size, begin, end, done, maximum, mask, freq = map(int, lines[0].split())
    if ((size, begin, end, done) != (n, lo, hi, hi-lo)
            or not 0 <= lo <= mask < hi <= 1 << (n-1)):
        raise ValueError("interval mismatch or invalid witness")
    raw = {}
    prev = 0
    for line in lines[1:]:
        period, count = map(int, line.split())
        if period <= prev or count < 1:
            raise ValueError("invalid period or count")
        raw[period] = count
        prev = period
    if sum(raw.values()) != done or prev != maximum or raw[prev] != freq:
        raise ValueError("counts do not reproduce header")
    return size, begin, end, maximum, mask, raw

def combine(chunks, n):
    cursor = 0
    total = Counter()
    best = 0
    first = None
    for size, lo, hi, maximum, mask, counts in chunks:
        if size != n or lo != cursor or hi <= lo:
            raise ValueError("gap, overlap or wrong row")
        cursor = hi
        total.update(counts)
        if maximum > best:
            first, best = mask, maximum
    if cursor != 1 << (n-1) or sum(total.values()) != cursor or best != max(total):
        raise ValueError("incomplete row")
    return best, first, dict(sorted(total.items()))

def moves(n, mask):
    return [d for d in range(1,n) if mask >> (d-1) & 1] + [n]

def as_text(n, best, mask, counts):
    lines = ["sequence A389690", f"n {n}", f"value {best}", f"sets {sum(counts.values())}",
             "maximising " + " ".join(map(str,moves(n,mask))),
             f"histogram {len(counts)}"]
    return "\n".join(lines + [f"{k} {v}" for k,v in sorted(counts.items())])+"\n"
