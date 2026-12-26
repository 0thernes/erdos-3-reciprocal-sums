# Independent internal mathematical review

A parallel internal research agent reviewed the outer synthesis: gain/resource budgets, sufficient parameter thresholds, exact ceiling reset, descent and explicit all-N prefactor, partition/layer reset, and the cyclic count and removal bridge. The review found no material error in these outer deductions. Three precision corrections were requested and applied to the public-candidate TeX before rebuilding the PDF:

1. Amplification parameter p is explicitly at least max(2,n0), as required to apply the relative rule to the native dimension.
2. The partition side N and auxiliary scale H are positive integers, as in the source.
3. The hypergraph removal edge deletion allowance is normalized on K|G| total vertices, taking epsilon < theta/K^(K−1), and simplex density is rescaled by K^K plus any fixed labeling factor.

Exact matching source anchors reviewed: PreparedLayerFreezing.lean:264, NormalizedLayerScoreStep.lean:68, PolynomialCoordinatePartition.lean:884,1004,1030, RelativeSourceDensityParameter.lean:283. The reset budget constant and terminal N0 formula match source.

The repaired manuscript is a conditional outer proof from explicit deep source contracts. This internal AI mathematical review is not external peer review and does not independently certify the complete inner source proofs, an actual full upstream kernel replay, or the stronger single-log manuscript rate. No new Lean compilation was invoked for this v2 companion.