# Erdős #3 reciprocal sums, finite harmonic extremals and D-flow

26 December 2026 UTC. Independent exposition of a known equivalence, with explicit finite comparisons and D-flow connection. NOT a new proof of Erdős #3, no new quantitative density bound, no priority claim. Companion to Dot-Erdos3-160-Source-Crosswalk-2026-12-25; preserve distinctions between #3, #142 and OpenAI release items.

Primary antecedent: Green & Tao, *New bounds for Szemerédi's theorem, III: a polylogarithmic bound for r_4(N)*, arXiv:1705.01703, introduction, https://arxiv.org/pdf/1705.01703 (p.2 in PDF, citing Tao–Vu, *Additive Combinatorics*, Exercise 10.0.6). They explicitly identify Erdős reciprocal-sum conjecture with summability of dyadic extremal densities for all k. This is established background, not our discovery. We give the exact separated-interval converse and finite constants and join the prior D-flow interface.

## 1. Fixed-k equivalence of reciprocal convergence and dyadic extremal summability

For k≥3 and integer N≥1, let r_k(N) be maximal cardinality of a subset of {1,...,N} without nontrivial k-term AP of positive common difference. Let a_j=r_k(2^j)/2^j for j≥0. Translation preserves AP-freeness. Partitioning [1,2N] into two consecutive intervals of length N gives r_k(2N)≤2r_k(N); hence a_j is nonincreasing.

The following are equivalent at each fixed k:
(i) Every k-AP-free A⊂positive integers has convergent sum of reciprocals.
(ii) sum_{j≥0} a_j<∞.
Consequently Erdős #3 (every positive-integer set with divergent reciprocal sum has arbitrarily long APs) is equivalent to (ii) for every k≥3. Conversely this statement does not specify an asymptotic equivalent for r_k(N), so it does not close #142.

(i) from (ii): partition positive integers into [2^j,2^(j+1)−1], length2^j. Each block contains ≤r_k(2^j) points of A and each reciprocal ≤2^−j. Thus harmonic sum ≤sum a_j, converging.

Converse: take (ii) false. Since a_j nonincreasing, sum a_{2j}=∞ (if it were finite, pair odd terms with previous even terms). Let M_j=4^j and intervals I_j=[2M_j,3M_j−1], j≥0. Each has length M_j. For j≥1 previous intervals lie ≤3M_j/4−1. NO positive-step 3AP can cross between distinct intervals: for x<y<z with z in highest I_j, if y earlier then 2y≤2(3M_j/4−1)<2M_j≤z, contradict x+z=2y with x>0. If y in I_j but x earlier, the step z−y≤M_j−1 forces x=y−(z−y)≥M_j+1>3M_j/4−1, contradiction. Cases with j=0 have no earlier block. A k-term AP crossing intervals would contain some adjacent pair crossing, hence a consecutive 3-term AP crossing (valid for every k≥3), also impossible.

Choose in each I_j a translate of a maximal k-AP-free set of length M_j. Their union A is k-AP-free, since an AP cannot cross blocks. Its reciprocal sum ≥sum_j r_k(M_j)/(3M_j)=(1/3)sum_j a_{2j}=∞. This proves (i) false and establishes the equivalence. No independence, probabilistic choice or unproved scale-density premise needed; finite extremizers exist for each block.

## 2. Explicit finite harmonic comparison

Define H_k(N)=max over k-AP-free A⊂[1,N] of sum_{a∈A}1/a, finite attained maximum. Let L=floor log2 N and D_k(N)=sum_{j=0}^L a_j. Upper H_k(N)≤D_k(N) by dyadic partition as above (last block can be incomplete).

For N≥2 take greatest J≥0 with 3·4^J−1≤N. Include the translated extremizers in I_0,...,I_J. Then H_k(N)≥(1/3)sum_{j=0}^J a_{2j}. Since N+1<3·4^(J+1), N<12·4^J<2^(2J+4), so L≤2J+3. By monotonicity,
 D_k(N) ≤ 2 sum_{j=0}^{J+1} a_{2j} ≤4 sum_{j=0}^J a_{2j}.
The second inequality uses J≥0 and a_{2(J+1)}≤a_{2J}. Thus

  (1/12) D_k(N) ≤ H_k(N) ≤ D_k(N) for every N≥1,

where N=1 is immediate. These are uniform constants across k≥3, not sharp or claimed novel. For N=2,3 both immediate from the same J=0 construction (I_0={2}). This finite comparison gives an operational converse to the dyadic bound: divergence of extremal density mass means unbounded finite harmonic extremals and the explicit infinite separated construction shows a single k-free witness, not merely unrelated finite choices.

## 3. Exact summability through periodic D-flow

Use the earlier all-N scale comparison for fixed k≥3 in Dot-4c-DFlow-AllN-2026-12-25 (manifest 8f4705bc30f4f83e728e870052dca52906760366d29de374930e270d88be522a):
 β_k(D_N) ≤ r_k(N)/N ≤ (1+D_N/N) β_k(D_N),
 D_N=floor((N−1)/(k−1)).
Here β_k(D) is maximal periodic density avoiding k-APs of positive step≤D, equivalently the finite-word density limit. This is the established word-support interpretation and exact fixed-factor contrast, not a density-one approximation.

β_k(D) is nonincreasing in integer cutoff D. For N=2^j≥2k, N/[2(k−1)]≤D_N≤N because floor((N−1)/(k−1))≥(N−k)/(k−1)≥N/[2(k−1)]. Choose fixed integer L0=ceil(log2(2(k−1))). Then
 β_k(2^j) ≤ β_k(D_N) ≤ β_k(2^(j−L0))
for sufficiently large j. Also 1+D_N/N≤1+1/(k−1)≤3/2. Thus dyadic a_j summability equivalent to sum_j β_k(2^j)<∞ by shifted monotone comparison.

This is equivalent to sum_{D≥1} β_k(D)/D<∞: on each dyadic block D∈[2^j,2^(j+1)−1], the denominator and monotonicity give
 (1/2)β_k(2^(j+1)) ≤ sum_{D in block} β_k(D)/D ≤ β_k(2^j).
Equivalently the logarithmic integral of step-function β_k over [1,∞) is finite. Therefore #3 is exactly all-fixed-k summability of local periodic density over logarithmic scales. This is a meaningful unified bridge between #142 extremal question and #3, but one must actually control β_k(D) enough to sum it; local positivity or finite cutoff optimum does not imply summability. In particular C4c=0 or nonzero on its own does not decide the k=3 reciprocal threshold: r3 upper bound, not improved construction lower, is the direct sufficient direction.

## 4. Evidence boundary

The separated-interval and harmonic comparison proofs are elementary exact. D-flow join relies on previously pinned scale-comparison proof; general k word/AP support identity is as in companion, only k=3 canonical Mathlib Roth join separately proved there. No new asymptotic extremal bound is proved.
