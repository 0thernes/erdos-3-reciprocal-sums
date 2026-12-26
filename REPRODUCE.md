# Reproduction

Python 3.10+ suffices for exact finite controls and byte manifests:

    python scripts/verify.py

This does not rebuild Lean. Exact Lean toolchain: leanprover/lean4:v4.35.0-rc2; Mathlib and all nine dependency revisions are in lean/dependency-pins.json. An existing pinned Lake project with compiled Mathlib dependencies is required. Windows and Linux/macOS:

    python scripts/replay_lean.py /absolute/path/to/pinned/mathlib/project --fresh

The fresh check is resource intensive. It compiles Bridge, LogDecay and Progression into a temporary directory, then checks Progression recursively. Dependency source revisions and tracked working-tree cleanliness are checked first. The prior local replay took 262.5121066 seconds; this is historical evidence, not an asserted universal runtime or a fresh rebuild of the upstream OpenAI theorem.

Build the manuscript separately from its TeX source with a standard AMS-LaTeX installation (e.g. tectonic paper/reciprocal-density.tex). The included PDF and original receipt manifests are byte-bound. Rebuilding PDF may change metadata and therefore its hash.

The source adapter's portable mathematical subset is verified by the root script and can be run separately with `python -B source-adapter/2026-12-26-v1/verify.py`. It checks exact bytes and finite arithmetic only. The `SourceAdapter.lean.draft` is deliberately uncompiled and outside the official Lean module directory.

## Quantitative harmonic-tail development
Run `python -B quantitative-harmonic-tail/2026-12-26-v1/verify.py` for both portable exact arithmetic replays and byte-manifest verification. The root check now includes it. This is a reviewed written conditional transfer; no source checkout, network or Lean compilation occurs here.
