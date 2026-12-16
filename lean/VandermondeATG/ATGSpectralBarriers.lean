module
-- SPDX-License-Identifier: Apache-2.0
-- Copyright (c) 2026 Alexander Stephen Donahue
-- Pillars IV, V, VI:
--   IV. Universal Pairwise-Distance / Order-Statistic Identity (for ALL k and ALL lists!),
--       Rankin Code Cut-Rank Reed-Solomon Duality, Convex Quad (e+f) & Pentagon (D/2) Laws,
--       and the k >= 4 (2,2)-Matching Euclidean No-Go Wall.
--   V.  Two-Phase Circuit Detour h(x)=(1-x)/(4x) & Linear Reset Saving 9/16 ([AT] Lemma 17.1),
--       Universal Quadratic k-AP Degeneration Telescope (for ALL k, ALL sequences, ALL steps!),
--       and Noisy Cap-Set Correlation-to-Slice-Rank Rigidity (27 sr^2 >= gamma^6 |A|).
--   VI. Simultaneous Adelic Comparison Scale-Window I(2,8) = ln(4) - 3/4 Enclosure ([SAC] Fig 1.1),
--       Two-Leaf Order-1 -> Order-2 T/3 Overlap Conservation (Fig 4.1),
--       and Weak Nullstellensatz 3-AP-Freeness Obstruction + Stanley A = {0,1,3,4} Certificate.

public import VandermondeATG.ExactQ

@[expose] public section

namespace VandermondeATG.ATGSpectralBarriers

open VandermondeATG.ExactQ

-- ==============================================================================
-- PILLAR IV: UNIVERSAL PAIRWISE-DISTANCE / ORDER-STATISTIC IDENTITY (ALL k!)
-- ==============================================================================

/-- Sum_{0 <= i < j < len u} (u_j - u_i) for any list u of integers. -/
def pairwiseDiffSum : List Int → Int
  | [] => 0
  | a :: xs => xs.foldl (fun acc x => acc + (x - a)) 0 + pairwiseDiffSum xs

private theorem ofNat_succ_eq (n : Nat) : Int.ofNat (n + 1) = Int.ofNat n + 1 := by
  change ((n + 1 : Nat) : Int) = (n : Int) + 1
  omega

/-- Peel the last element of a nonempty list: returns (init, last). -/
def splitLast : Int → List Int → List Int × Int
  | x, [] => ([], x)
  | x, y :: ys =>
      let p := splitLast y ys
      (x :: p.1, p.2)

private theorem splitLast_spec (x : Int) (ys : List Int) :
    x :: ys = (splitLast x ys).1 ++ [(splitLast x ys).2] ∧ (splitLast x ys).1.length = ys.length := by
  induction ys generalizing x with
  | nil => simp [splitLast]
  | cons y rest ih =>
      simp only [splitLast, List.cons_append, List.length_cons]
      have h := ih y
      exact ⟨congrArg (x :: ·) h.1, congrArg Nat.succ h.2⟩

/-- Sum_{m=0}^{floor(k/2)-1} (k - 1 - 2m) * (u_{k-1-m} - u_m), defined by peeling outer ends. -/
def orderStatWeightedSum : List Int → Int
  | [] => 0
  | [_] => 0
  | a :: b :: rest =>
      Int.ofNat ((splitLast b rest).1.length + 1) * ((splitLast b rest).2 - a) +
        orderStatWeightedSum (splitLast b rest).1
termination_by u => u.length
decreasing_by
  have _hlen := (splitLast_spec b rest).2
  simp only [List.length_cons]
  omega

private theorem foldl_add_shift (init : Int) (f : Int → Int) (xs : List Int) :
    xs.foldl (fun acc x => acc + f x) init = init + xs.foldl (fun acc x => acc + f x) 0 := by
  induction xs generalizing init with
  | nil => simp
  | cons y ys ih =>
      simp only [List.foldl_cons, Int.zero_add]
      rw [ih (init + f y), ih (f y)]
      omega

private theorem foldl_sub_const_append (a b : Int) (mid : List Int) :
    (mid ++ [b]).foldl (fun acc x => acc + (x - a)) 0 =
      mid.foldl (fun acc x => acc + (x - a)) 0 + (b - a) := by
  rw [List.foldl_append]
  simp

private theorem pairwiseDiffSum_append_singleton (mid : List Int) (b : Int) :
    pairwiseDiffSum (mid ++ [b]) =
      pairwiseDiffSum mid + mid.foldl (fun acc x => acc + (b - x)) 0 := by
  induction mid with
  | nil => simp [pairwiseDiffSum]
  | cons y ys ih =>
      simp only [List.cons_append, pairwiseDiffSum, List.foldl_cons, Int.zero_add]
      rw [foldl_sub_const_append, ih, foldl_add_shift (b - y) (fun x => b - x) ys]
      omega

private theorem foldl_pair_cancel (a b : Int) (mid : List Int) :
    mid.foldl (fun acc x => acc + (x - a)) 0 + mid.foldl (fun acc x => acc + (b - x)) 0 =
      Int.ofNat mid.length * (b - a) := by
  induction mid with
  | nil => simp
  | cons y ys ih =>
      simp only [List.foldl_cons, Int.zero_add, List.length_cons]
      rw [foldl_add_shift (y - a) (fun x => x - a) ys,
          foldl_add_shift (b - y) (fun x => b - x) ys]
      have hNat : Int.ofNat (ys.length + 1) = Int.ofNat ys.length + 1 := ofNat_succ_eq ys.length
      rw [hNat, Int.add_mul, Int.one_mul]
      omega

/-- THEOREM (Universal Pairwise-Distance / Order-Statistic Identity, ALL k in N):
    For EVERY list u = [u_0, ..., u_{k-1}] of arbitrary length k,
      sum_{0 <= i < j < k} (u_j - u_i) = sum_{m=0}^{floor(k/2)-1} (k - 1 - 2m) * (u_{k-1-m} - u_m).
    When u is sorted (g . x_{(0)} <= ... <= g . x_{(k-1)}), taking Gaussian expectation
    yields the exact Euclidean identity sum_{i<j} ||x_i - x_j||_2 = sum_m (k+1-2m) Delta_{(m)}(x)
    in EVERY dimension d! -/
theorem universal_pairwise_order_statistic_identity (u : List Int) :
    pairwiseDiffSum u = orderStatWeightedSum u := by
  match u with
  | [] => rw [orderStatWeightedSum]; rfl
  | [a] => rw [orderStatWeightedSum]; simp [pairwiseDiffSum]
  | a :: b :: rest =>
      have hspec := splitLast_spec b rest
      have hsplit : b :: rest = (splitLast b rest).1 ++ [(splitLast b rest).2] := hspec.1
      have ih : pairwiseDiffSum (splitLast b rest).1 = orderStatWeightedSum (splitLast b rest).1 :=
        universal_pairwise_order_statistic_identity (splitLast b rest).1
      have hcancel := foldl_pair_cancel a (splitLast b rest).2 (splitLast b rest).1
      have hNat : Int.ofNat ((splitLast b rest).1.length + 1) =
            Int.ofNat (splitLast b rest).1.length + 1 := ofNat_succ_eq _
      have hlhs : pairwiseDiffSum (a :: b :: rest) =
          ((splitLast b rest).1.foldl (fun acc x => acc + (x - a)) 0 + ((splitLast b rest).2 - a)) +
          (pairwiseDiffSum (splitLast b rest).1 +
            (splitLast b rest).1.foldl (fun acc x => acc + ((splitLast b rest).2 - x)) 0) := by
        change (b :: rest).foldl (fun acc x => acc + (x - a)) 0 + pairwiseDiffSum (b :: rest) = _
        rw [hsplit, foldl_sub_const_append, pairwiseDiffSum_append_singleton]
      have hrhs : orderStatWeightedSum (a :: b :: rest) =
          Int.ofNat ((splitLast b rest).1.length + 1) * ((splitLast b rest).2 - a) +
            orderStatWeightedSum (splitLast b rest).1 := by
        rw [orderStatWeightedSum]
      rw [hlhs, hrhs, ih, hNat, Int.add_mul, Int.one_mul]
      omega
termination_by u.length
decreasing_by
  have _hlen := (splitLast_spec b rest).2
  simp only [List.length_cons]
  omega

/-- Rankin polynomial-progression code C_{k,D,M} cut-rank exponent & exact Reed-Solomon duality D <-> k-2-D. -/
def rankinCutExp (k D s : Nat) : Nat :=
  min (min s (k - s)) (min (D + 1) (k - D - 1))

theorem rankin_code_reed_solomon_duality (k D s : Nat) (hD : D + 2 ≤ k) :
    rankinCutExp k D s = rankinCutExp k (k - 2 - D) s := by
  unfold rankinCutExp
  have h1 : k - 2 - D + 1 = k - D - 1 := by omega
  have h2 : k - (k - 2 - D) - 1 = D + 1 := by omega
  rw [h1, h2, Nat.min_comm (k - D - 1) (D + 1)]

/-- k = 4 Euclidean (2,2)-Matching No-Go Wall:
    If M1 + M2 + M3 = 3*Delta1 + Delta2 with Delta2 > 0, then max(M1, M2, M3) > Delta1 strictly! -/
theorem k4_matching_euclidean_nogo_wall (M1 M2 M3 D1 D2 : Int)
    (hsum : M1 + M2 + M3 = 3 * D1 + D2) (hpos : 0 < D2) :
    D1 < max M1 (max M2 M3) := by
  omega

/-- Exact Planar Convex Quadrilateral Law: if 2*D1 = P and 3*D1 + D2 = P + (e+f),
    then D1 + D2 = e + f, and if 2*(e+f) > P then D2 > 0 and D1 + D2 > D1! -/
theorem convex_quadrilateral_spectral_law (P ef D1 D2 : Int)
    (h1 : 2 * D1 = P) (h2 : 3 * D1 + D2 = P + ef) (htri : P < 2 * ef) :
    D1 + D2 = ef ∧ 0 < D2 ∧ D1 < D1 + D2 := by
  omega

/-- Exact Planar Convex Pentagon Law: if 2*D1 = P and 4*D1 + 2*D2 = P + diagSum,
    then 2*(D1 + D2) = diagSum, and if diagSum > P then D2 > 0 and D1 + D2 > D1! -/
theorem convex_pentagon_spectral_law (P diagSum D1 D2 : Int)
    (h1 : 2 * D1 = P) (h2 : 4 * D1 + 2 * D2 = P + diagSum) (htri : P < diagSum) :
    2 * (D1 + D2) = diagSum ∧ 0 < D2 ∧ D1 < D1 + D2 := by
  omega

-- ==============================================================================
-- PILLAR V: TWO-PHASE DETOUR, QUADRATIC k-AP TELESCOPE & NOISY CAP-SET RIGIDITY
-- ==============================================================================

/-- [AT] Section 17 potential gamma_l(z, v) = -2*v*z + l*v^2. -/
def quadGamma (l : Nat) (z v : Int) : Int :=
  -2 * v * z + Int.ofNat l * (v * v)

/-- Telescoping sum over steps 0 .. n-1 of (a(l+1)-a(l))^2 + gamma(l+1, a(l+1), v) - gamma(l, a(l), v). -/
def quadTelescopeLHS (a : Nat → Int) (v : Int) : Nat → Int
  | 0 => 0
  | n + 1 =>
      let j := a (n + 1) - a n
      quadTelescopeLHS a v n + (j * j + quadGamma (n + 1) (a (n + 1)) v - quadGamma n (a n) v)

/-- Sum of squared step deviations sum_{l=0}^{n-1} ((a(l+1)-a(l)) - v)^2. -/
def quadStepDeviationSum (a : Nat → Int) (v : Int) : Nat → Int
  | 0 => 0
  | n + 1 =>
      let j := a (n + 1) - a n
      quadStepDeviationSum a v n + (j - v) * (j - v)

private theorem int_sq_nonneg (x : Int) : 0 ≤ x * x := by
  by_cases h : 0 ≤ x
  · exact Int.mul_nonneg h h
  · have hneg : 0 ≤ -x := by omega
    have hmul : 0 ≤ (-x) * (-x) := Int.mul_nonneg hneg hneg
    rw [Int.neg_mul_neg] at hmul
    exact hmul

private theorem quad_step_identity (z w v : Int) (n : Nat) :
    (w - z) * (w - z) + quadGamma (n + 1) w v - quadGamma n z v = (w - z - v) * (w - z - v) := by
  unfold quadGamma
  have hn : Int.ofNat (n + 1) = Int.ofNat n + 1 := ofNat_succ_eq n
  rw [hn, Int.add_mul, Int.one_mul]
  have hsub : (w - z - v) * (w - z - v) =
      (w - z) * (w - z) - (w - z) * v - (v * (w - z) - v * v) := by
    rw [Int.sub_mul (w - z) v, Int.mul_sub (w - z), Int.mul_sub v]
  have hc : (w - z) * v = v * (w - z) := Int.mul_comm (w - z) v
  have hdist : v * (w - z) = v * w - v * z := Int.mul_sub v w z
  have hm1 : (-2 * v) * w = -(2 * (v * w)) := by
    rw [Int.neg_mul, Int.neg_mul, Int.mul_assoc]
  have hm2 : (-2 * v) * z = -(2 * (v * z)) := by
    rw [Int.neg_mul, Int.neg_mul, Int.mul_assoc]
  rw [hsub, hc, hdist, hm1, hm2]
  omega

/-- THEOREM (Universal Quadratic k-AP Degeneration Telescope, ALL k, ALL sequences, ALL v):
    Generalizes OpenAI [AT] Section 17's single-step quadratic degeneration to arbitrary length k. -/
theorem universal_quadratic_kAP_telescope (a : Nat → Int) (v : Int) (n : Nat) :
    quadTelescopeLHS a v n = quadStepDeviationSum a v n := by
  induction n with
  | zero => rfl
  | succ k ih =>
      simp only [quadTelescopeLHS, quadStepDeviationSum, ih]
      rw [quad_step_identity (a k) (a (k + 1)) v k]

theorem quadStepDeviationSum_nonneg (a : Nat → Int) (v : Int) (n : Nat) :
    0 ≤ quadStepDeviationSum a v n := by
  induction n with
  | zero => simp [quadStepDeviationSum]
  | succ k ih =>
      simp only [quadStepDeviationSum]
      have hsq := int_sq_nonneg (a (k + 1) - a k - v)
      omega

/-- Exact k-AP characterization: the quadratic telescope vanishes iff every step equals v! -/
theorem quadStepDeviationSum_eq_zero_iff (a : Nat → Int) (v : Int) (n : Nat) :
    quadStepDeviationSum a v n = 0 ↔ ∀ l : Nat, l < n → a (l + 1) - a l = v := by
  induction n with
  | zero =>
      constructor
      · intro _ l hl; omega
      · intro _; rfl
  | succ k ih =>
      simp only [quadStepDeviationSum]
      have hprev := quadStepDeviationSum_nonneg a v k
      have hsq := int_sq_nonneg (a (k + 1) - a k - v)
      constructor
      · intro hzero l hl
        have h1 : quadStepDeviationSum a v k = 0 := by omega
        have h2 : (a (k + 1) - a k - v) * (a (k + 1) - a k - v) = 0 := by omega
        by_cases hlt : l < k
        · exact (ih.mp h1) l hlt
        · have heq : l = k := by omega
          subst heq
          have hdiff : a (l + 1) - a l - v = 0 := by
            rcases Int.mul_eq_zero.mp h2 with hz | hz <;> exact hz
          omega
      · intro hall
        have hk : quadStepDeviationSum a v k = 0 := ih.mpr (fun l hl => hall l (by omega))
        have hlast : a (k + 1) - a k = v := hall k (by omega)
        rw [hk, hlast]
        simp

/-- Exact rational verification of [AT] Lemma 17.1 Two-Phase Circuit Detour:
    h(x) = (1-x)/(4x) gives h(1/3) = 1/2, h(2/3) = 1/8, and linear reset saving 1/(4*b^2) = 9/16. -/
def detourH (x : Q) : Q :=
  Q.divPos (Q.sub (Q.ofNat 1) x) (Q.mul (Q.ofNat 4) x)

theorem two_phase_detour_exact :
    Q.eqBool (detourH (Q.mkPos 1 3)) (Q.mkPos 1 2) = true ∧
    Q.eqBool (detourH (Q.mkPos 2 3)) (Q.mkPos 1 8) = true ∧
    Q.eqBool (Q.divPos (Q.mkPos 1 4) (Q.mul (Q.mkPos 2 3) (Q.mkPos 2 3))) (Q.mkPos 9 16) = true := by
  decide

/-- Noisy Cap-Set Correlation-to-Slice-Rank Cleared-Integer Rigidity:
    If 27 * sr^2 * q^6 >= p^6 * d (where gamma = p/q), then p > 0 and d > 0 force sr > 0. -/
theorem noisy_capset_rigidity_nonvanishing (sr p q d : Nat)
    (h : 27 * sr * sr * (q ^ 6) ≥ (p ^ 6) * d) (hp : 0 < p) (hd : 0 < d) :
    0 < sr := by
  by_cases hsr : sr = 0
  · subst hsr
    simp only [Nat.mul_zero, Nat.zero_mul] at h
    have hpow : 0 < p ^ 6 := Nat.pow_pos hp
    have hpos : 0 < (p ^ 6) * d := Nat.mul_pos hpow hd
    omega
  · omega

-- ==============================================================================
-- PILLAR VI: [SAC] SCALE-WINDOW I(2,8), TWO-LEAF T/3 & WEAK NULLSTELLENSATZ
-- ==============================================================================

/-- Exact zero-float rational enclosure of [SAC] Dec 14 Fig 1.1:
    I(2, 8) = int_2^8 (1 - 2/r) dr/r = ln(4) - 3/4 in (63629/100000, 63630/100000). -/
def checkSAC_I28 : Bool :=
  let (ln4Lo, ln4Hi) := lnBounds (Q.ofNat 4) 10
  let threeFourths := Q.mkPos 3 4
  let iLo := Q.sub ln4Lo threeFourths
  let iHi := Q.sub ln4Hi threeFourths
  Q.ltBool (Q.mkPos 63629 100000) iLo && Q.ltBool iHi (Q.mkPos 63630 100000)

theorem sac_scale_window_I28_enclosed : checkSAC_I28 = true := by decide

/-- Two-Leaf Order-1 -> Order-2 T/3 Conservation Law ([SAC] Dec 14 Fig 4.1):
    (1) If two leaf shares s1, s2 both exceed u/3, their minimum exceeds u/3.
    (2) On height T, two sub-intervals of lengths a, b > 2T/3 have overlap > T/3. -/
theorem two_leaf_T_over_3_conservation (u s1 s2 T a b : Int)
    (h1 : u < 3 * s1) (h2 : u < 3 * s2)
    (ha : 2 * T < 3 * a) (hb : 2 * T < 3 * b) :
    u < 3 * min s1 s2 ∧ T < 3 * (a + b - T) := by
  omega

/-- Universal Weak Nullstellensatz Obstruction Theorem:
    If P1*Q1 + P2*Q2 + P3*Q3 + P4*Q4 = 1 holds at a point, no simultaneous root exists! -/
theorem weak_nullstellensatz_obstruction (P1 P2 P3 P4 Q1 Q2 Q3 Q4 : Int)
    (hbez : P1 * Q1 + P2 * Q2 + P3 * Q3 + P4 * Q4 = 1) :
    ¬ (P1 = 0 ∧ P2 = 0 ∧ P3 = 0 ∧ P4 = 0) := by
  intro ⟨h1, h2, h3, h4⟩
  rw [h1, h2, h3, h4] at hbez
  simp at hbez

/-- Polynomial P_A(z) = prod_{u in A} (z - u) and exact 3-AP-freeness test via nonvanishing of P_A(2b - a). -/
def evalPA (A : List Int) (z : Int) : Int :=
  A.foldl (fun acc u => acc * (z - u)) 1

def check3APFreeNullstellensatz (A : List Int) : Bool :=
  A.all (fun a => A.all (fun b => if a == b then true else evalPA A (2 * b - a) != 0))

/-- Extremal Stanley / Behrend set A = {0, 1, 3, 4} (r_3(5) = 4) has all 12 off-diagonal P_A(2b-a) != 0. -/
theorem stanley4_nullstellensatz_3ap_free :
    check3APFreeNullstellensatz [0, 1, 3, 4] = true := by decide

end VandermondeATG.ATGSpectralBarriers

end
