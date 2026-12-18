#!/usr/bin/env python3
"""Independent checker for the Whirlwind XOR target (written from the bank definition).
Circuit format (g-XOR, one gate per line):  w<k> = <a> ^ <b>   where a,b are x0..x31 or earlier w<j>.
Then one line: outputs: <wire for y0> ... <wire for y31>
Input wire xi = vector 1<<i; output r must equal row r of the reference matrix (column c = input bit c)."""
import sys,re
def load_matrix(p):
    L=open(p).read().split(); assert L[0]=='1' and L[1]=='32' and L[2]=='32'
    b=list(map(int,L[3:])); assert len(b)==1024 and set(b)<={0,1}
    return [sum(b[r*32+c]<<c for c in range(32)) for r in range(32)]
def check(circ,mat):
    rows=load_matrix(mat); val={f'x{i}':1<<i for i in range(32)}; g=0; outs=None
    for ln in open(circ):
        ln=ln.split('#')[0].strip()
        if not ln: continue
        if ln.startswith('outputs:'): outs=ln.split()[1:]; continue
        m=re.fullmatch(r'(w\d+)\s*=\s*(\S+)\s*\^\s*(\S+)',ln); assert m,ln
        d,a,b=m.groups(); assert d not in val,'redefined '+d
        assert a in val and b in val,'use before def: '+ln
        val[d]=val[a]^val[b]; g+=1
    assert outs and len(outs)==32
    ok=all(o in val and val[o]==rows[r] for r,o in enumerate(outs))
    return ok,g
if __name__=='__main__':
    ok,g=check(sys.argv[1],sys.argv[2]); print(f'gates={g} matches_matrix={ok}'); sys.exit(0 if ok else 1)
