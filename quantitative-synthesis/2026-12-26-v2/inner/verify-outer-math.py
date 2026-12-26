from pathlib import Path
from itertools import product
from collections import Counter
from fractions import Fraction as F
import json

def verify_hypergraph():
 controls=diagonal=0
 for m in range(2,8):
  for k in range(3,6):
   seen=Counter()
   diag_edges=set()
   for x in product(range(m),repeat=k):
    a=sum(i*v for i,v in enumerate(x))%m
    d=-sum(x)%m
    assert all(sum((i-j)*x[i] for i in range(k) if i!=j)%m==(a+j*d)%m for j in range(k))
    seen[a,d]+=1; controls+=1
    if d==0:
     for j in range(k):
      edge=(j,x[:j]+x[j+1:])
      assert edge not in diag_edges
      diag_edges.add(edge)
     diagonal+=1
   assert len(seen)==m*m and set(seen.values())=={m**(k-2)}
 return controls,diagonal

def verify_no_wrap():
 tests=0
 for N in range(1,81):
  m=4*N
  for k in range(3,7):
   for a in range(N):
    for d in range(1,m):
     vals=[(a+j*d)%m for j in range(k)]
     if max(vals)>=N:continue
     diffs=[b-a for a,b in zip(vals,vals[1:])]
     assert len(set(diffs))==1 and diffs[0]!=0
     tests+=1
 return tests

def verify_partition_exponents():
 tests=0
 for h in range(1,13):
  for p,d,e in product(range(1,8),range(0,13),range(1,7)):
   r=p*(d+1)**(2*(h-1))
   target=p*((h+2)*e+1)*(d+1)**(2*h)
   assert r*((h+2)*e*(d+1)**2+1)<=target
   tests+=1
 return tests

def verify_reset_schedule():
 cnt=0
 for s,rank,p in product(range(1,9),range(0,11),range(1,5)):
  B=p*(rank+1)**(2*s)
  for h in range(1,s+1):
   # symbolic exponent rather than astronomical threshold integers
   eT=(2*B)**(s+1-h); en=(2*B)**(s-h); eH=2*en
   assert B*eH==eT
   assert (2*p)**s*(rank+1)**(2*s*s)==(2*B)**s
   assert p*(rank+1)**(2*h)*eH<=eT
   cnt+=1
 return cnt

def verify_gain():
 cnt=0
 for s in range(1,8):
  for xi in (F(1,10),F(1,3),F(1),F(2),F(10)):
   H0=1+xi;delta=(H0-1)/(4*(s+1)*H0);kappa=(1-delta)**(s+1)
   H=H0
   for j in range(5):
    assert H==(kappa*H0)**(2**j)/kappa and kappa*kappa*H>1
    new=kappa*H*H
    a=1/(new*new)
    assert H*H*a<1 and H**3*a<=1
    H=new;cnt+=1
 return cnt

def main():
 h,d=verify_hypergraph()
 data=dict(status='PASS',hypergraph_map_tuples=h,diagonal_edge_disjoint_tuples=d,
           no_wrap_AP_controls=verify_no_wrap(),partition_exponent_controls=verify_partition_exponents(),
           reset_scale_exponent_controls=verify_reset_schedule(),gain_controls=verify_gain(),
           scope='Finite exact independent checks of outer identities, not the analytic theorem contracts')
 (Path(__file__).parent/'outer-math-controls.json').write_text(json.dumps(data,indent=2)+'\n','utf-8')
 print(data)
if __name__=='__main__': main()
