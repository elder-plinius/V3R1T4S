#!/usr/bin/env python3
"""Convert a Find-Peralta BinPolMult .opt.rem file (T = X x Y / T = X + Y, inputs A*,B*, outputs C*) to
plain SLP lines with inputs f*,g* and outputs h* (renaming only, gate count unchanged)."""
import sys,re
def ren(w):
    m=re.fullmatch(r'([ABC])(\d+)',w)
    return ({'A':'f','B':'g','C':'h'}[m.group(1)]+m.group(2)) if m else w
out=[]
for line in open(sys.argv[1]):
    m=re.match(r'^\s*(\S+)\s*=\s*(\S+)\s*([x+])\s*(\S+)\s*$',line)
    if m:
        o,a,s,b=m.groups(); out.append(f"{'AND' if s=='x' else 'XOR'} {ren(o)} {ren(a)} {ren(b)}"); continue
    m=re.match(r'^\s*(\S+)\s*=\s*(\S+)\s*$',line)
    if m: out.append(f"{ren(m.group(1))} = {ren(m.group(2))}")
print('\n'.join(out))
