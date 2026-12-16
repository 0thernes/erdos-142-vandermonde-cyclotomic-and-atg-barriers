# Threat Model & Soundness Boundaries (`docs/threat-model.md`)

1. **Formalization Loopholes (`sorry`, `admit`, `native_decide`, custom axioms):** Blocked by `lean/VerifyAxioms.lean` compiled under `-DwarningAsError=true`, strict `autoImplicit = false` in `lean/lakefile.toml`, CI forbidden-token regex checks, `lean/AdversarialTests.lean`, and local live `sorry`-tamper rejection.
2. **Floating-Point Drift & Silent Rounding Artifacts:** Eliminated by dual independent zero-float pure-stdlib `fractions.Fraction` verifiers (`verify.py` and `verify_independent.py`) plus pure-integer cross-multiplied enclosure bounds inside `lean/VandermondeATG/ExactQ.lean` (Tier-6 Lean targets require `[]` zero axioms).
3. **Prose-vs-Kernel Divergence:** Audited via `STATEMENT_FIDELITY.md` and `tests/test_suite.py`; `v1.0.1` closed two Table 2 prose typos (`k=45`, `k=49`) so every printed numeral matches `Tier6Bounds.lean` and `witness_vandermonde_atg.json` verbatim.
4. **Supply Chain & Artifact Integrity:** Verified via `CHECKSUMS.sha256`, clean-room Tectonic tarball compilation, GitHub Actions CI, and tag-triggered SLSA provenance attestations (`actions/attest-build-provenance`).
