# Independent Family 159 reciprocal-sum bridge

26 December 2026 UTC. Original mathematical companion proof and Lean implementation, not an upstream rebuild or novelty claim. We use only standard Mathlib real analysis and finite sums. The stronger or weaker density bounds themselves are **not** proved here.

## Motivation, primary source pins and scope

Erdős Problem #3 concerns divergent reciprocal sums and arbitrarily long nonconstant arithmetic progressions. OpenAI Family 159 is the source context:
- [OpenAI math 3344da59991ed94f9ba711217b29c1d760badfa6](https://github.com/openai/math/tree/3344da59991ed94f9ba711217b29c1d760badfa6/lean/OAI/Combinatorics/Progressions).
- [OpenAI math adc7f1241b42e322a6451854ab7e4b4c146bf78a](https://github.com/openai/math/tree/adc7f1241b42e322a6451854ab7e4b4c146bf78a/lean/OAI/Combinatorics/Progressions).
- The earlier independent research audit distinguished the summary rate exp(-c(log N)^epsilon) from the named formal density-rate expression exp(-c(log log N)^(1+eta)). The selected comparator target is the reciprocal-sum theorem, not the stronger quantitative estimate.

This packet independently formalizes the already elementary implication from the double-logarithmic rate to the reciprocal-sum theorem. No upstream Lean code is imported, copied or executed. No new result about exact growth of r_k, proof of the density estimate, Erdős #142, 4c, or priority is asserted.

## Proof

Let A be a natural-number set, with 0 not in A for the progression-free application. Write w(n)=1/n for n in A and zero otherwise (Lean inverse at zero is defined as zero). Let M(N)=|A∩[0,N)|. On each dyadic block [2^j,2^(j+1)), every weight is at most 2^-j, so its sum is at most M(2^(j+1))/2^j. The finite partial sums at powers of two are bounded by the corresponding partial sums of normalized counts, and every finite prefix lies in one such dyadic prefix. Thus summability of normalized counts implies that of w.

If eventually M(N)≤ C N exp(-c(log log N)^(1+eta)) with C≥0, c>0, eta>0, then for t=(j+1)log 2 tending to infinity, x=log t also tends to infinity and c x^eta≥2 eventually. Consequently exp(-c x^(1+eta))≤ t^-2. The sum of (j+1)^-2 converges. Finite initial exceptions do not matter; normalized counts are summably dominated by twice the density bound.

Suppose for fixed k every k-AP-free subset S of [1,N] obeys this bound for all sufficiently large N. Every finite prefix of a k-AP-free A with 0 excluded is such an S. The reciprocal indicator sum is therefore finite, and the exact subtype equivalence identifies this with summability of the actual reciprocals indexed by A. By contraposition, any A with divergent reciprocal sum contains x+i*d for all i<k with d>0. If the density assumption is available for each k, apply this for each k to obtain arbitrary progression lengths.

## Named declarations

- Bridge.lean: reciprocal, count; reciprocal_nonneg; block_bound; sum_dyadic_bound; summable_of_dyadic_count.
- LogDecay.lean: eventually_loglog_decay; summable_loglog_density; summable_of_loglog_count.
- Progression.lean: APFree; APFree.mono; reciprocal_of_progression_free_bound; reciprocal_subtype_iff; subtype_reciprocal; contains_progression_of_divergence.

The printed axiom reports cover the 11 named proof endpoints (except trivial reciprocal_nonneg, used transitively). APFree.mono is axiom-free; all other audited endpoints use only propext, Classical.choice, Quot.sound. All three files compile without warnings or errors. No source placeholders or native_decide. The recursive pinned leanchecker --fresh Progression completed with EXIT0 in 262.5121066 seconds, stdout/stderr empty. This is an actual fresh kernel check of our independently derived source and its transitive dependencies, not an OpenAI upstream replay.

## Reproduce

Lean 4.35.0-rc2, compiler commit 11acb17ec6b07a8f9e9173e6845197929540936b. Mathlib commit 065356127b1dc0016f66b7283ce0ce2c4055aa55. On Windows use a Mathlib project with that exact pin and prebuilt cache. Run the included replay.ps1 with -MathlibProject path. Add -Fresh to invoke the pinned leanchecker recursively from Progression. The module imports Bridge and LogDecay transitively, and their Mathlib dependencies. This is distinct from verifying OpenAI's upstream tree.
