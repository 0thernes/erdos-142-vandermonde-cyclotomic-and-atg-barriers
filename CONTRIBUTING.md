# Contributing

Contributions that strengthen verification coverage, tighten explicit Tier-6 or Tier-7 constants, formalize analytic bridges in Lean 4, or identify bugs/counterexamples are welcome.

## Requirements for Pull Requests

1. Every code change must keep `python3 verify.py --controls` and `python3 verify_independent.py --controls` green (`12/12` controls rejected).
2. Every Lean 4 change must compile cleanly under `leanprover/lean4:v4.35.0` with `autoImplicit = false`, zero `sorry`, zero `admit`, zero `native_decide`, zero custom axioms, and pass `lake env lean -DwarningAsError=true VerifyAxioms.lean`.
3. Any modification to witnessed artifacts or Lean source must include updated `CHECKSUMS.sha256` and truthful `CLAIMS.md` / `LIMITATIONS.md` entries.
