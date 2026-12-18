"""Delsarte LP with integrality of shell sums about all ambient words."""
import os
os.environ.update(OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1',MKL_NUM_THREADS='1')
from model import decode, patterns, side
from itertools import product
from pathlib import Path
import sys, json
from model import count
from dual import distances,rows
from math import comb
from functools import cache
from scipy.optimize import linprog
import numpy as np
from fpylll import IntegerMatrix, LLL

@cache
def tensors(n,q):
    Z=np.zeros((n+1,n+1,n+1),np.int64)
    for u in patterns(n,q):
        i,j,k=side(u)
        Z[k,i,j]+=count(n,q,u)
    return Z

def geometry(spec):
    b,n,q,d=spec
    D=distances(*spec)
    T=np.array([np.kron(tensors(b,2)[i],tensors(n,q)[j]) for i,j in D])
    return D,T,2**b*q**n

def short_vectors(cov):
    k=len(cov)
    vals,V=np.linalg.eigh(cov)
    mat=V*np.sqrt(np.maximum(vals,1e-8))
    B=IntegerMatrix.from_matrix(np.rint(mat*1.e9).astype(np.int64).tolist())
    U=IntegerMatrix.identity(k)
    LLL.reduction(B,U,delta=.98)
    Y=np.array([[int(x) for x in v] for v in U],np.int64)
    A=Y[:min(20,k)]
    i,j=np.triu_indices(len(A),1)
    return np.vstack((np.eye(k,dtype=np.int64),Y,A[i]+A[j],A[i]-A[j]))

def find(t,M):
    spec=decode(t)
    D,T,P=geometry(spec)
    mu=M*np.diag(T[0])/P
    L=[(list(tag),[M*x-h*(i==0) for i,x in enumerate(v)]) for tag,v,h in rows(*spec,M)]
    for it in range(18):
        A=np.array([v for _,v in L],float)
        c=A[:,0,None]+(M-1)*A[:,1:]
        f=np.maximum(1,np.max(abs(c),axis=1))
        x=linprog([0.]*(len(D)-1)+[-1.],np.column_stack((-c/f[:,None],np.ones(len(c)))),
             np.zeros(len(c)),A_eq=[[1.]*(len(D)-1)+[0.]],b_eq=[1.],
             bounds=[(0,None)]*(len(D)-1)+[(None,None)],options=dict(dual_feasibility_tolerance=1.e-10,primal_feasibility_tolerance=1.e-10))
        if not x.success: return
        if x.fun>1.e-12:
            total=[0]*len(D)
            terms=[]
            for a,(tag,v) in zip(-x.ineqlin.marginals/f,L):
                w=round(float(a)*10**50)
                if w>0:
                    terms.append([w,tag])
                    for j,u in enumerate(v): total[j]+=w*u
            gap=-total[0]-(M-1)*max(total[1:])
            if gap>0:
                return dict(exclude=M,margin=gap,terms=terms)
        g=np.r_[1,(M-1)*x.x[:-1]]
        cov=(M/P)*np.einsum('i,ijk->jk',g,T)-np.outer(mu,mu)
        Y=short_vectors(cov)
        a=Y @ mu
        frac=a-np.floor(a)
        v=frac*(1-frac)-np.sum((Y @ cov)*Y,axis=1)
        nh=0
        for i in np.argsort(-v):
            if v[i]<1.e-7 or nh>=16:break
            z=Y[i]
            if max(abs(z))>5000:continue
            r=int(np.floor(a[i]))
            tag=['H',r,z.tolist()]
            if any(u==tag for u,_ in L):continue
            h=(2*r+1)*M*int(z @ np.diag(T[0]))-P*r*(r+1)
            w=[M*int(z @ u @ z)-h*(k==0) for k,u in enumerate(T)]
            L.append((tag,w))
            nh+=1
        if not nh:break
