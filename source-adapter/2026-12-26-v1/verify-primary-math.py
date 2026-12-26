from fractions import Fraction as F
from itertools import product
import json,math
# Source existential AP on a finite natural subset vs first-pair enumerator.
def has_source(A,k):
 if not k:return True
 if not A:return False
 if k==1:return True
 H=max(A)
 return any(all(x+i*d in A for i in range(k)) for x in A for d in range(1,H+1))
def has_own(A,k):
 if k==0:return True
 if k==1:return bool(A)
 return any(all(x+i*(y-x) in A for i in range(k)) for x in A for y in A if y>x)
def subsets(xs):
 xs=list(xs)
 for mask in range(1<<len(xs)):yield {x for j,x in enumerate(xs) if mask>>j&1}
ap=card=pinfx=small=zero=recip=0
ext=[]
for N in range(11):
 sets=list(subsets(range(1,N+1)))
 row=[]
 for k in range(7):
    vals=[len(S) for S in sets if not has_source(S,k)]
    r=max(vals,default=0);row.append(r)
    assert 0<=r<=N
    if k>0:assert any(len(S)==r and not has_own(S,k) for S in sets)
    for S in sets:
        assert has_source(S,k)==has_own(S,k);ap+=1
        if not has_own(S,k):assert len(S)<=r;card+=1
        if has_source(S,3) and k<3:assert has_own(S,k);small+=1
 ext.append(row)
 # All finite seeds A including zero.
 for A in subsets(range(N+1)):
    B=A-{0}
    def w(S,n):return F(1,n) if n and n in S else F()
    for n in range(N+1):assert w(A,n)==w(B,n);zero+=1
    assert sum(w(A,n) for n in range(N+1))==sum(F(1,n) for n in B);recip+=1
    for k in range(1,7):
        if not has_own(A,k):
            assert not has_own(B,k)
            S=set(range(N))&B
            assert S<=set(range(1,N+1)) and len(S)<=row[k];pinfx+=1
assert not has_own({7},3) and has_own({7},1) # d=0 mutation falsely succeeds.
assert has_own({0,1,2},3) and not has_own({1,2},3) # deletion need not preserve AP itself.
# e<3 rational: sum0..3 + tail bounded by geometric starting 1/24,
# each following ratio<=1/5.
assert sum(F(1,math.factorial(i)) for i in range(4))+F(1,24)*F(5,4)<3
# exp(t) >= tÃ‚Â²/2; positive Taylor lower sums certify exact controls
rate=reverse=prefix=base=0
for a,alpha,x in product((F(1,100),F(1,3),F(1),F(5,2)),(F(1,8),F(1,2),F(1),F(2)),(F(0),F(1,31),F(1,2),F(1),F(3),F(17),F(100))):
 t=alpha*x;lower=sum(t**j/math.factorial(j) for j in range(5))
 assert a*lower>=a*alpha**2*x*x/2;rate+=1
# For integer s>=2, polynomial term degree m=s+1 suffices to dominate
# arbitrary coefficient times x^s. General real s proof in paper.
for aa,alpha,c,s in product((F(1,10),F(1),F(5)),(F(1,3),F(1),F(2)),(F(1,10),F(1),F(4)),range(2,8)):
 m=s+1;K=aa*alpha**m/math.factorial(m);x=max(F(1),2*c/K)
 assert K*x**m-c*x**s>=c*x**s;reverse+=1
# Monotone finite-prefix exponent and log-base affine inequality exact in
# symbolic coordinates L=ln b>0, q=ln ln b (only relation not needed).
for c,x,X,j in product((F(1,10),F(1),F(2)),range(9),range(9),range(2,7)):
 if x<=X:assert c*X**j-c*x**j>=0;prefix+=1
for L,q,x in product((F(1,3),F(1),F(2),F(7)),range(-4,5),range(20)):
 if x>=max(1,2*abs(q)):assert (F(x)-q)/L>=F(x)/(2*L)>0;base+=1
out={'AP_definition_checks':ap,'extremal_card_checks':card,'small_k_prefix_checks':small,'zero_pointwise_checks':zero,'reciprocal_finite_checks':recip,'finite_prefix_inclusion_checks':pinfx,'exact_rate_controls':rate,'nonconverse_controls':reverse,'prefix_exponent_controls':prefix,'base_conversion_controls':base,'negative_controls':2,'small_extremal_table_k0_to6':ext,'scope':'mathematical adapter, source draft uncompiled'}
print(json.dumps(out,indent=2))
