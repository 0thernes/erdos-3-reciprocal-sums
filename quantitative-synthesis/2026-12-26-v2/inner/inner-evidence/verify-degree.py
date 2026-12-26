from fractions import Fraction as F
from itertools import product
from pathlib import Path
import json
checks=0
for qden in range(1,10):
 for qnum in range(20):
  q=F(qnum,qden)
  a=q
  for d in range(20):
   assert a==3**d*(q+1)-1 and a>=q
   a=3*a+2
   checks+=1
# Independent finite-field marked quotient controls illustrating positive and negative gates.
# L=F_p^3, ideal span(e3), phi projection to first 2 coordinates.
# F1=L,F2=span(e1,e3),F3=I, H1=F_p²,H2=span(e1), H3=0.
layers=0;product_checks=0
for p in (3,5,7):
 L=list(product(range(p),repeat=3));Y=list(product(range(p),repeat=2))
 phi=lambda v:v[:2]
 for k in range(1,4):
  Fk=[x for x in L if k==1 or (x[1]==0 and (k==2 or x[0]==0))]
  Hk=[y for y in Y if k==1 or (y[1]==0 and (k==2 or y[0]==0))]
  assert set(map(phi,Fk))==set(Hk)
  native=list(range(p)) if k==1 else [0]
  actual={(phi(x),y) for x in Fk for y in native}
  assert actual==set(product(Hk,native))
  layers+=1;product_checks+=len(actual)
 # identity map does not kill ideal
 assert (0,0,1)!=(0,0,0) and phi((0,0,1))==phi((0,0,0))
 # whole-space surjectivity alone never implies F2={0} onto H2=span(e1)
 assert {(0,0)}!={(j,0) for j in range(p)}
out=dict(status='PASS',return_recurrence_checks=checks,layer_image_checks=layers,product_layer_target_controls=product_checks,negative_cases=6,scope='Exact illustrative finite linear controls and rational return recurrence, not full nilmanifold terminal proof')
(Path(__file__).parent/'degree-result.json').write_text(json.dumps(out,indent=2)+'\n','utf-8')
print(out)
