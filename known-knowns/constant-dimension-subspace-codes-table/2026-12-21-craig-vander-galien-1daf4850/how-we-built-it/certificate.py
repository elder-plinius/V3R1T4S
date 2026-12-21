"""Standalone certificate for 1,353 binary planes in dimension eight.

Run with Python 3.8+. With --emit, write one generator matrix per line,
most significant bit first. No downloads or extra packages are needed.
"""
import sys
from itertools import combinations

# Orbit length and three generator rows in polynomial coordinates.
ORBITS = [
    (63, (1, 66, 130)),
    (63, (1, 2, 148)),
    (63, (1, 20, 238)),
    (63, (1, 118, 138)),
    (63, (1, 102, 146)),
    (63, (1, 4, 80)),
    (63, (1, 120, 160)),
    (63, (1, 72, 184)),
    (63, (1, 126, 152)),
    (63, (1, 108, 164)),
    (63, (1, 100, 176)),
    (63, (1, 94, 166)),
    (63, (1, 88, 142)),
    (63, (1, 10, 224)),
    (63, (1, 124, 182)),
    (63, (1, 96, 162)),
    (63, (1, 12, 210)),
    (63, (1, 104, 172)),
    (63, (1, 18, 236)),
    (63, (1, 6, 114)),
    (63, (1, 90, 168)),
    (9, (1, 14, 22)),
    (21, (1, 58, 64)),
]

def advance(row):
    """Multiply by x modulo x^6+x+1 on the low bits and x^2+x+1 on the high bits."""
    high, low = divmod(row, 64)
    low *= 2
    high *= 2
    if low >= 64:
        low ^= 0b1000011
    if high >= 4:
        high ^= 0b111
    return 64 * high + low

def plane(a, b, c):
    points = sorted({a, b, c, a ^ b, a ^ c, b ^ c, a ^ b ^ c})
    if len(points) != 7 or points[0] < 1 or points[-1] > 255:
        raise ValueError("Invalid basis")
    return tuple(points)

def reconstruct():
    words = []
    for length, seed in ORBITS:
        current = seed
        start = plane(*seed)
        for step in range(1, length+1):
            words.append(plane(*current))
            current = tuple(map(advance, current))
            if plane(*current) == start:
                if step != length:
                    raise ValueError("Orbit closed too early")
                break
        else:
            raise ValueError("Orbit did not close")
    return words

def main():
    words = reconstruct()
    if len(words) != 1353 or len(set(words)) != 1353:
        raise ValueError("Wrong size or duplicate plane")
    # Two different nonzero binary vectors span a line. No unordered
    # pair may occur in two planes.
    pairs = set()
    for word in words:
        for pair in combinations(word, 2):
            if pair in pairs:
                raise ValueError(("Repeated pair", pair))
            pairs.add(pair)
    if sys.argv[1:] == ["--emit"]:
        for word in words:
            a, b = word[:2]
            c = next(z for z in word[2:] if z != a ^ b)
            print(f"{a:08b} {b:08b} {c:08b}")
    else:
        print(f"Verified {len(words)} distinct planes and {len(pairs)//3} distinct lines.")
        print("Minimum subspace distance is at least four.")

if __name__ == "__main__":
    main()
