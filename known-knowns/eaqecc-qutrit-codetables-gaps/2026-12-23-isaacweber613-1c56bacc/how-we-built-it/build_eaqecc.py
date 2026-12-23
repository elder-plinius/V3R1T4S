#!/usr/bin/env python3
"""Build the EA object [[32,15,10;9]]_3 from the published [32,19,10]_9 code
of this workspace (known-knowns object, read-only input) by the Hermitian
construction: S = phi(C^perp_H), D9 = C^perp_H, over GF(9)=GF(3)[w]/(w^2-w-1)."""
import json, sys, os
RUN=os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
sys.path.insert(0, os.path.join(os.path.dirname(RUN), '2026-12-23-1514', 'attempts', 'hermitian-x', 'code'))
from gf9lib import herm_dual, phi_rows, gram_rank, rref9
src=r"D:/v3r1t4s/codes/repo/known-knowns/codetables-binary-linear/2026-10-28-abshalom-dayan-e9e64b4e/object/code_q9_n32_k19_d10.json"
o=json.load(open(src,encoding="utf-8"))
G=o["G"]; n=len(G[0]); K=len(G)
D=herm_dual(G,n); S=phi_rows(D)
h=K-gram_rank(G)
w=[1,1,1,1,1,1,1,1,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1]
# verify witness is in C and not in hull (Hermitian orthogonal to C)
assert len(rref9(G+[w])[0]) == K
from gf9lib import ADD,MUL,CONJ
def hdot(a,b):
    s=0
    for x,y in zip(a,b): s=ADD[s][MUL[x][CONJ[y]]]
    return s
assert not all(hdot(g,w)==0 for g in G)
obj={
 "target_id":"eaqecc-qutrit-codetables-gaps",
 "n":n,"k":K-h,"c":n-K-h,"d":10,
 "field":"GF(9) = GF(3)[w]/(w^2 - w - 1); a + b*w encoded as a + 3b (0..8); conj(x) = x^3",
 "S_convention":"S rows are (x|z) over GF(3), 2n columns; symplectic form <(x|z),(x'|z')> = x.z' - z.x' (J = [[0,I],[-I,0]]); S = phi(D9) with phi(a + b*w) = (a | b), rows r and w*r for each row r of D9",
 "G9":G,"D9":D,"S":S,
 "hull_dimension":h,
 "classical_witness_weight10":w,
 "construction":"Hermitian construction (Luo, Ezerman, Grassl and Ling, arXiv:2207.05647, Prop. 1): C is the [32,19,10]_9 Construction X code on the Hermitian curve y^3+y=x^4 over GF(9), object sha256 e9e64b4eef94a2fc783bf8e027b849d0d931a3641607aa98121561a77cb77965; its Hermitian hull has dimension 4, so C^perp_H has dimension 13 and S=phi(C^perp_H) has 26 independent generators; c = n-K-h = 9 and k = K-h = 15. The symplectic dual is phi(C) and its isotropic part is phi(C cap C^perp_H); the explicit weight-10 witness w lies in C and outside C^perp_H, so the EA distance is exactly 10.",
 "classical_source":"known-knowns/codetables-binary-linear/2026-10-28-abshalom-dayan-e9e64b4e/object/code_q9_n32_k19_d10.json (sha256 e9e64b4eef94a2fc783bf8e027b849d0d931a3641607aa98121561a77cb77965)"
}
out=sys.argv[1] if len(sys.argv)>1 else "object.json"
json.dump(obj,open(out,"w"))
print(json.dumps({"n":n,"K":K,"hull":h,"ea_k":K-h,"ea_c":n-K-h,"S_rows":len(S),"S_cols":len(S[0]),"D_rows":len(D),"witness_weight":sum(1 for x in w if x),"out":out}))
