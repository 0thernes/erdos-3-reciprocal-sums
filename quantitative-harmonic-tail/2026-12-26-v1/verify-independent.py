from pathlib import Path
from fractions import Fraction as F
from itertools import combinations
import math,hashlib,json,subprocess,sys,tempfile,shutil
P=Path(__file__).resolve().parent
pins=json.loads((P/'source-pins.json').read_bytes())
prov=json.loads((P/'source-provenance.json').read_bytes())
assert prov['primary']['manifest_sha256']==pins['primary']
members=len(prov['primary']['members']);assert members==3
# Primary public replay is checked separately by verify.py. Historical source pins are not live external checkout traversals.
# Alternate exact Abel: arbitrary selected A in [1,10], vary both M and L.
abel=0
for mask in range(1<<10):
 Aset={i+1 for i in range(10)if mask>>i&1};arr=[sum(a<=n for a in Aset)for n in range(11)]
 for M in range(2,11):
  for L in range(M,11):
   J=sum(F(arr[n]-arr[n-1],n)for n in range(M,L+1))
   assert J==F(arr[L],L)-F(arr[M-1],M)+sum(F(arr[n],n*(n+1))for n in range(M,L))
   abel+=1
# Quotient cutoff min, actual exact congruence identity and weight, including multiples.
cutoffs=0;weights=0
for q in range(1,65):
 for M in range(4*q+1,8*q+5):
  J=(M-1)//q
  Ja=[(M-a+q-1)//q for a in range(1,q+1)]
  assert J==math.ceil(F(M,q))-1==min(Ja) and J>=4
  for a,j in enumerate(Ja,1):
   n=a+q*j;assert n>=M and n-q<M and F(1,n)<=F(1,q*j)
   weights+=1
  cutoffs+=1
# Every maximal disjoint collection. Use fixed actual start offset so J>=4.
# Enumerate APs by selected tuples, rather than greedy enumeration over step.
packchecks=0;sets=0;ap_equiv=0
for q in range(1,5):
 M=4*q+1;U=tuple(range(M,M+9))
 for k in (3,4):
  possible=[tuple(z)for z in combinations(U,k)if len({z[i+1]-z[i]for i in range(k-1)})==1 and (z[1]-z[0])%q==0]
  for mask in range(1<<len(U)):
   Y={u for i,u in enumerate(U)if mask>>i&1};eligible=[set(z)for z in possible if set(z)<=Y]
   direct={tuple(sorted(z))for z in eligible};lift=set()
   for a in range(1,q+1):
    quotient={(u-a)//q for u in Y if (u-a)%q==0}
    for z in combinations(sorted(quotient),k):
     if len({z[i+1]-z[i]for i in range(k-1)})==1:lift.add(tuple(a+q*j for j in z))
   assert lift==direct;ap_equiv+=1
   w=sum(F(1,M+i*q)for i in range(k));h=sum(F(1,u)for u in Y)
   # Enumerate all subsets of eligible APs via disjoint recursion.
   def visit(i,used,num):
    global packchecks
    if i==len(eligible):
     if any(not z&used for z in eligible):return
     rem=Y-used;tail=sum(F(1,u)for u in rem)
     assert len(used)==num*k and all(not z<=rem for z in eligible)
     assert h-tail<=num*w and num>=math.ceil((h-tail)/w)
     packchecks+=1;return
    visit(i+1,used,num)
    if not used&eligible[i]:visit(i+1,used|eligible[i],num+1)
   visit(0,set(),0);sets+=1
# Exact direct integral cell sandwich for synthetic f(x)=x^(-r).
cells=0
for r in range(1,8):
 for M in range(3,101):
  for n in range(M,M+5):
   lower=(F(1,n**r)-F(1,(n+1)**r))/r
   upper=(F(1,(n-1)**r)-F(1,n**r))/r
   a=F(1,n**r*(n+1))
   assert F(M,M+1)*lower<=a<=upper;cells+=1
out={'status':'PASS','primary_members':members,'upstream_source_blobs':len(pins['source_pins']),'own_source_blobs':len(pins['own_pins']),'primary_replay':json.loads((P/'primary-receipt.json').read_bytes()),'alternate_abel':abel,'exact_quotient_cutoffs':cutoffs,'quotient_weight_controls':weights,'finite_set_pack_cases':sets,'every_maximal_packing_controls':packchecks,'direct_quotient_ap_equivalence':ap_equiv,'alternate_integral_cells':cells,'scope':'mathematical PASS conditional on exact named density bound; explicit symbolic constants, continuous/discrete envelope equivalence not extremizers; no upstream replay or numeric source constants/Lean'}
if '--compare'in sys.argv:assert out==json.loads((P/'independent-receipt.json').read_bytes())
print(json.dumps(out,indent=2))
