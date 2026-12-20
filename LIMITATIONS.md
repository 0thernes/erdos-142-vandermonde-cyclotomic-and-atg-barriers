# Limits of the evidence

This work is an unrefereed preprint. No asymptotic formula for $r_k(N)$ or improved general upper bound follows here. Comparisons use the specific cited baselines. Neither exhaustive priority review nor independent peer review has been established.

The [statement comparison](STATEMENT_FIDELITY.md) details what the Lean checks cover. The real and asymptotic arguments, analytic transfer, geometry and the use of cited results remain subject to review. The two Python programs share witness data. Their independent computations test consistency and correctness on those inputs. Both use finite enumeration for the 189,847 rays.

The [multi-checker log](lean/MULTI_KERNEL_AUDIT.json) records a historical local run. Its results cannot be extended to the new lemmas. The 20 December replay uses Lean 4.35.0 and the ordered 42-report audit. [GitHub Actions](.github/workflows/verify.yml) checks the current source and archive correspondence through pytest, and checks the distributed hashes. It does not run the additional proof checkers or rebuild the PDF. Ruff and mypy must pass on Linux for the Python job to succeed. The separate Gitleaks scan is advisory. Review its scan step even when the workflow succeeds. Checksums establish file identity relative to a trusted manifest. They do not authenticate the author.
