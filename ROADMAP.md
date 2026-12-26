# Roadmap

- **v1.0.3 (2026-12-26):** Formal release packaging the 20 December 2026 refinements (explicit repeated-root floor vs neighbor Lean proofs, integer Tier-6 ceilings, 42-report `audit_lean.py`, strict Linux `ruff`/`mypy`, full 83-file `CHECKSUMS.sha256`), fresh 6-kernel Lean 4.35.0 replay (`MULTI_KERNEL_AUDIT.json`), and Zenodo DOI deposit readiness.
- **v1.0.2 (2026-12-16):** Full Build Standard v1.2.0 hardening (`repo.yaml`, `AGENTS.md`/`CLAUDE.md`/`GEMINI.md`/`llms.txt`/`llms-full.txt`, `justfile`, `.editorconfig`, `docs/` architecture/ADRs/operations/threat-model/run-log/reviews/FAQ/glossary, `tests/test_suite.py` + cross-OS/linters CI, SLSA release workflow).
- **v1.0.1 (2026-12-16):** Corrected two prose typos in Table 2 of `paper/main.tex` and `README.md` (`k=45`: `19.429800`, `k=49`: `18.286901`, `-46.12%`) to match the Lean 4.35.0 kernel (`Tier6Bounds.lean`) and `witness_vandermonde_atg.json` verbatim; clarified asymptotic framing in `CLAIMS.md`, `README.md`, and `LIMITATIONS.md`.
- **v1.0.0 (2026-12-16):** Initial release — all 6 pillars proved, dual zero-float Python verifiers (`12/12` controls), zero-Mathlib Lean 4.35.0 formalization passing 6 ABI-compatible kernels + live `sorry`-tamper rejection, 10-page 0-warning AMS-LaTeX preprint, and clean-room arXiv tarball.
- **v1.1.0 (Planned):**
  - Push Tier-6 ($33 \le k \le 64$) further using prime $p=5$ slicing at $D=16$ and extended $\Delta^{33}$ ray enumeration at $k \ge 41$.
  - Extend one-polynomial non-unimodular peeling into Tier-7 ($65 \le k \le 128$, $D=32$).
  - Archive Zenodo DOI, Software Heritage SWHID, and register in `0thernes-research-archive` + Palomar Registry.
  - Re-run `lean4lean` once upstream adds Lean 4.35 `module` header support.
