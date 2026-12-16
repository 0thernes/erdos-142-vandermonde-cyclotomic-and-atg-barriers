# ADR 0002: Polynomial-Multiple LP Slicing for Non-Unimodular Peeling

- **Status:** Accepted (2026-12-16)
- **Context:** Raw monomial bases at degree $D=16$ (`30^16 ~ 4e23`) cause severe floating-point ill-conditioning and finite orbit search explodes combinatorially for composite roots.
- **Decision:** Parameterize dual certificates directly in the sliced cyclotomic multiple ring $w = H \cdot Q_{\mathrm{slicer}}$ using Chebyshev basis polynomials during search, then discharge exact integer identities inside zero-float `Fraction` and Lean 4 `ExactQ`.
- **Consequences:** Certifies $\rho_8 \ge 1/26$ ($k \ge 49$) and exact period-3 ceiling $\rho_{16} \ge 1/6561$ ($k \ge 50$) via a single universal shift-invariant dual $H_{16}(z)$.
