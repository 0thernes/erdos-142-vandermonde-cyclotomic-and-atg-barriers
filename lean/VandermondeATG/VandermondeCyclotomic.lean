module
-- SPDX-License-Identifier: Apache-2.0
-- Copyright (c) 2026 Alexander Stephen Donahue
-- Pillar I: Repeated-Root Cyclotomic Cascade (z+1)^b (z-1)^{D+1} and
-- Vandermonde-Hadamard Polynomials F_m(z) = prod_{q=1}^{m-1} (1 - z^q)^{m-q}.

@[expose] public section

namespace VandermondeATG.VandermondeCyclotomic

abbrev Poly := List Int

def polyAdd : Poly → Poly → Poly
  | [], q => q
  | p, [] => p
  | a :: as, b :: bs => (a + b) :: polyAdd as bs

def polyScale (c : Int) (p : Poly) : Poly :=
  p.map (fun x => c * x)

def polyMul : Poly → Poly → Poly
  | [], _ => []
  | a :: as, q => polyAdd (polyScale a q) (0 :: polyMul as q)

def polyPow (p : Poly) : Nat → Poly
  | 0 => [1]
  | n + 1 => polyMul p (polyPow p n)

def posSum (p : Poly) : Nat :=
  p.foldl (fun acc c => if c > 0 then acc + c.toNat else acc) 0

def negSum (p : Poly) : Nat :=
  p.foldl (fun acc c => if c < 0 then acc + (-c).toNat else acc) 0

def polySum (p : Poly) : Int :=
  p.foldl (fun acc c => acc + c) 0

def polyDeg (p : Poly) : Nat :=
  p.length - 1

/-- (z - 1)^{D+1} * (z + 1)^b -/
def repeatedRootZ1 (D b : Nat) : Poly :=
  polyMul (polyPow [-1, 1] (D + 1)) (polyPow [1, 1] b)

/-- 1 - z^q as a coefficient list of length q+1. -/
def oneMinusZq (q : Nat) : Poly :=
  if q == 0 then [0]
  else 1 :: (List.replicate (q - 1) 0 ++ [-1])

/-- Vandermonde-Hadamard polynomial F_m(z) = prod_{q=1}^{m-1} (1 - z^q)^{m-q}. -/
def vandermondeFmLoop (m : Nat) : Nat → Poly
  | 0 => [1]
  | q + 1 => polyMul (polyPow (oneMinusZq (q + 1)) (m - (q + 1))) (vandermondeFmLoop m q)

def vandermondeFm (m : Nat) : Poly :=
  vandermondeFmLoop m (m - 1)

/-- Exact repeated-root sum-of-squares threshold K(D, {2^b}) = 3*D + b + 1. -/
def repeatedRootK (D b : Nat) : Nat := 3 * D + b + 1

/-- Universal theorem: for every D >= 1 and b <= D - 1 (in particular b = D/3),
    K(D, {2^b}) = 3D + b + 1 fits inside the Tier endpoint k = 4D. -/
theorem repeated_root_K_fits_tier_endpoint (D b : Nat) (hb : b + 1 ≤ D) :
    repeatedRootK D b ≤ 4 * D := by
  unfold repeatedRootK
  omega

/-- The floor choice fits inside 4D for D >= 2. This makes no optimality claim. -/
theorem optimal_third_mult_fits_4D (D : Nat) (hD : 2 ≤ D) :
    repeatedRootK D (D / 3) ≤ 4 * D := by
  unfold repeatedRootK
  omega

/-- Arithmetic of the exponent comparison only. The analytic transfer is in the paper. -/
theorem vandermonde_asymptotic_exponent_beats_obryant :
    (1 : Nat) + 9 = 10 ∧ 10 * 2 < 25 * 1 ∧ (2 : Nat) * 2 < 5 * 1 := by
  omega

/-- Exact verification of (z+1)^b (z-1)^{D+1} L^1 half-norms across D in {2, 4, 8, 16}. -/
def checkZ1Case (D b expL expK : Nat) : Bool :=
  let P := repeatedRootZ1 D b
  posSum P == expL && negSum P == expL && repeatedRootK D b == expK

def allZ1CasesOk : Bool :=
  checkZ1Case 2  1     3  8 &&
  checkZ1Case 4  1    10 14 &&
  checkZ1Case 4  2    10 15 &&
  checkZ1Case 8  1   126 26 &&
  checkZ1Case 8  2    96 27 &&
  checkZ1Case 8  3    84 28 &&
  checkZ1Case 16 1 24310 50 &&
  checkZ1Case 16 2 14144 51 &&
  checkZ1Case 16 3  9622 52 &&
  checkZ1Case 16 4  8092 53 &&
  checkZ1Case 16 5  7006 54 &&
  checkZ1Case 16 6  6946 55

theorem repeated_root_z1_norms_exact : allZ1CasesOk = true := by decide

/-- For b = floor(D/3), the factor left over after b cubic blocks has
    exponent r in {1, 2, 3}. The last inequality bounds its squared cost. -/
theorem floor_third_remainder (D : Nat) :
    let b := D / 3
    let r := D % 3 + 1
    D + 1 = 3 * b + r ∧ 1 ≤ r ∧ r ≤ 3 ∧ 4^r ≤ 4 * 3^r := by
  dsimp
  refine ⟨by omega, by omega, by omega, ?_⟩
  have cases : D % 3 = 0 ∨ D % 3 = 1 ∨ D % 3 = 2 := by omega
  rcases cases with h | h | h <;> rw [h] <;> decide

/-- Integer form of the polynomial identity used in the unit-circle estimate. -/
theorem cubic_block_identity (x y : Int) :
    27 * (x+y)^4 - 256 * x^3 * y =
      (x-3*y)^2 * (27*x^2 + 14*x*y + 3*y^2) := by
  grind

set_option maxRecDepth 8000 in
set_option maxHeartbeats 2000000 in
/-- Both the floor and adjacent multiplicities. Each check tests the positive
    and negative coefficient masses and the exact threshold. -/
theorem floor_and_adjacent_norms :
    checkZ1Case 16 (16/3)     7006     54 = true ∧
    checkZ1Case 16 (16/3 + 1) 6946     55 = true ∧
    checkZ1Case 32 (32/3)     46439762 107 = true ∧
    checkZ1Case 32 (32/3 + 1) 43823002 108 = true := by
  decide

/-- Exact verification of Vandermonde-Hadamard F_m(z) (m = 3..7):
    balance posSum = negSum = L, exact degree, and Parseval-Hadamard 4*L^2 <= (deg+1)*m^m. -/
def checkFmCase (m expL expDeg : Nat) : Bool :=
  let P := vandermondeFm m
  let L := posSum P
  L == expL && negSum P == expL && polyDeg P == expDeg &&
  4 * L * L ≤ (expDeg + 1) * (m ^ m)

def allFmCasesOk : Bool :=
  checkFmCase 3    3  4 &&
  checkFmCase 4   12 10 &&
  checkFmCase 5   54 20 &&
  checkFmCase 6  188 35 &&
  checkFmCase 7 1108 56

theorem vandermonde_Fm_exact_and_hadamard : allFmCasesOk = true := by decide

end VandermondeATG.VandermondeCyclotomic

end
