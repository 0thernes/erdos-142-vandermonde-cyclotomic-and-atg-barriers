# Frequently Asked Questions (`docs/faq.md`)

**Q1. Does this paper solve Erdős Problem #142 (the \$10,000 prize conjecture)?**  
No. Erdős Problem #142 remains **OPEN worldwide**. This preprint establishes new explicit lower-bound constants ($33 \le k \le 64$), repeated-root Vandermonde-cyclotomic lifting machinery, and spectral/Nullstellensatz barriers clarifying why Euclidean ATG methods face strict obstructions at $k \ge 4$.

**Q2. Does $C_k = O(k^{2/5}(\log k)^2)$ beat `ZachL111`'s `rankin-constants` asymptotically?**  
No. `ZachL111`'s unrefereed `rankin-constants` claim ($c_k \le C(\log k)^A$, via Voutier's theorem and random colorings, non-explicit and unformalized), if valid, is asymptotically stronger than $O(k^{2/5}(\log k)^2)$. Our Vandermonde–Hadamard tower provides an independent, elementary, fully explicit constructive proof beating O'Bryant's $O(k^{1/2}\log k)$ with exact finite-degree Lean certificates.

**Q3. Are all 189,847 $\Delta^{33}$ rays expanded inside Lean 4?**  
No. As documented in `CLAIMS.md` and `LIMITATIONS.md`, exact $\Delta^{33}$ ray distinctness for $k \in \{37,38,39,40\}$ is certified independently by `verify.py` (closed-form alternating binomials) and `verify_independent.py` (33-fold iterative differencing), while the Tier-6 rational formula bounds and `gamma` arithmetic are kernel-checked in Lean 4.35.0 with zero axioms (`[]`).

**Q4. Which checkers verified the Lean 4 proofs?**  
GitHub Actions CI compiles `lake build`, runs `VerifyAxioms.lean -DwarningAsError=true`, scans for forbidden tokens, runs both Python verifiers and `pytest`, and checks `CHECKSUMS.sha256`. Locally, the frozen Lean suite also passed `leanchecker --fresh`, `leanchecker-paranoid --fresh`, `con-leche`, `con-ron`, Rust `nanoda_bin` (2,382 declarations), and a live `sorry`-tamper rejection test (`lean/MULTI_KERNEL_AUDIT.json`). `lean4lean` was skipped due to upstream Lean 4.35 `module` header incompatibility.
