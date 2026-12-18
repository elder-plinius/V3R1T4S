#!/usr/bin/env python3
"""Exact checker for n-term binary polynomial multiplication circuits (V3R1T4S).
Usage: check_polymult.py <file.slp> <n>
Accepted lines (NIST SLP style):  AND <out> <a> <b>   |  XOR <out> <a> <b>
also 'out = a & b' / 'out = a ^ b' / 'out = a x b' / 'out = a + b'. Inputs f0..f(n-1), g0..g(n-1).
Outputs h0..h(2n-2) must be assigned (a final 'h_k = wire' alias line 'h5 = t7' is free).
Every wire is a set of monomials over GF(2) (monomial = frozenset of input names, x*x = x).
Prints gate counts and OK/FAIL. Exit code 0 iff every h_k equals sum_{i+j=k} f_i g_j and no other gate type appears."""
import sys, re
def main(path, n, F='f', G='g', H='h'):
    n = int(n); val = {}
    txt = open(path).read()
    m = re.search(r'^Inputs:\s*([A-Za-z]+)0:\S+\s+([A-Za-z]+)0:', txt, re.M)
    if m: F, G = m.groups()
    m = re.search(r'^Outputs:\s*([A-Za-z]+)0:', txt, re.M)
    if m: H = m.group(1)
    for i in range(n):
        val[f"{F}{i}"] = {frozenset([f"f{i}"])}; val[f"{G}{i}"] = {frozenset([f"g{i}"])}
    nand = nxor = 0; bad = []
    for ln, line in enumerate(open(path), 1):
        s = line.split('#')[0].strip()
        if not s: continue
        m = re.match(r'^(AND|XOR)\s+(\S+)\s+(\S+)\s+(\S+)$', s)
        if m:
            op, o, a, b = m.groups()
        else:
            m = re.match(r'^(\S+)\s*=\s*(\S+)\s*([&^x+*])\s*(\S+)$', s)
            if m:
                o, a, sym, b = m.groups(); op = 'AND' if sym in '&*' else 'XOR'
            else:
                m = re.match(r'^(\S+)\s*=\s*(\S+)$', s)
                if m and m.group(2) in val:  # free alias
                    val[m.group(1)] = val[m.group(2)]; continue
                if re.match(r'^(begin|end|Inputs|Outputs|Internal|GateSyntax)', s): continue
                bad.append((ln, s)); continue
        if a not in val or b not in val:
            print(f"FAIL line {ln}: undefined operand in '{s}'"); return 1
        if o in val and o.startswith((F, G)) and o[len(F):].isdigit():
            print(f"FAIL line {ln}: overwrites input {o}"); return 1
        if op == 'XOR':
            val[o] = val[a] ^ val[b]; nxor += 1
        else:
            r = set()
            for x in val[a]:
                for y in val[b]:
                    r ^= {x | y}
            val[o] = r; nand += 1
    if bad:
        print("FAIL unparsed lines (other gate types / constants not allowed):", bad[:5]); return 1
    ok = True
    for k in range(2 * n - 1):
        want = {frozenset([f"f{i}", f"g{k-i}"]) for i in range(n) if 0 <= k - i < n}
        got = val.get(f"{H}{k}")
        if got != want:
            ok = False; print(f"FAIL h{k}: mismatch" if got is not None else f"FAIL h{k}: missing")
    print(f"n={n} AND={nand} XOR={nxor} gates={nand+nxor} {'OK' if ok else 'FAIL'}")
    return 0 if ok else 1
if __name__ == '__main__':
    sys.exit(main(*sys.argv[1:3]))
