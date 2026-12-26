from fractions import Fraction as F
from itertools import combinations
import json
cross=0;cmp=0;dflow=0;norm=0
# no crossing AP among several exact separated intervals
I=[range(2*4**j,3*4**j) for j in range(6)]
pts={x:j for j,S in enumerate(I) for x in S}
for x,z in combinations(pts,2):
 if (x+z)%2:continue
 y=(x+z)//2
 if y in pts:
    assert pts[x]==pts[y]==pts[z]
    cross+=1
# brute small extremal and harmonic comparison
for k in range(3,7):
 H={};r={}
 for N in range(1,13):
    edges=[sum(1<<(x+j*d) for j in range(k)) for d in range(1,N) for x in range(N-(k-1)*d)]
    h=F(0);best=0
    for mask in range(1<<N):
     if any(mask&e==e for e in edges):continue
     h=max(h,sum((F(1,i+1) for i in range(N) if mask>>i&1),F(0)))
     best=max(best,mask.bit_count())
    H[N]=h;r[N]=best
 for N in H:
    D=sum(F(r[1<<j],1<<j) for j in range(N.bit_length()))
    assert D/12<=H[N]<=D
    if 2*N in r:assert r[2*N]<=2*r[N]
    cmp+=1
 for j in range(3):assert F(r[2**(j+1)],2**(j+1))<=F(r[2**j],2**j);norm+=1
# D_N shift integer constants; check reciprocal block bounds with exact rationals.
for k in range(3,120):
 L=(2*(k-1)-1).bit_length()
 for j in range(L+2,L+50):
    N=1<<j;D=(N-1)//(k-1)
    assert (1<<(j-L))<=D<=N
    assert F(1)+F(D,N)<=F(3,2)
    dflow+=1
for j in range(12):
 s=sum((F(1,i) for i in range(2**j,2**(j+1))),F(0))
 assert F(1,2)<=s<=1
print(json.dumps({'contained_AP3_checks':cross,'finite_harmonic_comparisons':cmp,'dyadic_monotonicity_checks':norm,'Dflow_shift_checks':dflow,'status':'PASS'},indent=2))
