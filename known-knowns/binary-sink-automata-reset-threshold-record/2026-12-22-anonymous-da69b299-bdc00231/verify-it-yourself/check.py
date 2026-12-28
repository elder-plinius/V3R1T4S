# Standalone checker written from the definition (Python standard library only).
# Definition: a binary complete DFA on Q with letters a and b; a state z is a
# sink when a(z) = b(z) = z; the reset threshold rt is the depth of a BFS from
# the full set Q over subset images under both letters until a singleton is reached.
# Usage: python check.py object/object_n17_rt99.json
# Prints one line per check and a final PASS or FAIL.
import json
import sys


def apply_word(letters, word, n):
    s = (1 << n) - 1
    for ch in word:
        t = letters["ab".index(ch)]
        m = 0
        x = s
        while x:
            i = (x & -x).bit_length() - 1
            m |= 1 << t[i]
            x &= x - 1
        s = m
    return s


def rt(letters, n):
    full = (1 << n) - 1
    dist = {full: 0}
    parent = {full: None}
    dq = [full]
    while dq:
        s = dq.pop(0)
        for li, t in enumerate(letters):
            m = 0
            x = s
            while x:
                i = (x & -x).bit_length() - 1
                m |= 1 << t[i]
                x &= x - 1
            if m & (m - 1) == 0:
                word = [li]
                cur = s
                while parent[cur] is not None:
                    prev, l = parent[cur]
                    word.append(l)
                    cur = prev
                return dist[s] + 1, "".join("ab"[l] for l in reversed(word))
            if m not in dist:
                dist[m] = dist[s] + 1
                parent[m] = (s, li)
                dq.append(m)
    return None, None


def main(path):
    o = json.load(open(path))
    n = o["n"]
    letters = [o["a"], o["b"]]
    ok = True
    for t in letters:
        if len(t) != n or any(not (0 <= x < n) for x in t):
            print("FAIL: not a complete map on Q")
            ok = False
    sinks = [z for z in range(n) if letters[0][z] == z and letters[1][z] == z]
    print("sink states:", sinks)
    if not sinks:
        print("FAIL: no sink (the criterion requires one)")
        ok = False
    value, word = rt(letters, n)
    print("exact reset threshold (BFS over subsets):", value)
    if value is None:
        print("FAIL: not synchronizing")
        ok = False
    else:
        final = apply_word(letters, word, n)
        print("witness length:", len(word), "final set popcount:", bin(final).count("1"))
        if bin(final).count("1") != 1 or len(word) != value:
            print("FAIL: witness does not replay to a singleton at the claimed depth")
            ok = False
    bar = -(-(n * n) // 4) + 2 * n - 9
    print("bar ceil(n^2/4 + 2n - 9) =", bar)
    if value is None or value <= bar:
        print("FAIL: rt does not strictly exceed the bar")
        ok = False
    print("PASS" if ok else "FAIL")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1] if len(sys.argv) > 1 else "object/object_n17_rt99.json"))
