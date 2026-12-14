#!/usr/bin/env python3
"""Check an explicit binary constant-weight code, one hex word per line."""

import argparse
import re
from itertools import combinations
from pathlib import Path


def read_words(path, n, w):
    words = {}
    with path.open(encoding="ascii") as source:
        for line_number, line in enumerate(source, start=1):
            token = line.rstrip("\n")
            if re.fullmatch(r"[0-9A-Fa-f]+", token) is None:
                raise ValueError(f"line {line_number} must contain one hexadecimal word")

            word = int(token, 16)
            if word.bit_length() > n:
                raise ValueError(f"line {line_number} has a bit outside length {n}")
            if word.bit_count() != w:
                raise ValueError(f"line {line_number} has weight {word.bit_count()}, expected {w}")
            if word in words:
                raise ValueError(f"lines {words[word]} and {line_number} are duplicates")
            words[word] = line_number
    return words


def verify(path, n, d, w, size):
    if n < 1 or not 0 <= w <= n or not 0 <= d <= n or d % 2 or size < 1:
        raise ValueError("expected n >= 1, 0 <= w <= n, even 0 <= d <= n, and size >= 1")

    words = read_words(path, n, w)
    if len(words) != size:
        raise ValueError(f"found {len(words)} words, expected {size}")

    minimum = n + 1
    closest = None
    pairs = 0
    for left, right in combinations(words, 2):
        distance = (left ^ right).bit_count()
        if distance < minimum:
            minimum = distance
            closest = (left, right)
        pairs += 1

    print(f"Verified {size} distinct binary words of length {n} and weight {w}")
    print(f"Unordered pairs checked: {pairs}")
    if closest is not None:
        first, second = closest
        print(f"Minimum Hamming distance: {minimum} (required: {d})")
        print(f"Closest pair: lines {words[first]} and {words[second]} ({first:X}, {second:X})")
        if minimum < d:
            raise ValueError(f"minimum distance {minimum} is below {d}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("path", type=Path)
    parser.add_argument("n", type=int)
    parser.add_argument("d", type=int)
    parser.add_argument("w", type=int)
    parser.add_argument("size", type=int)
    args = parser.parse_args()

    try:
        verify(args.path, args.n, args.d, args.w, args.size)
    except (OSError, ValueError) as error:
        print(error)
        print("FAIL")
        return 1
    print("PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
