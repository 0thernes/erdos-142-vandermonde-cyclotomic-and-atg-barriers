# ADR 0001: Zero-Mathlib Lean 4.35.0 Core and Pure-Stdlib Dual Python Verifiers

- **Status:** Accepted (2026-12-16)
- **Context:** Large Mathlib dependencies complicate cross-checker audits (`con-leche`, `con-ron`, Rust `nanoda_bin`) and introduce version churn or accidental `native_decide` usage.
- **Decision:** Keep all 12 Lean modules strictly zero-Mathlib on `leanprover/lean4:v4.35.0` with `autoImplicit = false`, pure integer cross-multiplied interval bounds (`ExactQ.lean`), and two zero-shared-code pure-stdlib Python `Fraction` verifiers (`verify.py`, `verify_independent.py`).
- **Consequences:** All six ABI-compatible checkers pass deterministically; Tier-6 formula bounds depend on **zero axioms (`[]`)**; the `189,847` $\Delta^{33}$ ray enumeration stays in dual Python rather than bloating kernel reduction.
