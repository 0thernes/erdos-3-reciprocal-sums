# Explicit harmonic tails and congruence-restricted finite progression packing from Family159's literal density theorem

Alexander Stephen Donahue, Independent Researcher, Spokane, Washington; ORCID 0009-0006-8168-9648. AI-assisted private research note, 26 Dec 2026. MSC2020 11B25, 11B30. Analytic conditional transfer, no Lean or new upstream replay.

## Source contract

OpenAI pinned revision 3344da59991ed94f9ba711217b29c1d760badfa6, actual Model.lean (Git blob 156947ed5e96871e0d5eb7eba8293971cffc0d16, SHA256 35a9de981b6ca7c218f86848167e3c369d37474653f966a2c716bf822ff2101e) defines APFree as absence of a positive-integer-step k-AP, extremalNumber as the maximum size of an AP-free subset of [1,N], and QuantitativeDensityBound k:
  exists C,c,eta>0, for every integer N>=3,
  r_k(N) <= C N exp(-c(log log N)^(1+eta)).
Actual Results/Conclusions.lean (Git blob ca90287d54ff26e7a16e531b342974726f369327) names manuscriptQuantitativeDensityTheorem for each k>=3. These exact pinned source files were read through git show, not dirty working files. This is double-log, not the manuscript's stronger single-log rate. The constants are existential and NOT extracted from source. The independently checked conditional reciprocal implication in 0thernes/erdos-3-reciprocal-sums is preserved at a216fefca1eb44ed50fc2453219e821d1c2f8ab8, with lean/Bridge.lean block_bound, sum_dyadic_bound, summable_of_dyadic_count and lean/LogDecay.lean eventually_loglog_decay, summable_loglog_density, summable_of_loglog_count. The source-adapter/2026-12-26-v1/SourceAdapter.lean.draft at this revision was expressly unelaborated. We derive stronger explicit mathematical consequences of those source semantics, assuming the named density conclusion. Not a new density proof or a fresh kernel replay.

## Theorem 1 (explicit harmonic tail without dyadic loss)

Fix k>=3 and ANY positive constants C,c,eta satisfying the exact source bound. Put a=1+eta, f(x)=exp(-c(log log x)^a), x>=3. For integer M>=4, define T=log log(M-1), p=ca T^(a-1). When p>1, every k-AP-free A subset of positive integers satisfies
  sum_{n in A, n>=M} 1/n <= B(M),
  B(M)= C exp[T-c T^a]/(p-1).
It applies to finite sets and tails of infinite sets; no summability premise is required. The inequality is about arbitrary positive-step APs exactly as in the source. No modular wrap or zero reciprocal is used. This is an explicit stronger transfer than comparison with a summable dyadic j^-2 sequence: the tangent cutoff needs ca T^eta>1, not cT^eta>=2.

Proof. Write A(n)=|A cap [1,n]|. Summation by parts for integer L>=M gives exactly
  sum_{n in A cap [M,L]} 1/n = A(L)/L - A(M-1)/M
                            + sum_{n=M}^{L-1} A(n)/(n(n+1)).
A(L)/L <= C f(L) tends to zero, the boundary is nonpositive, and all weights in the last sum are nonnegative. Thus letting L tend to infinity proves
  sum_{n>=M} 1_A(n)/n <= C sum_{n>=M} f(n)/(n+1)
  <= C integral_{M-1}^infty f(x) dx/x.
The second inequality holds cell-by-cell: f is decreasing on [3,infinity), and for x in [n-1,n], f(x)/x >= f(n)/n >= f(n)/(n+1). No assumption that x f(x) itself is monotone is needed. The substitution t=log log x converts the integral to integral_T^infty exp(t-c t^a) dt. Convexity gives c t^a >= c T^a + p(t-T) for t>=T. The upper integrand is exp(T-c T^a) exp(-(p-1)(t-T)), whose exact integral yields B(M). In particular B(M) decreases for p>1 because derivative of the log of its expression in T equals 1-p-p'/(p-1)<0. The threshold M>=4 ensures the positive real powers in this proof are valid.

### Explicit tolerance cutoff (no unknown eventual prefix)
For any tolerance epsilon>0 and freely chosen theta>1, put
  T0=max(1, (theta/c)^(1/eta), log(C/((a theta-1)epsilon))/(theta-1)).
Then any M>=1+ceil(exp(exp(T0))) has p>=a theta>1 and B(M)<=epsilon. Indeed c T^eta>=theta implies T-cT^a<=(1-theta)T and p-1>=a theta-1. This valid explicit integer cutoff does not require a search over an eventuality witness. It does require values for the source constants, which are NOT supplied here. The two logs are natural.

### Sharpness of the envelope calculation, not of AP-free sets
As T tends to infinity, the tangent integral bound is asymptotically exact for the continuous envelope. Let s=ca T^(a-1)-1>0; set t=T+u/s. Divide the exact transformed integral by exp(T-cT^a)/s. The ratio is
  integral_0^infty e^-u exp(-c[(T+u/s)^a - T^a - a T^(a-1)u/s]) du.
Bracket >=0 by convexity. For fixed u, Taylor's theorem bounds it by a constant times T^(a-2)*(u/s)^2, which is O(T^-a) since s~ca T^(a-1); this is valid also for 1<a<2. Dominated convergence with e^-u gives ratio ->1. The discrete summation bound is likewise asymptotically equivalent. For x in [n,n+1], integral f(x)/x dx <= f(n)/n, so f(n)/(n+1) >= (M/(M+1))*integral over that cell. Sandwich the sum between the resulting integral from M and the integral from M-1. Their difference is at most f(M-1)/(M-1), which divided by exp(T-cT^a)/s is <= s/((M-1)log(M-1)) ->0. Hence no constant loss remains in the envelope approximation asymptotically. Neither sharpness statement means such an envelope is achieved by AP-free sets; indeed the actual extremal count may be much smaller.

## Theorem 2 (finite harmonic detection of modular-step APs and disjoint packing)

Fix modulus q>=1, integer M>=4q+1, and finite A subset [M,L] for some L>=M. The positive difference of an AP is required to be divisible by q, not that A itself be contained in one residue. Put J=ceil(M/q)-1>=4. Assume p(J)>1 in Theorem 1. Let H=sum_{n in A}1/n. If A contains no k-AP with difference divisible by q, then H<=B(J). Consequently H>B(J) certifies a genuine finite AP of length k with positive difference divisible by q, entirely within [M,L].

Proof. Partition by a in {1,...,q}, writing each n uniquely as a+qj. Every j for n>=M satisfies j>=ceil((M-a)/q)>=ceil(M/q)-1=J. Let A_a be the resulting j-set. A positive-step AP in A_a gives a positive-step AP in A with difference multiple of q, and conversely every such AP belongs to one residue and descends. Thus each A_a is k-AP-free. Since j>=J>=4, 1/(a+qj)<=1/(qj). Theorem 1 in each class gives the sharper individual bound B(max(J,ceil((M-a)/q)))/q. Summing at most q classes gives B(J), with no q multiplier. If only b residue classes are occupied, use (b/q)B(J), or sum their actual stronger cutoffs. This is a finite-to-finite detection criterion from the exact interval source, not an assumption about uniform density in finite residue classes. The map is an ordinary affine map, not a modular AP convention.

A packing consequence uses the finite weight increase directly. Define
  w(M,q,k)=sum_{i=0}^{k-1} 1/(M+iq)>0.
Take any maximal collection of pairwise vertex-disjoint k-APs in A with differences divisible by q. Every one has harmonic weight <=w(M,q,k), since its start>=M and difference>=q. The set remaining after their removal has no such AP, by maximality. If the collection has size P, then H<=P w+B(J), and so
  P >= max(0, ceil((H-B(J))/w)).
This lower bound holds for EVERY maximal disjoint collection, not only an optimum. A greedy algorithm that continues until no eligible AP remains is a finite way to realize the premise. It is stronger than the unconstrained existence implication, and uses the sharper step-dependent weight instead of k/M. In the infinite divergent case, any finite number of disjoint such progressions can be forced by choosing a finite L with H above the corresponding finite threshold, or by deleting finitely many previously found points; no effectiveness of L without information about A is presumed. For arbitrary finite L the source theorem's all-N>=3 form applies directly after translation/scaling. No explicit bound on L solely in k,q is asserted.

## Verification architecture
Run py -3.12 verify.py. The independent finite controls enumerate all subsets of [1,12], verify the exact Abel identity, equivalence of congruence-restricted APs with ordinary APs in each quotient, greedy packing deletion weight, and exact rational monotone integral cell inequalities. They do not numerically instantiate C,c,eta or substitute finite tests for the infinite analysis. All analytic consequences are conditional on the named exact density inequality and its constants. No stronger asymptotic exponent, 4c construction, public change or independent source replay is claimed. A common-toolchain Lean proof of this new transfer is a future formalization task.
