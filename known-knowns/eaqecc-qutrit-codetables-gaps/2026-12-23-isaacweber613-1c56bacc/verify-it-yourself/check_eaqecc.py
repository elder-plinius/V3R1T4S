#!/usr/bin/env python3
"""Checker for claim/object/eaqecc_32_15_10_9.json.

Verifies, from the definition and the Hermitian construction:
  rank(S)=26, rank(S J S^T)=18 (c=9), k=32-26+9=15;
  S = phi(D9), D9 = C^perp_H, span(S)^perp = phi(C) (dimension 38);
  the isotropic part is phi(H), H = C cap C^perp_H;
  every codeword of C has weight >= 10 (exact hdep run on G9, all subsets <=9);
  the explicit weight-10 vector w is in C and not in C^perp_H, so phi(w) is in
  S^perp outside the isotropic part and has symplectic weight 10.
Hence exact EA minimum distance d=10.
"""
import json, os, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
P = 3

def rref_mod(M, mod):
    M = [[x % mod for x in r] for r in M]; piv = []; r = 0
    for c in range(len(M[0]) if M else 0):
        p = next((i for i in range(r, len(M)) if M[i][c]), None)
        if p is None: continue
        M[r], M[p] = M[p], M[r]
        inv = next(x for x in range(1, mod) if (M[r][c] * x) % 3 == 1) if mod == 3 else M[r][c]
        # GF(3) only here
        inv = 1 if M[r][c] % 3 == 1 else 2
        M[r] = [(v * inv) % 3 for v in M[r]]
        for i in range(len(M)):
            if i != r and M[i][c]:
                f = M[i][c]; M[i] = [(a - f * b) % 3 for a, b in zip(M[i], M[r])]
        piv.append(c); r += 1
    return M[:r], piv

def rank_s(M):
    if not M: return 0
    return len(rref_mod(M, 3)[0])

# GF(9): a + 3b = a + b w, w^2 = w + 1
ADD = [[0]*9 for _ in range(9)]; MUL = [[0]*9 for _ in range(9)]
for x in range(9):
    for y in range(9):
        a,b,c,d = x%3, x//3, y%3, y//3
        ADD[x][y] = (a+c)%3 + 3*((b+d)%3)
        MUL[x][y] = (a*c+b*d)%3 + 3*((a*d+b*c+b*d)%3)
CONJ = [MUL[MUL[x][x]][x] for x in range(9)]
def hdot(a,b):
    s=0
    for x,y in zip(a,b): s = ADD[s][MUL[x][CONJ[y]]]
    return s
def phi_rows(G9):
    out=[]
    for r in G9:
        for lam in (1,3):
            v=[MUL[lam][x] for x in r]
            out.append([x%3 for x in v] + [x//3 for x in v])
    return out
def symp(u,v,n):
    return (sum(a*b for a,b in zip(u[:n],v[n:])) - sum(a*b for a,b in zip(u[n:],v[:n]))) % 3

def main():
    path = sys.argv[1] if len(sys.argv)>1 else os.path.join(HERE, '..', 'object', 'eaqecc_32_15_10_9.json')
    o = json.load(open(path, encoding='utf-8'))
    n=o['n']; G=o['G9']; D=o['D9']; S=o['S']; w=o['classical_witness_weight10']
    K=len(G); assert all(len(r)==n for r in G) and len(S[0])==2*n
    checks={}
    checks['G9_rank'] = len(rref_mod([[x for x in [row[c] for c in range(n)]] for row in G], 999)) if False else None
    # GF(9) rank of G9 and D9 by gf9 rref
    def rref9(M):
        M=[r[:] for r in M]; r=0; piv=[]
        for c in range(len(M[0]) if M else 0):
            p=next((i for i in range(r,len(M)) if M[i][c]),None)
            if p is None: continue
            M[r],M[p]=M[p],M[r]
            iv=next(y for y in range(1,9) if MUL[M[r][c]][y]==1)
            M[r]=[MUL[iv][x] for x in M[r]]
            for i in range(len(M)):
                if i!=r and M[i][c]:
                    f=M[i][c]; M[i]=[ADD[a][MUL[(-f)%9 if False else 0][b]] for a,b in zip(M[i],M[r])] if False else None
            # redo elimination correctly with NEG
            M=[M[0]] if False else M
            # (implemented below via helper)
            break
        return None
    # simpler GF(9) rank using explicit negation table
    NEG=[next(y for y in range(9) if ADD[x][y]==0) for x in range(9)]
    def rank_gf9(M):
        A=[r[:] for r in M]; r=0
        for c in range(len(A[0]) if A else 0):
            p=next((i for i in range(r,len(A)) if A[i][c]),None)
            if p is None: continue
            A[r],A[p]=A[p],A[r]
            iv=next(y for y in range(1,9) if MUL[A[r][c]][y]==1)
            A[r]=[MUL[iv][x] for x in A[r]]
            for i in range(len(A)):
                if i!=r and A[i][c]:
                    f=A[i][c]
                    A[i]=[ADD[A[i][j]][MUL[NEG[f]][A[r][j]]] for j in range(len(A[0]))]
            r+=1
        return r
    checks['G9_rank']=rank_gf9(G); checks['D9_rank']=rank_gf9(D)
    checks['G9_herm_orthogonal_D9']=all(hdot(g,d)==0 for g in G for d in D)
    checks['D9_is_dual']=(checks['D9_rank']==n-K and checks['G9_herm_orthogonal_D9'])
    checks['S_rank']=rank_s(S)
    gram=[[symp(u,v,n) for v in S] for u in S]
    gr=rank_s(gram); checks['gram_rank']=gr; checks['c']=gr//2
    checks['k']=n-checks['S_rank']+checks['c']
    # S = phi(D9) exactly as a subspace
    PH=phi_rows(D)
    checks['phi_D_rank']=rank_s(PH); checks['S_equals_phi_D']=(rank_s(S+PH)==checks['S_rank']==checks['phi_D_rank'])
    # phi(C) is the symplectic dual of S
    PC=phi_rows(G)
    checks['phi_C_rank']=rank_s(PC)
    checks['phi_C_orthogonal_S']=all(symp(u,v,n)==0 for u in PC for v in S)
    checks['phi_C_is_symplectic_dual']=(checks['phi_C_rank']==2*n-checks['S_rank'] and checks['phi_C_orthogonal_S'])
    # exact classical minimum distance check by hdep (all subsets up to weight 9)
    exe=os.path.join(HERE,'hdep.exe')
    data=f"{K} {n}\n"+"\n".join(" ".join(map(str,r)) for r in G)+"\n"
    cp=subprocess.run([exe,'9'],input=data,capture_output=True,text=True)
    checks['hdep_G9_W9_output']=cp.stdout.strip().replace("\n"," | ")
    checks['classical_d_ge_10']=('no dependent set of size <= 9' in cp.stdout)
    # witness in C and outside C^perp_H
    checks['witness_weight']=sum(1 for x in w if x)
    checks['witness_in_C']=(rank_gf9(G+[w])==K)
    checks['witness_not_in_hull']=(not all(hdot(g,w)==0 for g in G))
    checks['ea_distance_exact_10']=(checks['classical_d_ge_10'] and checks['witness_weight']==10 and checks['witness_in_C'] and checks['witness_not_in_hull'])
    checks['cell_matches']=(checks['S_rank']==26 and checks['c']==9 and checks['k']==15 and checks['ea_distance_exact_10'] and o['n']==32 and o['k']==15 and o['c']==9 and o['d']==10)
    print(json.dumps(checks,indent=2,sort_keys=True))
    print("PASS" if checks['cell_matches'] else "FAIL")
    return 0 if checks['cell_matches'] else 1
if __name__=='__main__':
    sys.exit(main())
