# CHANGELOG

All notable changes to `erdos-142-vandermonde-cyclotomic-and-atg-barriers` are documented in this file.

## [1.0.4] - 2026-12-26
### Fixed
- Added `.hypothesis/`, `.mypy_cache/`, and `.ruff_cache/` to `.gitignore`, removed three untracked `.hypothesis/constants/*` cache files inadvertently staged in `v1.0.3`, and regenerated the exact 83-file `CHECKSUMS.sha256` manifest so all CI verification gates (`verify-python-and-lean`, cross-OS `pytest`/`ruff`/`mypy`, `Gitleaks`, and SLSA provenance) pass green.

## [1.0.3] - 2026-12-26
### Released & Re-Audited
- Formalized the 20 December 2026 working revision as tagged release `v1.0.3`, bundling the revised 42-declaration Lean 4.35.0 suite (`floor_third_remainder`, `cubic_block_identity`, `floor_and_adjacent_norms`), updated AMS-LaTeX PDF (`1,017,493` bytes) & clean-room arXiv tarball (`772,650` bytes), integer Tier-6 ceiling checks (`tests/test_revision.py`), and required Linux `ruff` + `mypy --check-untyped-defs` CI gates.
- Re-executed the complete 6-checker independent Lean 4.35.0 audit (`lean`, `VerifyAxioms` 42/42 reports, `leanchecker --fresh`, `leanchecker-paranoid --fresh`, `con-leche`, `con-ron`, Rust `nanoda_bin` 2,382 decls, plus live `sorry`-tamper rejection) on the revised Lean sources (`lean/MULTI_KERNEL_AUDIT.json`).
- Synchronized `VERSION`, `CITATION.cff`, `.zenodo.json`, `lean/lakefile.toml`, `CHECKSUMS.sha256`, and `VERIFICATION_RECEIPT.txt` for Zenodo DOI deposit and `0thernes-research-archive` pin bump.

### Included 20 December 2026 Working-Revision Changes

- Remove the unused interpreter directives from the two non-executable Python files. This resolves both Linux Ruff EXE001 diagnostics in [run 50679443184](https://github.com/0thernes/erdos-142-vandermonde-cyclotomic-and-atg-barriers/actions/runs/50679443184). Use the documented Python commands.

- Correct the Linux condition that skipped Ruff, mypy and Gitleaks in [run 50677167824](https://github.com/0thernes/erdos-142-vandermonde-cyclotomic-and-atg-barriers/actions/runs/50677167824). Require Ruff and mypy on Linux. Keep the secret scan advisory and surface a warning if it fails.
- Replace floating-point division in the Tier-6 ceiling with integer arithmetic. Add a regression test covering every pair in the verifier and one larger case. The 459 existing ceilings are unchanged.

- Separate the floor multiplicity from its neighbor and prove all four coefficient and threshold checks in Lean. Add independent binomial checks.
- Give an explicit bound on the leftover factors, handle small auxiliary parameters in the asymptotic argument and include the missing Parseval factor in Figure 1.
- State the actual scope of T1 through T6, flag historical external checks and clarify the two numerical rejection tests.
- Rebuild the source archive and PDF, validate the complete manifest and reject missing or unexpected dependency reports.

## [1.0.2] - 2026-12-16
### Added & Hardened (Build Standard v1.2.0 Compliance)
- Added full Build Standard v1.2.0 manifest and documentation stack (`repo.yaml`, `repo-standard.schema.json`, `AGENTS.md`, `CLAUDE.md`, `GEMINI.md`, `.cursor/rules/build-standard.mdc`, `llms.txt`, `llms-full.txt`, `justfile`, `.editorconfig`, `docs/architecture.md`, `docs/configuration.md`, `docs/operations.md`, `docs/threat-model.md`, `docs/faq.md`, `docs/glossary.md`, `docs/run-log.md`, `docs/adr/0001..0002`, `docs/reviews/`, `docs/media/social-preview.svg`, `.github/ISSUE_TEMPLATE/`, `.github/labels.tsv`).
- Added formal pytest/hypothesis test suite under `tests/test_suite.py` wrapping `verify.py --controls` and `verify_independent.py --controls` plus `ruff` / `mypy` static-analysis CI job (ubuntu/windows/macos) and tag-triggered SLSA release workflow.
- Updated `CHECKSUMS.sha256` and `VERIFICATION_RECEIPT.txt`.

## [1.0.1] - 2026-12-16
### Fixed
- Aligned two prose cells in Table 2 of `paper/main.tex` and `README.md` (`C_{45} < 19.429800` and `C_{49} < 18.286901`, `-46.12%`) verbatim with `lean/VandermondeATG/Tier6Bounds.lean` and `witness_vandermonde_atg.json`.
- Corrected honest asymptotic framing in `CLAIMS.md`, `README.md`, and `LIMITATIONS.md` acknowledging `ZachL111`'s unformalized polylogarithmic rate claim (`rankin-constants`) while retaining our explicit elementary constructive proof of $C_k = O(k^{2/5}(\log k)^2)$.

## [1.0.0] - 2026-12-16
### Added
- Initial release: zero-Mathlib Lean 4.35.0 formalization across 6 self-contained pillars (39 audited declarations, passed 6 ABI-compatible checkers + live `sorry`-tamper rejection), dual zero-float Python `Fraction` verifiers (`12/12` controls rejected), and 10-page 0-warning AMS-LaTeX preprint.
