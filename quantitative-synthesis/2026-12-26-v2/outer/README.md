# Family 159 quantitative source-to-theorem reconstruction (v2)

This version extends the separate elementary reciprocal-summability bridge by reconstructing the actual named upstream quantitative density route. The 16-page mathematical exposition gives a rigorous outer proof from separately identified deep source contracts, rather than assuming the density conclusion itself. The full exact upstream source proof has not yet been independently reconstructed or kernel-replayed; the source-specific hypotheses are explicit.

## Paper and evidence

- [Full quantitative synthesis (PDF)](Full-Quantitative-Synthesis.pdf) and [LaTeX](Full-Quantitative-Synthesis.tex).
- [Immutable source-contract locators](source-contracts.json) and [independent source replay](INDEPENDENT-SOURCE-REPLAY.json): 35 exact source objects, 112 named-declaration anchors; every Git SHA-1 blob and SHA-256 matched the pinned source.
- [PDF quality checks](PDF-QA.json): 16 rendered pages, zero out-of-bounds spans, overfull or underfull box warnings, zero embedded files.
- [Source provenance](SOURCE-PROVENANCE.json): exact original packet seal and public byte hashes. The companion does not contain or reissue the entire upstream Lean proof.

[Independent internal mathematical review](INDEPENDENT-REVIEW.md) passed the outer deductions after explicit scope corrections; this is not external peer review.

The proof establishes the mathematical outer adapters: absolute scored threshold transfer, affine slice composition and finite-coordinate reduction; scalar/positive-stage exponent assembly from named structural contracts; exact repeated gain amplification and resource exponents; explicit sufficient finite cutoffs; scored patch adapter; polynomial partition induction, finite-cell score preservation and exact layer budget; resource-controlled ordinary AP reset and log-log potential payment; terminal no-wrap transfer; all-length density inversion and explicit prefactor conditional on the inner inputs.

The unresolved independent inner reconstruction consists of productive CRT scored-window construction, zero-stage native scalar geometry, prepared positive passage and extraction, simultaneous nonlinear monomial recurrence, normalized triangular freezing, and source-specific ordered hypergraph removal. These are theorem claims in upstream source, not evidence that the upstream proof is false, and not new axioms inserted into Lean for this companion. A local source hash audit and mathematical reconstruction cannot substitute for a complete source kernel replay or official comparator verification.

The manuscript's stronger single-log quasipolynomial upper bound and named Lean double-log upper bound remain distinct. A reciprocal consequence, fixed-density termination, or an M03 specialization does not solve Erdős #142 or determine the exact extremal constants.

## Source archives and credit

- Primary upstream: OpenAI math, [exact source commit 3344da59](https://github.com/openai/math/tree/3344da59991ed94f9ba711217b29c1d760badfa6), Apache-2.0 source license.
- Independent [Family159 source reconstruction v1](https://github.com/0thernes/openai-family159-forensic-audit/tree/4adec77fc5d33d0d0878096796c709e1acd775a2/reconstruction/2026-12-26-v1) and [recurrence appendix v2](https://github.com/0thernes/openai-family159-forensic-audit/tree/24a64b5c92c023fa9109ae5e265098d3b870b1e7/reconstruction/2026-12-26-v2) preserve exact source-graph and scoped generic-reset results separately.
- Original independent [reciprocal-summability bridge release](https://github.com/0thernes/erdos-3-reciprocal-sums/tree/5f501ff6617bc4317d2870ebed52b79dec5cc902) remains preserved. This version adds a quantitative proof-chain exposition and does not retroactively certify the previously assumed density theorem.

The research was directed by Alexander S. Donahue; computational assistants contributed to proof reconstruction, drafting and internal review. No mathematical priority, peer-reviewed certification or external acceptance is claimed.

## Reproduce the source audit

Python 3.9+ and Git. Run the source check with assertions enabled and use a fresh output path. The local upstream Git object store must contain the pinned commit; no network access is needed by the script.

~~~sh
python -B replay-source-contracts.py --upstream /path/to/math --output ../quantitative-source-replay.json
python -B -O verify_quantitative_synthesis.py
~~~

The companion's TeX is original exposition; the PDF was built with Tectonic using cached resources and page checked. The proof-source reconstruction and actual upstream Lean build are separate. No raw upstream PDF or full Lean corpus is republished here.