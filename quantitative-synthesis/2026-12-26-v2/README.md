# Quantitative source-to-theorem companion, v2

The original independent reciprocal-density bridge remains at exact revision [5f501ff](https://github.com/0thernes/erdos-3-reciprocal-sums/tree/5f501ff6617bc4317d2870ebed52b79dec5cc902). This additive companion contains two separately sealed and internally reviewed mathematical expositions:

- [Outer synthesis (16 pages)](outer/Full-Quantitative-Synthesis.pdf), [TeX](outer/Full-Quantitative-Synthesis.tex), [scope and source ledgers](outer/README.md). It derives the actual named double-log density scale from explicit deep source contracts, including gain amplification, resource budgeting, partition/reset, fixed-density terminal and all-length inversion.
- [Inner passage and degree-return synthesis (5 pages)](inner/Inner-Passage-Companion.pdf), [TeX](inner/Inner-Passage-Companion.tex), [review and source ledgers](inner/README.md). It reconstructs the prepared successor, backward return-budget recursion and marked quotient compatibility, and delineates remaining primitive contracts.

The reviewed outer PDF incorporates the three editorial scope corrections in the inner review. The inner packet is preserved byte-for-byte, and its original source-replay receipt refers to the earlier sealed outer draft, not the newly edited PDF. The two companion manifests and the root checksum manifest preserve this distinction.

**Evidence boundary.** These are independent mathematical reconstructions of named parts of the exact upstream proof, not a complete independent derivation of the deep source contracts or a new kernel replay of the upstream theorem. Remaining contracts include productive CRT windows and absolute scored conversion, scalar zero-layer geometry, native inverse/cube and primitive marked-front terminal, simultaneous nonlinear monomial recurrence, normalized triangular freezing, and source-specific ordered removal. Established hypergraph removal provides the external fixed-density terminal, not an independent replay of the upstream ordered proof. The original eleven-endpoint conditional Lean proof remains separate. No claim of a stronger single-log theorem, an Erdős #142 solution, or a new priority is made.

Exact upstream source: [OpenAI math 3344da59](https://github.com/openai/math/tree/3344da59991ed94f9ba711217b29c1d760badfa6) (Apache-2.0), with separately published [source map and reconstruction](https://github.com/0thernes/openai-family159-forensic-audit/tree/4adec77fc5d33d0d0878096796c709e1acd775a2/reconstruction/2026-12-26-v1) and [recurrence appendix](https://github.com/0thernes/openai-family159-forensic-audit/tree/24a64b5c92c023fa9109ae5e265098d3b870b1e7/reconstruction/2026-12-26-v2).

## Offline evidence checks

From this directory (Python 3.9+):

~~~sh
python -B -O outer/verify_quantitative_synthesis.py
python -B inner/verify-companion.py
python -B inner/verify-outer-math.py
~~~

Optional actual source ledger replay needs a local OpenAI math Git object store containing the exact pin:

~~~sh
python -B inner/verify-companion.py --upstream /path/to/math
python -B outer/replay-source-contracts.py --upstream /path/to/math --output /tmp/quantitative-source-replay.json
~~~

These checks validate finite receipts, hashes and source anchors. They are not Lean proof checks or external peer review.
