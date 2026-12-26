from fractions import Fraction as Q
from itertools import product
import json,math
# Independent forbidden hypergraph bit masks, not the primary pair enumerator.
# Includes zero, vacuous k=0, singleton k=1, no d=0.
count=0;tab=[]
for N in range(11):
 D=(1<<N)-1;row=[]
 for k in range(7):
  if k==0:masks={0}
  elif k==1:masks={1<<i for i in range(N)}
  else:masks={sum(1<<(a+i*d)for i in range(k))for a in range(N)for d in range(1,N+1)if a+(k-1)*d<N}
  free=[s.bit_count()for s in range(1<<N)if all((s&t)!=t for t in masks)]
  row.append(max(free,default=0));count+=1<<N
 tab.append(row)
assert tab==[[0,0,0,0,0,0,0],[0,0,1,1,1,1,1],[0,0,1,2,2,2,2],[0,0,1,2,3,3,3],[0,0,1,3,3,4,4],[0,0,1,4,4,4,5],[0,0,1,4,5,5,5],[0,0,1,4,5,6,6],[0,0,1,4,6,7,7],[0,0,1,5,7,8,8],[0,0,1,5,8,8,9]]
# Finite inverse-zero and dyadic half-open block identity, explicit monotonic prefix bound.
zchecks=dchecks=0
for N in range(11):
 for b in range(1<<N):
  A0={i for i in range(N)if b>>i&1};B=A0-{0}
  for j in range(N+1):
   s=sum((Q(1,i)for i in A0 if 0<i<j),Q())
   t=sum((Q(1,i)for i in B if i<j),Q());assert s==t
   assert (B&set(range(j)))<=set(range(1,j+1));zchecks+=1
  for j in range(5):
   lo,hi=2**j,2**(j+1)
   s=sum((Q(1,i)for i in B if lo<=i<hi),Q())
   assert s<=Q(len(B&set(range(hi))),lo);dchecks+=1
# Rational lower Taylor independent derivative inequality, monotone threshold and rate base controls.
rchecks=0
for alpha,x,a in product((Q(1,7),Q(1,3),Q(2),Q(7,3)),range(0,25),(Q(1,9),Q(3),Q(8,7))):
 t=alpha*x
 assert a*(1+t+t*t/2+t**3/6)>=a*alpha**2*x*x/2;rchecks+=1
print(json.dumps({"independent_hypergraph_controls":count,"finite_zero_prefix_controls":zchecks,"dyadic_block_controls":dchecks,"rate_controls":rchecks,"scope":"mathematical implication only; joined Lean draft uncompiled"},indent=2))
