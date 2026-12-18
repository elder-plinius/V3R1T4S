#!/usr/bin/env python3
"""Active-set SLSQP minimax polish: min t s.t. |<u_j,u_k>|^2/(|u_j|^2|u_k|^2) <= t for all pairs with overlap > mu - band.
Rebuilds the active band each outer round. Usage: slsqp_polish.py in.txt out.txt [band] [rounds]"""
import sys, numpy as np
from scipy.optimize import minimize
import os
d,n=int(os.environ.get("DIM","3")),int(os.environ.get("N","33"))
def load(p):
    x=np.array([float(t) for t in open(p).read().split()]); V=(x[:d*n]+1j*x[d*n:]).reshape(n,d)
    return V/np.linalg.norm(V,axis=1,keepdims=True)
def save(p,V):
    with open(p,'w') as f:
        for v in V: f.write(' '.join(f'{z.real:.20f}' for z in v)+'\n')
        for v in V: f.write(' '.join(f'{z.imag:.20f}' for z in v)+'\n')
def mu(V):
    W=V/np.linalg.norm(V,axis=1,keepdims=True); G=np.abs(W.conj()@W.T); np.fill_diagonal(G,0); return G.max()
def polish(V,band=0.02,rounds=6):
    for r in range(rounds):
        V=V/np.linalg.norm(V,axis=1,keepdims=True)
        G=np.abs(V.conj()@V.T)**2; np.fill_diagonal(G,0); m=G.max()
        J,K=np.where(np.triu(G>m-band*2*np.sqrt(m),1))
        def unpack(z): return (z[:d*n]+1j*z[d*n:2*d*n]).reshape(n,d)
        def cons(z):
            U=unpack(z); nr=np.sum(np.abs(U)**2,1); ip=np.sum(U[J].conj()*U[K],1)
            return z[-1]-np.abs(ip)**2/(nr[J]*nr[K])
        def cjac(z):
            U=unpack(z); nr=np.sum(np.abs(U)**2,1); ip=np.sum(U[J].conj()*U[K],1)
            q=np.abs(ip)**2/(nr[J]*nr[K])
            # d q / d U_j (complex grad as d/dRe + i d/dIm): 2*(ip* U_k... )
            # q = |a|^2/(nj nk), a = sum conj(u_j) u_k ; gradient packed as d/dRe + i d/dIm
            gJ=2*np.conj(ip)[:,None]*U[K]
            gK=2*ip[:,None]*U[J]
            nJ=(nr[J]*nr[K])[:,None]
            GJ=gJ/nJ-2*q[:,None]*U[J]/nr[J][:,None]
            GK=gK/nJ-2*q[:,None]*U[K]/nr[K][:,None]
            A=np.zeros((len(J),2*d*n+1))
            for c in range(d):
                A[np.arange(len(J)),J*d+c]-=GJ[:,c].real; A[np.arange(len(J)),d*n+J*d+c]-=GJ[:,c].imag
                A[np.arange(len(J)),K*d+c]-=GK[:,c].real; A[np.arange(len(J)),d*n+K*d+c]-=GK[:,c].imag
            A[:,-1]=1; return A
        z0=np.concatenate([V.real.ravel(),V.imag.ravel(),[m]])
        e=np.zeros(len(z0)); e[-1]=1
        res=minimize(lambda z:z[-1],z0,jac=lambda z:e,constraints=[{'type':'ineq','fun':cons,'jac':cjac}],
                     method='SLSQP',options={'maxiter':500,'ftol':1e-16})
        Vn=unpack(res.x)
        if mu(Vn)<mu(V)-1e-15: V=Vn
        else: break
    return V/np.linalg.norm(V,axis=1,keepdims=True)
if __name__=='__main__':
    V=load(sys.argv[1]); m0=mu(V); band=float(sys.argv[3]) if len(sys.argv)>3 else 0.02
    V=polish(V,band); m1=mu(V); print(f"before={m0:.16f} after_slsqp={m1:.16f}"); save(sys.argv[2],V)
