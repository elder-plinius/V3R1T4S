#!/usr/bin/env python3
"""Checker for claim/object/eaqecc_32_15_10_9.json.

Verifies, from the definition and the Hermitian construction:
  rank(S)=26, rank(S J S^T)=18 (c=9), k=32-26+9=15;
  G9 has rank 19, D9 has rank 13 and is C^perp_H;
  S = phi(D9), and span(S)^perp = phi(C) (dimension 38);
  the isotropic part is phi(H), H = C cap C^perp_H;
  every codeword of C has weight >= 10 (exact hdep run on G9, all subsets <=9);
  the explicit weight-10 vector w is in C and not in C^perp_H, so phi(w) is in
  S^perp outside the isotropic part and has symplectic weight 10.
Hence exact EA minimum distance d=10.

The hdep helper is built from verify-it-yourself/hdep.c at check time; its exit
status and output are both required to be successful.
"""
import json, os, shutil, subprocess, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))

def rref_mod(M, mod):
    M = [[x % mod for x in r] for r in M]; r = 0
    for c in range(len(M[0]) if M else 0):
        p = next((i for i in range(r, len(M)) if M[i][c]), None)
        if p is None: continue
        M[r], M[p] = M[p], M[r]
        inv = 1 if M[r][c] % 3 == 1 else 2  # GF(3) only here
        M[r] = [(v * inv) % 3 for v in M[r]]
        for i in range(len(M)):
            if i != r and M[i][c]:
                f = M[i][c]; M[i] = [(a - f * b) % 3 for a, b in zip(M[i], M[r])]
        r += 1
    return M[:r]

def rank_s(M):
    if not M: return 0
    return len(rref_mod(M, 3))

# GF(9): a + 3b = a + b w, w^2 = w + 1
ADD = [[0]*9 for _ in range(9)]; MUL = [[0]*9 for _ in range(9)]
for x in range(9):
    for y in range(9):
        a,b,c,d = x%3, x//3, y%3, y//3
        ADD[x][y] = (a+c)%3 + 3*((b+d)%3)
        MUL[x][y] = (a*c+b*d)%3 + 3*((a*d+b*c+b*d)%3)
CONJ = [MUL[MUL[x][x]][x] for x in range(9)]
NEG = [next(y for y in range(9) if ADD[x][y] == 0) for x in range(9)]

def hdot(a, b):
    s = 0
    for x, y in zip(a, b):
        s = ADD[s][MUL[x][CONJ[y]]]
    return s

def rank_gf9(M):
    A = [r[:] for r in M]; r = 0
    for c in range(len(A[0]) if A else 0):
        p = next((i for i in range(r, len(A)) if A[i][c]), None)
        if p is None: continue
        A[r], A[p] = A[p], A[r]
        iv = next(y for y in range(1, 9) if MUL[A[r][c]][y] == 1)
        A[r] = [MUL[iv][x] for x in A[r]]
        for i in range(len(A)):
            if i != r and A[i][c]:
                f = A[i][c]
                A[i] = [ADD[A[i][j]][MUL[NEG[f]][A[r][j]]] for j in range(len(A[0]))]
        r += 1
    return r

def phi_rows(G9):
    out = []
    for r in G9:
        for lam in (1, 3):
            v = [MUL[lam][x] for x in r]
            out.append([x % 3 for x in v] + [x // 3 for x in v])
    return out

def symp(u, v, n):
    return (sum(a*b for a, b in zip(u[:n], v[n:])) - sum(a*b for a, b in zip(u[n:], v[:n]))) % 3

def build_hdep(tmpdir):
    """Compile hdep.c from source and return the executable path."""
    hdep_c = os.path.join(HERE, 'hdep.c')
    if not os.path.isfile(hdep_c):
        raise RuntimeError('hdep.c is missing')
    compiler = None
    for cand in (os.environ.get('CC'), 'cc', 'gcc', 'clang'):
        if cand and shutil.which(cand):
            compiler = shutil.which(cand)
            break
    if compiler is None:
        raise RuntimeError('no C compiler found (tried $CC, cc, gcc, clang)')
    exe = os.path.join(tmpdir, 'hdep.exe' if os.name == 'nt' else 'hdep')
    cp = subprocess.run([compiler, '-O2', '-std=c99', hdep_c, '-o', exe], capture_output=True, text=True)
    if cp.returncode != 0 or not os.path.isfile(exe):
        detail = (cp.stdout + cp.stderr).strip()
        raise RuntimeError('compiling hdep.c failed: ' + detail[:300])
    return exe

def main():
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, '..', 'object', 'eaqecc_32_15_10_9.json')
    with open(path, encoding='utf-8') as f:
        o = json.load(f)
    n = o['n']; G = o['G9']; D = o['D9']; S = o['S']; w = o['classical_witness_weight10']
    K = len(G)
    if not (all(len(r) == n for r in G) and all(len(r) == n for r in D) and S and all(len(row) == 2*n for row in S)):
        print('FAIL: malformed object dimensions')
        return 1
    checks = {}
    checks['G9_rank'] = rank_gf9(G); checks['D9_rank'] = rank_gf9(D)
    checks['G9_herm_orthogonal_D9'] = all(hdot(g, d) == 0 for g in G for d in D)
    checks['D9_is_dual'] = (checks['D9_rank'] == n - K and checks['G9_herm_orthogonal_D9'])
    checks['S_rank'] = rank_s(S)
    gram = [[symp(u, v, n) for v in S] for u in S]
    checks['gram_rank'] = rank_s(gram); checks['c'] = checks['gram_rank'] // 2
    checks['k'] = n - checks['S_rank'] + checks['c']
    # S = phi(D9) exactly as a subspace
    PH = phi_rows(D)
    checks['phi_D_rank'] = rank_s(PH)
    checks['S_equals_phi_D'] = (rank_s(S + PH) == checks['S_rank'] == checks['phi_D_rank'])
    # phi(C) is the symplectic dual of S
    PC = phi_rows(G)
    checks['phi_C_rank'] = rank_s(PC)
    checks['phi_C_orthogonal_S'] = all(symp(u, v, n) == 0 for u in PC for v in S)
    checks['phi_C_is_symplectic_dual'] = (checks['phi_C_rank'] == 2*n - checks['S_rank'] and checks['phi_C_orthogonal_S'])
    # exact classical minimum distance check: build hdep from source, then run it
    data = f"{K} {n}\n" + "\n".join(" ".join(map(str, r)) for r in G) + "\n"
    tmpdir = tempfile.mkdtemp(prefix='eaqecc_hdep_')
    try:
        exe = build_hdep(tmpdir)
        checks['hdep_built_from_source'] = True
        cp = subprocess.run([exe, '9'], input=data, capture_output=True, text=True)
        checks['hdep_exit_code'] = cp.returncode
        checks['hdep_G9_W9_output'] = cp.stdout.strip().replace("\n", " | ")
        checks['classical_d_ge_10'] = (cp.returncode == 0 and 'no dependent set of size <= 9' in cp.stdout)
    except Exception as e:
        checks['hdep_built_from_source'] = False
        checks['hdep_exit_code'] = None
        checks['hdep_G9_W9_output'] = ''
        checks['hdep_error'] = str(e)[:400]
        checks['classical_d_ge_10'] = False
    finally:
        shutil.rmtree(tmpdir, ignore_errors=True)
    # witness in C and outside C^perp_H
    checks['witness_weight'] = sum(1 for x in w if x)
    checks['witness_in_C'] = (rank_gf9(G + [w]) == K)
    checks['witness_not_in_hull'] = (not all(hdot(g, w) == 0 for g in G))
    checks['ea_distance_exact_10'] = (
        checks['classical_d_ge_10'] and checks['witness_weight'] == 10
        and checks['witness_in_C'] and checks['witness_not_in_hull']
    )
    checks['rank_checks'] = (
        K == 19 and n == 32
        and checks['G9_rank'] == 19 and checks['D9_rank'] == 13
        and checks['S_rank'] == 26 and checks['gram_rank'] == 18
        and checks['phi_D_rank'] == 26 and checks['phi_C_rank'] == 38
        and checks['c'] == 9 and checks['k'] == 15
    )
    checks['duality_checks'] = (
        checks['G9_herm_orthogonal_D9'] and checks['D9_is_dual']
        and checks['S_equals_phi_D'] and checks['phi_C_orthogonal_S']
        and checks['phi_C_is_symplectic_dual']
    )
    checks['cell_matches'] = (
        checks['rank_checks'] and checks['duality_checks']
        and checks['ea_distance_exact_10']
        and o['n'] == 32 and o['k'] == 15 and o['c'] == 9 and o['d'] == 10
    )
    print(json.dumps(checks, indent=2, sort_keys=True))
    print("PASS" if checks['cell_matches'] else "FAIL")
    return 0 if checks['cell_matches'] else 1

if __name__ == '__main__':
    sys.exit(main())
