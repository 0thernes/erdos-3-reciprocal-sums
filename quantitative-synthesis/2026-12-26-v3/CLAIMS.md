# Exact theorem, lemma, disproof and proof-status ledger

The independent Lean endpoints below are literal source statements at the immutable original release; complete code remains in the repository, not just statements. Historical fresh check Scope: conditional reciprocal bridge only.

## Bridge.lean:17 - reciprocal_nonneg

Status: compiled and used transitively; no separate axiom print. [Complete Lean code](../../lean/Bridge.lean#L17).

~~~lean
theorem reciprocal_nonneg (A : Set ℕ) (n : ℕ) : 0 ≤ reciprocal A n
~~~

## Bridge.lean:22 - block_bound

Status: standard axioms only; original fresh recursive check. [Complete Lean code](../../lean/Bridge.lean#L22).

~~~lean
theorem block_bound (A : Set ℕ) (j : ℕ) :
    ∑ n ∈ Finset.Ico (2^j) (2^(j+1)), reciprocal A n ≤ count A (2^(j+1)) / (2:ℝ)^j
~~~

## Bridge.lean:43 - sum_dyadic_bound

Status: standard axioms only; original fresh recursive check. [Complete Lean code](../../lean/Bridge.lean#L43).

~~~lean
theorem sum_dyadic_bound (A : Set ℕ) (j : ℕ) :
    ∑ n ∈ Finset.range (2^j), reciprocal A n ≤
      ∑ k ∈ Finset.range j, count A (2^(k+1)) / (2:ℝ)^k
~~~

## Bridge.lean:53 - summable_of_dyadic_count

Status: standard axioms only; original fresh recursive check. [Complete Lean code](../../lean/Bridge.lean#L53).

~~~lean
theorem summable_of_dyadic_count (A : Set ℕ)
    (h : Summable (fun j : ℕ => count A (2^(j+1)) / (2:ℝ)^j)) :
    Summable (reciprocal A)
~~~

## LogDecay.lean:6 - eventually_loglog_decay

Status: standard axioms only; original fresh recursive check. [Complete Lean code](../../lean/LogDecay.lean#L6).

~~~lean
theorem eventually_loglog_decay (c eta : ℝ) (hc : 0 < c) (he : 0 < eta) :
    ∀ᶠ j : ℕ in atTop,
      Real.exp (-c * (Real.log (((j:ℝ)+1) * Real.log 2)) ^ (1+eta)) ≤
        (((j:ℝ)+1) * Real.log 2) ^ (-2:ℝ)
~~~

## LogDecay.lean:27 - summable_loglog_density

Status: standard axioms only; original fresh recursive check. [Complete Lean code](../../lean/LogDecay.lean#L27).

~~~lean
theorem summable_loglog_density (c eta : ℝ) (hc : 0 < c) (he : 0 < eta) :
    Summable (fun j : ℕ => Real.exp (-c * (Real.log (((j:ℝ)+1) * Real.log 2)) ^ (1+eta)))
~~~

## LogDecay.lean:41 - summable_of_loglog_count

Status: standard axioms only; original fresh recursive check. [Complete Lean code](../../lean/LogDecay.lean#L41).

~~~lean
theorem summable_of_loglog_count (A : Set ℕ) (C c eta : ℝ) (_hC : 0 ≤ C)
    (hc : 0 < c) (he : 0 < eta)
    (h : ∀ᶠ N : ℕ in atTop,
      count A N ≤ C * (N:ℝ) * Real.exp (-c*(Real.log (Real.log (N:ℝ)))^(1+eta))) :
    Summable (reciprocal A)
~~~

## Progression.lean:8 - APFree.mono

Status: axiom-free; original fresh recursive check. [Complete Lean code](../../lean/Progression.lean#L8).

~~~lean
theorem APFree.mono {A B : Set ℕ} {k : ℕ} (h : APFree B k) (hAB : A ⊆ B) :
    APFree A k
~~~

## Progression.lean:13 - reciprocal_of_progression_free_bound

Status: standard axioms only; original fresh recursive check. [Complete Lean code](../../lean/Progression.lean#L13).

~~~lean
theorem reciprocal_of_progression_free_bound
    (A : Set ℕ) (k : ℕ) (hA : APFree A k) (h0 : 0 ∉ A)
    (C c eta : ℝ) (hC : 0 ≤ C) (hc : 0 < c) (he : 0 < eta)
    (density_bound : ∀ᶠ N : ℕ in atTop, ∀ S : Finset ℕ,
      S ⊆ Finset.Icc 1 N → APFree (↑S : Set ℕ) k →
        (S.card:ℝ) ≤ C*(N:ℝ)*Real.exp (-c*(Real.log (Real.log (N:ℝ)))^(1+eta))) :
    Summable (reciprocal A)
~~~

## Progression.lean:37 - reciprocal_subtype_iff

Status: standard axioms only; original fresh recursive check. [Complete Lean code](../../lean/Progression.lean#L37).

~~~lean
theorem reciprocal_subtype_iff (A : Set ℕ) :
    Summable (reciprocal A) ↔ Summable (fun n : A => ((n.val:ℕ):ℝ)⁻¹)
~~~

## Progression.lean:46 - subtype_reciprocal

Status: standard axioms only; original fresh recursive check. [Complete Lean code](../../lean/Progression.lean#L46).

~~~lean
theorem subtype_reciprocal (A : Set ℕ) (h : Summable (reciprocal A)) :
    Summable (fun n : A => ((n.val:ℕ):ℝ)⁻¹)
~~~

## Progression.lean:53 - contains_progression_of_divergence

Status: standard axioms only; original fresh recursive check. [Complete Lean code](../../lean/Progression.lean#L53).

~~~lean
theorem contains_progression_of_divergence
    (A : Set ℕ) (k : ℕ) (h0 : 0 ∉ A)
    (C c eta : ℝ) (hC : 0 ≤ C) (hc : 0 < c) (he : 0 < eta)
    (density_bound : ∀ᶠ N : ℕ in atTop, ∀ S : Finset ℕ,
      S ⊆ Finset.Icc 1 N → APFree (↑S : Set ℕ) k →
        (S.card:ℝ) ≤ C*(N:ℝ)*Real.exp (-c*(Real.log (Real.log (N:ℝ)))^(1+eta)))
    (hdiv : ¬ Summable (fun n : A => ((n.val:ℕ):ℝ)⁻¹)) :
    ∃ x d : ℕ, 0 < d ∧ ∀ i : ℕ, i < k → x+i*d ∈ A
~~~

## Analytic proof and disproof ledger

The following results are mathematical proofs with the proof locators below, not additional kernel-checked declarations. The proof dependencies are exact and no unattached Lean declaration is represented as complete. The original bridge paper is [here](../../paper/reciprocal-density.pdf); the revised [quantitative paper](Academic-Quantitative-Synthesis.pdf) reproduces the reviewed outer proof, and the [inner appendix](../2026-12-26-v2/inner/Inner-Passage-Companion.pdf) remains exact.

| ID | Exact statement or interface | Status and proof/dependency |
|---|---|---|
| E3-01 | For fixed integer k>=3, every k-AP-free positive subset has finite reciprocal sum iff sum_j r_k(2^j)/2^j converges. | Classical equivalence; mathematical proof, original paper §1, Green–Tao citing Tao–Vu. The separated-interval converse is not a Lean endpoint here. |
| E3-02 | With S_k(N)=sum_{0<=j<=floor(log2 N)} r_k(2^j)/2^j and H_k(N) maximal reciprocal mass of a k-AP-free subset of [1,N], S_k(N)/12<=H_k(N)<=S_k(N) for N>=1. | Proved mathematically, original paper §2. Exact finite controls are separate, not universal Lean proof. |
| E3-03 | D_N=floor((N-1)/(k-1)), periodic density beta_k(D), then beta_k(D_N)<=r_k(N)/N<=(1+D_N/N)beta_k(D_N); reciprocal property iff sum_{D>=1} beta_k(D)/D converges. | Proved mathematically, original paper §3. Uses period averaging and empty gaps of length D_N; no all-D bound claimed. |
| E3-04 | Slice conclusions S(N,f,lambda,D,u) are monotone in rank/cost, preserve lowered nonnegative threshold, and compose additive costs u+v under positive-step affine pullback. | Proved outer transport lemma in academic paper, preliminaries; rank/patch hypotheses explicit. |
| E3-05 | Relative power induction uses uniform seed, zero stage, and prepared successor, with selection exists required,precision forall prep>=2 exists pass>=2; E_+=max(max(cost,req)+1,max(cost,pass)+1). | Outer quantifier and cost composition proved conditional on actual scalar/base and prepared passage; see academic formal proof section and inner appendix §2–3. |
| E3-06 | Under the native seed and relative rule, H_{j+1}=kappa H_j^2, H_j=kappa^-1(kappa H0)^(2^j), X_{j+1}=(2+X_j)^(E+1), D_j=(s+1)^j floor((p+2)^C). Low-density branch H_{j+1}^2 a<=1 supplies valid two-call thresholds. | Exact outer amplification recurrence, p>=max(2,n0); academic amplification lemmas. Source productive CRT seed and relative rule still hypotheses. |
| E3-07 | Set j=floor(log p/(4 log(E+1))), nu=log2/(4 log(E+1)), beta=1-nu/2. For explicit finite T_* in paper, log gain >= c_d p^nu; log-log loss paid by beta c_d p^(nu/2), and p'<=p-c_d p^nu. | Proved outer inequalities and thresholds; see academic finite budgets/descent. Numeric universal inner constants not extracted. |
| E3-08 | If primitive polynomial reset holds for C_R(d+1)(L+1)<=sigma T and T^[P(d+1)^(2s^2)]<=M, the explicit log-log room bound in paper permits T=ceil(exp(log N/(4Q))), Q=P(d+1)^(2s^2); cost <= log(4P)+2s^2 log(d+1). | Proved conditional wrapper, not arbitrary recurrence improvement; academic exact reset lemma. |
| E3-09 | Degree-h partition of [0,N) into <=2^h N/H cells with coordinate errors <=h/H under stated simultaneous recurrence; degree induction exponent and finite-cell score preservation; C_R=2(K_s+2^(s+1)s+24s+8s2^s+2^(2s+3)+1), P=(2p_s)^s. | Detailed proof given simultaneous nonlinear recurrence and normalized freezing. Positive integer N,H only. Academic polynomial reset section. |
| E3-10 | For fixed k>=3 and theta>0, standard hypergraph removal gives positive uniform cyclic AP count c(k,theta/4); N>=ceil(1/c)+1 implies every [0,N) subset of density>=theta contains proper k-AP. | Proved counting/no-wrap transfer using established removal as a theorem, not independent source ordered-removal proof. Normalize deletion on total K|G| vertices with epsilon<theta/K^(K-1); simplex normalization factor K^K. |
| E3-11 | Under the exact source structural contracts, gamma=1/beta, c*=2^-gamma, C*=max(e^2,exp(c*(2 C0)^gamma)); r_k(N)<=C* N exp(-c*(log log N)^gamma) for N>=3 with C0 defined in paper. | Conditional main mathematical theorem, full outer inversion and descent proof. Not a standalone unconditional density theorem. |
| E3-12 | Any double-log bound with eta>0 implies for each fixed B>0 an all-N bound C_B N/(log N)^B, including k=4. | Elementary consequence conditional on density premise, academic reciprocal section. No all-N integer 4-AP density theorem newly independently discharged. |
| E3-13 | Nondecreasing forward seeds b_0<=...<=b_(2n), base return b_(2n), and each actual compatible successor q maps to 3q+2 imply output R_n=3^n(b_(2n)+1)-1. | Proved abstract backward recurrence, inner appendix §4; actual geometric successor and profile are independent obligations. |
| E3-14 | Filtered Lie map phi(L)->Y with phi(F_i)=H_i for all i, ideal I contained in ker phi; induced quotient map sends pi(F_i) onto H_i. Identity auxiliary factors preserve layer equality. | Proved abstract quotient compatibility, inner appendix §5; no quantitative pivot existence claim. |
| E3-D1 | Identity map on Q^2 does not descend through ideal Q e_1. | Explicit counterexample disproves quotient descent without ideal containment in kernel. Inner appendix §5. |
| E3-D2 | Identity with source second filtration layer 0 and target second layer Q e_2 is globally surjective but not surjective on that layer. | Explicit counterexample disproves global surjectivity as sufficient for layerwise surjectivity. Inner appendix §5. |
| E3-D3 | Arbitrary independent-linear scored reset has an obstruction to uniformly near-full power-length reset; the exact finite linear matching family has scale N^(1/(d+1)) in its specified class. | Scoped disproof in separately published [recurrence appendix](https://github.com/0thernes/openai-family159-forensic-audit/tree/24a64b5c92c023fa9109ae5e265098d3b870b1e7/reconstruction/2026-12-26-v2); no AP-free-specialized or manuscript-wide disproof. |

## Pinned source theorem and remaining contracts

The actual named upstream theorem is OAI.Erdos3.manuscriptQuantitativeDensityTheorem, Results/Conclusions.lean:35 at commit 3344da59991ed94f9ba711217b29c1d760badfa6. Model.lean:31 defines QuantitativeDensityBound, :37 the universal quantitative theorem, :40 the reciprocal theorem. The rate is double-log, not the separate manuscript's single-log rate. Source-located claims are **not** independently certified merely by presence of code or source-anchor replay. Exact 35 source members and 112 anchors: [outer ledger](../2026-12-26-v2/outer/source-contracts.json). Exact 24 source members/40 anchors/47 named calls and 8 degree ledger entries/16 anchors, with overlap possible: [inner evidence](../2026-12-26-v2/inner/inner-evidence).

- Native productive CRT window and scored conversion: open independent analytic reconstruction.
- Zero-stage native scalar model and late prime/common-side geometry: open independent analytic reconstruction.
- Positive prepared actual native inverse/cube detector, primitive marked-front terminal and extraction: source-located, elementary return lemmas proved, deep contracts remain.
- Simultaneous nonlinear monomial recurrence with quantitative exponent and normalized triangular freezing: open independent analytic reconstruction.
- Ordered source-specific hypergraph removal implementation: upstream dependency, not independently reconstructed; established removal yields the external fixed-density mathematical transfer.
- Stronger retained triangular geometry from the manuscript: independently unverified; generic reset counterexamples do not refute it.

No new Lean implementation of these outer or inner paper-only theorems is claimed. The full complete independent Lean source for the twelve declarations actually present is linked above. The published source map and earlier fresh kernel receipt are distinct evidence objects.
