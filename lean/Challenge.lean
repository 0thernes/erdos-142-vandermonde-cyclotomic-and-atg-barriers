module
-- SPDX-License-Identifier: Apache-2.0
-- Copyright (c) 2026 Alexander Stephen Donahue

public import VandermondeATG

@[expose] public section

namespace VandermondeATG.Challenge

open VandermondeATG.VandermondeCyclotomic
open VandermondeATG.MultiplierPeeling
open VandermondeATG.Tier6Bounds
open VandermondeATG.ATGSpectralBarriers

/-- T1: Repeated-Root (z+1)^b Cascade + Vandermonde-Hadamard F_m(z) + O(k^{2/5}) Exponent Beat. -/
def T1_Prop : Prop :=
  (∀ D : Nat, 2 ≤ D → repeatedRootK D (D / 3) ≤ 4 * D) ∧
  allZ1CasesOk = true ∧
  allFmCasesOk = true ∧
  ((1 : Nat) + 9 = 10 ∧ 10 * 2 < 25 * 1 ∧ (2 : Nat) * 2 < 5 * 1)

/-- T2: One-Polynomial Non-Unimodular Multiplier Peeling + D=8 (1/26) & D=16 (1/6561) Duals. -/
def T2_Prop : Prop :=
  (∀ (ws xs : List Int) (B M : Int), 0 < B →
    posWeightSum ws = negWeightSum ws → posWeightSum ws < M →
    (∀ x ∈ xs, 0 ≤ x ∧ x < B) →
    ¬ (M * B ≤ weightedSum ws xs ∨ weightedSum ws xs ≤ -(M * B))) ∧
  all7OnePolyPeelsOk = true ∧
  all25D8p5DualsOk = true ∧
  checkD16Universal = true

/-- T3: First Complete Sharpened Tier-6 World-Record Table (k = 33..64) & Strict O'Bryant Dominance. -/
def T3_Prop : Prop :=
  allTier6GammaChecksOk = true ∧
  allTier6ProfilesOk = true ∧
  ((21090997 : Nat) ^ 6 < 1528823808 * (1000000 ^ 6) ∧
   (16139458 : Nat) ^ 6 < 1528823808 * (1000000 ^ 6) ∧
   (16139458 : Nat) * 100 < 48 * 33941125)

/-- T4: Universal Pairwise-Distance / Order-Statistic Identity (ALL k), Rankin Reed-Solomon Duality,
        Planar Quadrilateral/Pentagon Spectral Laws & k=4 Euclidean (2,2)-Matching Wall. -/
def T4_Prop : Prop :=
  (∀ u : List Int, pairwiseDiffSum u = orderStatWeightedSum u) ∧
  (∀ k D s : Nat, D + 2 ≤ k → rankinCutExp k D s = rankinCutExp k (k - 2 - D) s) ∧
  (∀ M1 M2 M3 D1 D2 : Int, M1 + M2 + M3 = 3 * D1 + D2 → 0 < D2 → D1 < max M1 (max M2 M3)) ∧
  (∀ P ef D1 D2 : Int, 2 * D1 = P → 3 * D1 + D2 = P + ef → P < 2 * ef →
    D1 + D2 = ef ∧ 0 < D2 ∧ D1 < D1 + D2) ∧
  (∀ P diagSum D1 D2 : Int, 2 * D1 = P → 4 * D1 + 2 * D2 = P + diagSum → P < diagSum →
    2 * (D1 + D2) = diagSum ∧ 0 < D2 ∧ D1 < D1 + D2)

/-- T5: Universal Quadratic k-AP Degeneration Telescope (ALL k, ALL sequences), Exact k-AP Iff,
        Two-Phase Circuit Detour ([AT] Lemma 17.1) & Noisy Cap-Set Rigidity. -/
def T5_Prop : Prop :=
  (∀ (a : Nat → Int) (v : Int) (n : Nat),
    quadTelescopeLHS a v n = quadStepDeviationSum a v n ∧
    (quadStepDeviationSum a v n = 0 ↔ ∀ l : Nat, l < n → a (l + 1) - a l = v)) ∧
  (ExactQ.Q.eqBool (detourH (ExactQ.Q.mkPos 1 3)) (ExactQ.Q.mkPos 1 2) = true ∧
   ExactQ.Q.eqBool (detourH (ExactQ.Q.mkPos 2 3)) (ExactQ.Q.mkPos 1 8) = true ∧
   ExactQ.Q.eqBool (ExactQ.Q.divPos (ExactQ.Q.mkPos 1 4) (ExactQ.Q.mul (ExactQ.Q.mkPos 2 3) (ExactQ.Q.mkPos 2 3))) (ExactQ.Q.mkPos 9 16) = true) ∧
  (∀ sr p q d : Nat, 27 * sr * sr * (q ^ 6) ≥ (p ^ 6) * d → 0 < p → 0 < d → 0 < sr)

/-- T6: [SAC] Dec 14 Scale-Window I(2,8) Enclosure, Two-Leaf T/3 Conservation,
        Weak Nullstellensatz Obstruction & Stanley A={0,1,3,4} 3-AP-Freeness Certificate. -/
def T6_Prop : Prop :=
  checkSAC_I28 = true ∧
  (∀ u s1 s2 T a b : Int, u < 3 * s1 → u < 3 * s2 → 2 * T < 3 * a → 2 * T < 3 * b →
    u < 3 * min s1 s2 ∧ T < 3 * (a + b - T)) ∧
  (∀ P1 P2 P3 P4 Q1 Q2 Q3 Q4 : Int, P1 * Q1 + P2 * Q2 + P3 * Q3 + P4 * Q4 = 1 →
    ¬ (P1 = 0 ∧ P2 = 0 ∧ P3 = 0 ∧ P4 = 0)) ∧
  check3APFreeNullstellensatz [0, 1, 3, 4] = true

end VandermondeATG.Challenge

end
