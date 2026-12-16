# Roadmap

- **v1.0.1 (2026-12-16):** Corrected two prose typos in Table 2 of `paper/main.tex` and `README.md` (`k=45`: `19.429800`, `k=49`: `18.286901`, `-46.12%`) to match the Lean 4.35.0 kernel (`Tier6Bounds.lean`) and `witness_vandermonde_atg.json` verbatim.
- **v1.0.0 (2026-12-16):** Initial release — all 6 pillars proved, dual zero-float Python verifiers (`12/12` controls), zero-Mathlib Lean 4.35.0 formalization passing 6 ABI-compatible kernels + live `sorry`-tamper rejection, 10-page 0-warning AMS-LaTeX preprint, and clean-room arXiv tarball.
- **v1.1.0 (Planned):**
  - Push Tier-6 ($33 \le k \le 64$) further using prime $p=5$ slicing at $D=16$ and extended $\Delta^{33}$ ray enumeration at $k \ge 41$.
  - Extend one-polynomial non-unimodular peeling into Tier-7 ($65 \le k \le 128$, $D=32$).
  - Archive Zenodo DOI, Software Heritage SWHID, and register in `0thernes-research-archive` + Palomar Registry.
  - Re-run `lean4lean` once upstream adds Lean 4.35 `module` header support.
