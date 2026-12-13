"""Finite fields in polynomial coordinates. Integer encodings put coordinate zero first."""
import itertools,math
from functools import lru_cache
def digits(a,q,n):return [(a//q**i)%q for i in range(n)]
def pack(v,q):return sum(a*q**i for i,a in enumerate(v))
def gauss(q,m,t):
    return math.prod(q**m-q**i for i in range(t))//math.prod(q**t-q**i for i in range(t))
def cells(q,m,t):
    for p in itertools.combinations(range(m),t):
        free=[(i,j) for i,k in enumerate(p) for j in range(k+1,m) if j not in p]
        yield p,free,q**len(free)
def grass(q,m,t,i):
    for p,free,count in cells(q,m,t):
        if i>=count:i-=count;continue
        assert i>=0
        v=[q**j for j in p]
        for h,j in free:
            v[h]+=i%q*q**j;i//=q
        return v
    raise IndexError
def base(q):
    if q in (2,3,5,7):return lambda a,b:(a+b)%q,lambda a,b:a*b%q
    if q in (4,8):
        def mul(a,b):
            v=0
            while b:
                if b&1:v^=a
                a*=2
                if a>=q:a^=q+3
                b//=2
            return v
        return int.__xor__,mul
    assert q==9
    return (lambda a,b:(a%3+b%3)%3+3*((a//3+b//3)%3),
            lambda a,b:(a%3*(b%3)-a//3*(b//3))%3+3*((a//3*(b%3)+b//3*(a%3))%3))
class Field:
    def __init__(self,q,m,f=None):
        self.q,self.m,self.Q=q,m,q**m
        self.a,self.b=base(q)
        self.neg=[next(j for j in range(q) if self.a(i,j)==0) for i in range(q)]
        self.inv=[0]+[next(j for j in range(q) if self.b(i,j)==1) for i in range(1,q)]
        self.v=lambda x:digits(x,q,m)
        self.basis=[q**i for i in range(m)]
        for h in ([f] if f else range(1,self.Q)):
            if h%q==0:continue
            self.f,self.coeff=h,self.v(h)
            if self.irred():return
        raise ValueError('reducible modulus')
    def add(self,x,y):
        if self.q in (2,4,8):return x^y
        return pack((self.a(i,j) for i,j in zip(self.v(x),self.v(y))),self.q)
    def sub(self,x,y):return self.add(x,self.mul(y,self.neg[1]))
    def mul(self,x,y):
        if not x or not y:return 0
        if x==1:return y
        if y==1:return x
        a=self.v(x);v=[0]*self.m
        for d in self.v(y):
            if d:v=[self.a(i,self.b(j,d)) for i,j in zip(v,a)]
            a=[self.a(i,self.b(j,a[-1])) for i,j in zip([0]+a[:-1],self.coeff)]
        return pack(v,self.q)
    def power(self,x,n):
        r=1
        while n:
            if n&1:r=self.mul(r,x)
            n//=2
            if n:x=self.mul(x,x)
        return r
    def reduce(self,v,track=False):
        pairs=[[x,self.q**i if track else 0] for i,x in enumerate(v)]
        h=0
        for j in self.basis:
            k=next((l for l in range(h,len(v)) if pairs[l][0]//j%self.q),None)
            if k is None:continue
            pairs[h],pairs[k]=pairs[k],pairs[h]
            c=self.inv[pairs[h][0]//j%self.q]
            pairs[h]=[self.mul(x,c) for x in pairs[h]]
            for l in range(len(v)):
                c=pairs[l][0]//j%self.q
                if l!=h and c:pairs[l]=[self.sub(x,self.mul(y,c)) for x,y in zip(pairs[l],pairs[h])]
            h+=1
        return h,pairs
    def irred(self):
        # x^(q^m) = x and x^(q^i)-x is a unit for every i <= m/2.
        x=self.q
        for i in range(1,self.m+1):
            x=self.power(x,self.q)
            if 2*i<=self.m:
                z=self.sub(x,self.q)
                if self.reduce([self.mul(z,u) for u in self.basis])[0]<self.m:return False
        return x==self.q
    def linear(self,c,x):
        y=0
        for a in c:
            y=self.add(y,self.mul(a,x));x=self.power(x,self.q)
        return y
    def annihilator(self,B):
        c=[1]
        for u in B:
            r=self.linear(c,u);assert r
            a=self.power(r,self.q-1)
            c=[self.sub(x,self.mul(a,y)) for x,y in zip([0]+[self.power(x,self.q) for x in c],c+[0])]
        assert c[-1]==1 and all(not self.linear(c,v) for v in B)
        return c
    def reverse(self,B):
        q=self.q
        c=self.annihilator(B)
        col=[self.linear(c,v) for v in self.basis]
        rank,rr=self.reduce([v//q**5 for v in col],True)
        tail=list(B)
        for _,v in rr[rank:]:
            if self.reduce(tail+[v])[0]>len(tail):tail.append(v)
            if len(tail)==5:break
        assert len(tail)==5
        out=[(self.linear(c,y),y) for y in tail]
        assert max(x for x,y in out)<q**5 and self.reduce([x for x,y in out])[0]==2
        return tuple(x+q**5*y for x,y in out)
    def graph(self,k,t,idx):
        c=digits(idx,self.Q,t)
        return tuple(e+self.q**k*self.linear(c,e) for e in self.basis[:k])
@lru_cache(None)
def field(q,m):return Field(q,m)
