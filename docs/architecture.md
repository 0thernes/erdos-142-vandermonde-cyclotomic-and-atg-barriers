# Architecture (`docs/architecture.md`)

```mermaid
flowchart LR
    W["witness_vandermonde_atg.json"] --> V1["verify.py (Stdlib Fraction)"]
    W --> V2["verify_independent.py (Zero Shared Code)"]
    W --> F["paper/make_figures.py -> 300-DPI PNGs"]
    F --> T["paper/main.tex -> dist/*.pdf + arxiv_submission.tar.gz"]
    L["lean/VandermondeATG/*.lean (Zero Mathlib, Lean 4.35.0)"] --> PC["PalomarChallenge -> PalomarSolution"]
    PC --> K1["CI: lake build + VerifyAxioms -DwarningAsError=true"]
    PC --> K2["Local 6-Kernel Suite: leanchecker / paranoid / con-leche / con-ron / nanoda_bin"]
```

- **Verification Core:** Dual zero-float pure-stdlib Python `Fraction` verifiers (`verify.py`, `verify_independent.py`) plus `tests/test_suite.py` (pytest + hypothesis property checks).
- **Formalization Core:** Standalone zero-Mathlib Lean 4.35.0 library (`VandermondeATG/ExactQ.lean`, `VandermondeCyclotomic.lean`, `MultiplierPeeling.lean`, `Tier6Bounds.lean`, `ATGSpectralBarriers.lean`) feeding `Challenge.lean`/`Solution.lean` and `PalomarChallenge.lean`/`PalomarSolution.lean`.
- **Publication Pipeline:** `paper/make_figures.py` reads exact Tier-6 values dynamically from `witness_vandermonde_atg.json`; `paper/main.tex` compiles cleanly with Tectonic into `dist/`.
