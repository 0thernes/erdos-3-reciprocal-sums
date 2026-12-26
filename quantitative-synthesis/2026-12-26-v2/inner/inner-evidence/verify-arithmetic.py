from fractions import Fraction as F
from itertools import product
import json
from pathlib import Path
# Exact arithmetic endpoint interfaces (not analytic proof).
target=rank=cost=0
for q in range(2,21):
 for j in range(1,q+1):
  discount=F(j,q);eta=F(q-j,q)
  for t in range(16):
   lam=(1-discount)**(t+1)*eta
   assert 0<=lam<=1 and (1-discount)*lam==(1-discount)**(t+2)*eta
   target+=1
for s,d0,D,E in product(range(1,8),range(6),range(1,8),range(6)):
 for d in (0,d0+s*E):
  assert d+s*D<=d0+s*(D+E)
  rank+=1
for p,r,c,b in product(range(2,8),range(1,7),range(1,7),range(2,8)):
 P=max(c,r)+1
 assert (p+2)**P >= (p+2)**c+(p+2)**r
 Q=max(c,b)+1
 assert (p+2)**Q >= (p+2)**c+(p+2)**b
 cost+=1
out={'stage_discount':target,'fresh_rank_accounting':rank,'power_max_envelope':cost,'status':'PASS','scope':'elementary endpoint arithmetic only'}
(Path(__file__).parent/'arithmetic-result.json').write_text(json.dumps(out,indent=2)+'\n','utf-8')
print(out)
