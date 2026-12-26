from fractions import Fraction as F
from itertools import combinations
import json
from pathlib import Path
from math import ceil

def ap(A,k,q):
    return next((tuple(a+i*d for i in range(k)) for a in A for d in range(q,(max(A,default=0)-a)//(k-1)+1,q) if all(a+i*d in A for i in range(k))),None)
def harmonic(A): return sum((F(1,a) for a in A),F(0))
N=12; abel=0; residue=0; greedy=0
for mask in range(1<<N):
    A={a for a in range(1,N+1) if mask>>(a-1)&1}
    for M in range(2,N+1):
        lhs=harmonic({a for a in A if a>=M})
        rhs=F(len(A),N)-F(sum(a<M for a in A),M)+sum((F(sum(a<=n for a in A),n*(n+1)) for n in range(M,N)),F(0))
        assert lhs==rhs
        abel+=1
    for q in range(1,5):
        for k in (3,4):
            apq=ap(A,k,q)
            parts=[{(n-a)//q for n in A if (n-a)%q==0} for a in range(1,q+1)]
            assert bool(apq)==any(ap(B,k,1) for B in parts)
            residue+=1
            rem=set(A); pack=[]
            while (x:=ap(rem,k,q)) is not None:
                assert set(x)<=rem
                pack.append(x); rem.difference_update(x)
            assert ap(rem,k,q) is None
            if A:
                M=min(A); w=sum((F(1,M+i*q) for i in range(k)),F(0))
                assert harmonic(A)-harmonic(rem)<=len(pack)*w
                assert len(pack)>=ceil((harmonic(A)-harmonic(rem))/w)
            greedy+=1
# Synthetic exact monotone density envelope on finite domain; no asymptotic source inference.
envelopes=0
for p in range(1,5):
 for N in range(4,25):
  for M in range(4,N+1):
   f=lambda n:F(1,n**p)
   # Cell comparison through simple lower rectangle, not numerical quadrature.
   # f(n)/(n+1) <= f(n)/n <= integral_{n-1}^n x^(-p-1) dx.
   for n in range(M,N):
    assert f(n)/F(n+1) <= (F(1,(n-1)**p)-F(1,n**p))/p
    envelopes+=1
result={"abel_equalities":abel,"modular_AP_equivalences":residue,"greedy_weight_controls":greedy,"monotone_integral_cell_controls":envelopes,"scope":"finite exact controls; analytic tail formula and conditional source transfer proved separately"}

print(json.dumps(result,indent=2))
