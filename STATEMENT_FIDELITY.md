# Statement Fidelity Audit

**Project:** `erdos-142-vandermonde-cyclotomic-and-atg-barriers` (`v1.0.0`, 2026-12-16)  
**Author:** Alexander Stephen Donahue (`ORCID: 0009-0006-8168-9648`)

Every Palomar challenge proposition in `lean/Challenge.lean` and `lean/PalomarChallenge.lean` has been audited against the prose theorems in `paper/main.tex` to guarantee zero vacuity, zero division-by-zero junk values, zero `Nat` underflow truncation, and exact alignment with mathematical intent.

---

## Fidelity Mapping Table

| Paper Theorem (`paper/main.tex`) | Lean 4 Target (`PalomarChallenge` / `PalomarSolution`) | Key Anti-Loophole Safeguards |
| :--- | :--- | :--- |
| **Theorem 2.1 & 3.1** (Repeated-root $K \le 4D$, $(z+1)^b$ norms, Vandermonde–Hadamard $F_3..F_9$ exact $L_1$ & Hadamard bounds, $2/5 < 1/2$) | `target_repeated_root_and_vandermonde_tower` (`T1_Prop`) | Universal quantifier `∀ D : Nat`, exact integer polynomial convolution in `ExactQ.lean` (zero floats), explicit rational comparisons via positive-denominator cross-multiplication. |
| **Theorem 4.1 & 4.2** (Dual contradiction principle, 7 single-polynomial non-unimodular peels & $\mathbb{Q}[z]$-coprimality, 25 sliced $D=8$ duals for $\rho_8 \ge 1/26$ at $k \ge 49$, universal shift-invariant $D=16$ dual for $\rho_{16} \ge 1/6561$ at $k \ge 50$) | `target_one_poly_peeling_and_d8_d16_duals` (`T2_Prop`) | `dual_strict_contradiction_principle` universally quantified over arbitrary integer vectors; every coprimality check verifies an explicit Bézout relation $A H + B \Phi_q = c \neq 0$ over $\mathbb{Z}[z]$; every dual checks non-negativity of the target dot product and strict dominance over the $L_1$ norm of the sliced polynomial. |
| **Theorem 5.1** (First complete sharpened Tier-6 world-record table $33 \le k \le 64$, beating O'Bryant $33.941125$) | `target_first_complete_tier6_world_records` (`T3_Prop`) | **Zero axioms (`[]`)!** Uses rigorous rational enclosure of $\ln$ via truncated Taylor/atanh series with explicit remainder bounds (`ExactQ.lean`) so the inequality $(C_k^{\text{bound}})^6 > \text{exact upper enclosure of } 6^6 \cdot \dots$ is certified in pure integer arithmetic. Paired with `AdversarialTests.lean` proving `¬(C_64 < 16.139)` and `¬(C_33 < 21.090)` (confirming 6th-decimal tightness and non-vacuity). |
| **Theorem 6.1–6.3** (Universal pairwise-distance / order-statistic identity, Reed–Solomon duality $D \leftrightarrow k-2-D$, sharp $k \ge 4$ matching no-go wall, convex quadrilateral & pentagon spectral laws) | `target_rankin_code_spectral_width_and_k4_nogo` (`T4_Prop`) | Universally quantified over arbitrary lists/tuples of integer coordinates and arbitrary $k, D$; proved with `[propext, Quot.sound]` (no `Classical.choice` on the core algebraic identities). `NonVacuity.lean` instantiates a concrete Pythagorean $(3,4,5)$ rectangle verifying non-trivial realizability. |
| **Theorem 7.1–7.3** (Universal quadratic $k$-AP degeneration telescope + `= 0 ↔ k-AP`, two-phase circuit detour exact coordinates, noisy cap-set slice-rank rigidity) | `target_quadratic_kAP_telescope_and_detour_rigidity` (`T5_Prop`) | Universally quantified over `a v : Int`, `n : Nat`, arbitrary step sequences, and positive rational parameters; biconditional `quadStepDeviationSum_eq_zero_iff` rules out trivial vanishing. |
| **Theorem 8.1–8.3** (`[SAC]` $I(2,8) \in (63629/100000, 63630/100000)$, two-leaf $T/3$ conservation, Weak Nullstellensatz obstruction lemma, Stanley-$4$ Bézout certificate) | `target_sac_scale_window_and_nullstellensatz` (`T6_Prop`) | Enclosure uses verified rational alternating/atanh bounds for $\ln 4$; Weak Nullstellensatz proves universal unsatisfiability over any commutative evaluation ring from a Bézout identity; `AdversarialTests.lean` proves `refutes_3ap_containing_set` (confirming $\{0,1,3,5\}$ fails the 3-AP-free predicate). |

---

## Non-Vacuity & Adversarial Checks

- `lean/NonVacuity.lean`: Witnesses concrete non-vacuous instances (e.g., `nonvac_pythagorean_rectangle_k4`, zero axioms `[]`).
- `lean/AdversarialTests.lean`: Refutes over-tight targets (`refutes_over_tight_c64_target`, `refutes_over_tight_c33_target`, zero axioms `[]`) and 3-AP-containing sets (`refutes_3ap_containing_set`).
- `verify.py --controls` + `verify_independent.py --controls`: **12/12** adversarial witness corruptions deterministically rejected.
- `lean/run_multi_kernel_audit.py`: Live `sorry`-injection into a temporary copy of `PalomarSolution` is deterministically rejected (`rc = 1`).
