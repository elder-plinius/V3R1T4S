"""Diagnostic for pure targets. Condition the distance counts on uncovered centers."""
from mark import *
from functools import cache
from collections import Counter
from model import patterns,count,side
from math import comb

from centers import near

class Holes(Mark):
    def blocks(self):
        super().blocks()
        m=self.m
        b,n,q,d=m.spec
        assert b==0
        h=(d-1)//2
        # The first moments are row sums divided by M.
        k=n+1
        data=[defaultdict(int) for _ in range(h+1)]
        for a,_,X,i,j,t in m.items:
            for (r,u,v),num in near(q,h,n-sum(X),*X).items():
                data[r][u*k+v,a]+=num
        hole=defaultdict(int)
        for X in patterns(n,q):
            i,j,z=side(X)
            if (0,z) in m.ids:
                hole[i*k+j,m.ids[0,z]]+=count(n,q,X)
        for g in data:
            for pos,c in g.items():hole[pos]-=c
        if q**n>m.M*sum(comb(n,i)*(q-1)**i for i in range(h+1)):data.append(hole)
        for z,u in enumerate(data[1:],1):
            a,b=zip(*u.keys())
            B=sp.csr_matrix((list(u.values()),(a,b)),shape=(k**2,self.size))
            self.psd.append(((0,-z,0),list(range(k)),B))
            self.types.append((10+z,B))
    def separate_moments(self,x):
        # For non-code centers there is no constant diagonal. Add a synthetic constant row.
        orig=self.types
        self.types=orig[:2]
        super().separate_moments(x)
        self.types=orig
        M=self.m.M
        for base,B in orig[2:]:
            k=round(B.shape[0]**.5)
            H=(B @ x).reshape(k,k)
            H=H*(M*M/H.sum())
            mu=H.sum(axis=1)/M
            cov=H-np.outer(mu,mu)
            Y=short_vectors(cov)
            a=Y @ mu
            f=a-np.floor(a)
            violation=f*(1-f)-np.sum((Y @ cov)*Y,axis=1)
            num=0
            for it in np.argsort(-violation):
                if violation[it]<1e-5 or num>8:break
                v=Y[it]
                r=int(np.floor(a[it]))
                if max(abs(v))>10000:continue
                tag=['H',base,r,v.tolist()]
                if str(tag) in self.used:continue
                V=v.astype(float)*M-r
                coeff=B.T @ np.outer(V,V-1).ravel()
                self.add(tag,{i:coeff[i] for i in np.flatnonzero(coeff)})
                num+=1
            if num:print('separate',base,num,violation.max(),flush=True)
    def emit(self,z,slices):
        print('possible separator; exact conversion required',flush=True)
