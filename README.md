# Erdős Problem #3: reciprocal sums and progression-free density

**Status:** independently reconstructed conditional transfer, not a new proof of Erdős Problem #3. The upstream OpenAI Family 159 result is separate; this repository neither reissues its proof nor claims its priority. No new density estimate is established here.

For fixed $k\ge3$, let $r_k(N)$ be the largest size of a $k$-term-progression-free subset of $[1,N]$. The paper proves the classical equivalence between convergence of all $k$-AP-free reciprocal sums and summability of the dyadic densities $r_k(2^j)/2^j$, supplies explicit finite harmonic comparison constants, and gives a local-periodic density (D-flow) reformulation. The analytic density premise is not derived.

## Evidence

- [Paper (PDF)](paper/reciprocal-density.pdf) and [LaTeX](paper/reciprocal-density.tex): elementary two-way summability proof, finite comparison, periodic all-scale transfer, and explicit connection to the conditional progression theorem.
- [Lean source and sealed build/fresh evidence](lean/README.md): independently authored three-module implication from an **assumed** logarithmically summable density estimate; eleven audited named endpoints, standard axioms only, fresh recursive kernel replay at exact Lean/Mathlib pins. This is an existing receipt copied byte-for-byte, not a new repository CI result.
- [Finite controls](evidence/harmonic/README.md): exact rational tests of finite extremal and harmonic comparisons, separated intervals, and D-flow cutoffs.
- [Reproduction](REPRODUCE.md): portable source/manifest checks and exact Lean replay.
- [Sources and scopes](SOURCES.md): primary antecedents and related problems.

The implication proved in Lean is: if, for every sufficiently large $N$, each $k$-AP-free $S\subset[1,N]$ satisfies

$$
|S|\le C N\exp[-c(\log\log N)^{1+\eta}],\qquad C\ge0,\ c,\eta>0,
$$

then any positive-integer set with divergent reciprocal sum contains a proper $k$-term progression. The full density-bound theorem is a separate dependency and has not been independently reproduced here.

The known reciprocal-sum equivalence is attributed to Green–Tao's citation of Tao–Vu Exercise 10.0.6. Erdős #142 and Tao 4c concern finer asymptotics of $r_3(N)$; M03 (upper bounds on $r_4$) and the general fixed-$k$ density estimates are distinct. A lower bound construction for $r_3$, or even an isolated improving decimal coefficient, does not prove reciprocal convergence. OpenAI release item 160 concerns van der Waerden numbers and is not Erdős #160.

## Additive quantitative synthesis (v2)

The [reviewed source-to-theorem companion](quantitative-synthesis/2026-12-26-v2/README.md) includes an outer 16-page mathematical exposition and a linked 5-page inner-passage appendix, exact dependency locators and separate source-hash replays. It derives the density theorem scale from explicit deep upstream contracts and proves independent outer and inner adapters. It does not establish those deep contracts independently, reproduce the complete source kernel proof or change the status of the original conditional Lean transfer.

## Academic companion (v3)

The [academic edition](quantitative-synthesis/2026-12-26-v3/README.md) provides the revised publication metadata, formal verification architecture, full source-to-theorem mathematical exposition, exact theorem/proof/disproof ledger, literal original Lean statement signatures, and errata. Earlier versions remain unmodified. This is a scoped reconstruction, not a new complete independent density proof.

## Contribution and citation

Alexander Stephen Donahue, Independent Researcher, Spokane, Washington ([ORCID 0009-0006-8168-9648](https://orcid.org/0009-0006-8168-9648)) directed this research. AI assistants (ChatGPT/Dot collaborative research agents) contributed to proof reconstruction, drafting, Lean implementations, independent internal checks and repository preparation under human direction. Primary-source antecedents are credited explicitly; internal machine and AI review do not constitute external peer review, endorsement or a mathematical priority claim. Cite an exact Git revision using [CITATION.cff](CITATION.cff). The [Zenodo metadata](.zenodo.json) is prepared for the enabled GitHub integration; no DOI or deposit is asserted until confirmed by Zenodo. Original repository materials are distributed under [Apache-2.0](LICENSE); third-party material retains its original license and attribution, as described in [NOTICE.md](NOTICE.md). Earlier frozen research receipts remain unchanged.

This is a research evidence package, not peer-reviewed certification or a new mathematical priority claim.

## Related Family159 conditional-contract development

The pinned [stronger quantitative contract development](https://github.com/0thernes/openai-family159-forensic-audit/blob/c67d2e42a5e994d45d239a563b10c5d1bc0e5f2a/reconstruction/stronger-contract-development/README.md) and [reviewed general step-drop square uniformity addendum](https://github.com/0thernes/openai-family159-forensic-audit/blob/c67d2e42a5e994d45d239a563b10c5d1bc0e5f2a/reconstruction/general-stepdrop-square-development/README.md) clarify exact source-specific analytic premises and provide independent proof arguments for elementary Bohr regularity, rational-quotient metric estimates, explicit Fourier removal and scalar step-drop, and the conditional nonabelian square/lattice and resource interfaces. These are source-linked development results under their stated hypotheses. They do not establish every jointly uniform source-specific premise, produce a new complete single-log density theorem or independently certify the external theorem in Lean. The conditional reciprocal-sum implication in this repository retains exactly its original statement and scope. The Family159 comparator concerns the reciprocal-sum result, not the stronger manuscript rate.

## Source-to-independent density adapter (reviewed development)

The [new adapter](source-adapter/2026-12-26-v1/README.md) gives the exact mathematical conversion from upstream's named double-log density statement to the previously independently verified conditional reciprocal-sum theorem, including positive-step properness, removal of zero, finite threshold, subtype sum, and small k. The conditional stronger single-log envelope implies the named double-log envelope, not conversely. The separate Lean draft is uncompiled and excluded from the official Lean build; no new density theorem or fresh joined kernel proof is claimed.

Current [Family159 development](https://github.com/0thernes/openai-family159-forensic-audit/tree/baa9d9e4880aac92863898dd7d166e439099b25a) remains conditional on its source-specific contracts. The [upstream replay retry](https://github.com/0thernes/openai-family159-forensic-audit/actions/runs/51905571994) was pending at the 26 December 2026 checkpoint. Prior source links and sealed evidence above remain unchanged.

## Reviewed quantitative harmonic-tail and finite packing companion

The [academic proof and independent exact controls](quantitative-harmonic-tail/2026-12-26-v1/README.md) derive symbolic explicit reciprocal tail B(M), a tolerance cutoff, asymptotic equivalence of its continuous/discrete envelope (not extremizers), finite detection of progressions whose positive step is divisible by q with no net q factor, and a lower bound on every maximal vertex-disjoint such progression packing. They use the named pinned double-log density theorem as a hypothesis; its positive constants C,c,eta remain existential. No new density bound, independently replayed upstream proof, new joined Lean result, or numeric constants claimed. Earlier proof editions and conditional Lean receipt are unchanged.
