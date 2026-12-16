module
-- SPDX-License-Identifier: Apache-2.0
-- Copyright (c) 2026 Alexander Stephen Donahue
-- Pillar II: Universal Integer Dual Contradiction Principle, All 7 Non-Unimodular
-- One-Polynomial Multiplier Peels (D=8 & D=16), All 25 D=8 p=5 Higher-Power Sliced Duals,
-- and the Single Universal Shift-Invariant D=16 p=3 Dual (ratio = 1/6561 at k >= 50).

public import VandermondeATG.VandermondeCyclotomic

@[expose] public section

namespace VandermondeATG.MultiplierPeeling

open VandermondeATG.VandermondeCyclotomic

/-- Universal Integer Dual Contradiction Principle (zero axioms):
    If a dual vector w has positive sum Wp, negative magnitude sum Wp,
    and every x_i satisfies 0 <= x_i < B, then |sum w_i x_i| < Wp * B.
    Hence if |sum w_i x_i| >= M * B with Wp <= M, contradiction! -/
def weightedSum : List Int → List Int → Int
  | [], _ => 0
  | _, [] => 0
  | w :: ws, x :: xs => w * x + weightedSum ws xs

def posWeightSum : List Int → Int
  | [] => 0
  | w :: ws => (if w > 0 then w else 0) + posWeightSum ws

def negWeightSum : List Int → Int
  | [] => 0
  | w :: ws => (if w < 0 then -w else 0) + negWeightSum ws

private theorem posWeightSum_nonneg (ws : List Int) : 0 ≤ posWeightSum ws := by
  induction ws with
  | nil => decide
  | cons a as ih => simp only [posWeightSum]; split <;> omega

private theorem negWeightSum_nonneg (ws : List Int) : 0 ≤ negWeightSum ws := by
  induction ws with
  | nil => decide
  | cons a as ih => simp only [negWeightSum]; split <;> omega

private theorem weightedSum_bounds (ws xs : List Int) (B : Int) (hB : 0 < B)
    (hxs : ∀ x ∈ xs, 0 ≤ x ∧ x < B) :
    -(negWeightSum ws * B) ≤ weightedSum ws xs ∧ weightedSum ws xs ≤ posWeightSum ws * B := by
  induction ws generalizing xs with
  | nil => simp [weightedSum, posWeightSum, negWeightSum]
  | cons w wt ih =>
      cases xs with
      | nil =>
          simp only [weightedSum, posWeightSum, negWeightSum]
          have hp := posWeightSum_nonneg wt
          have hn := negWeightSum_nonneg wt
          have h1 : 0 ≤ (if w > 0 then w else 0) + posWeightSum wt := by split <;> omega
          have h2 : 0 ≤ (if w < 0 then -w else 0) + negWeightSum wt := by split <;> omega
          have hm1 : 0 ≤ ((if w > 0 then w else 0) + posWeightSum wt) * B := Int.mul_nonneg h1 (by omega)
          have hm2 : 0 ≤ ((if w < 0 then -w else 0) + negWeightSum wt) * B := Int.mul_nonneg h2 (by omega)
          omega
      | cons x xt =>
          have hx : 0 ≤ x ∧ x < B := hxs x (by simp)
          have htail := ih xt (fun y hy => hxs y (by simp [hy]))
          simp only [weightedSum, posWeightSum, negWeightSum]
          rw [Int.add_mul, Int.add_mul]
          have hlow : -((if w < 0 then -w else 0) * B) ≤ w * x := by
            split
            · have hle : (-w) * x ≤ (-w) * B := Int.mul_le_mul_of_nonneg_left (by omega) (by omega)
              have h2 : (-w) * x = -(w * x) := Int.neg_mul w x
              have h3 : (-w) * B = -(w * B) := Int.neg_mul w B
              omega
            · have hge : 0 ≤ w * x := Int.mul_nonneg (by omega) hx.1
              simp only [Int.zero_mul]
              omega
          have hhigh : w * x ≤ (if w > 0 then w else 0) * B := by
            split
            · exact Int.mul_le_mul_of_nonneg_left (by omega) (by omega)
            · have hle : w * x ≤ 0 := Int.mul_nonpos_of_nonpos_of_nonneg (by omega) hx.1
              simp only [Int.zero_mul]
              omega
          omega

theorem dual_strict_contradiction_principle (ws xs : List Int) (B M : Int) (hB : 0 < B)
    (hbal : posWeightSum ws = negWeightSum ws) (hcap : posWeightSum ws < M)
    (hxs : ∀ x ∈ xs, 0 ≤ x ∧ x < B) :
    ¬ (M * B ≤ weightedSum ws xs ∨ weightedSum ws xs ≤ -(M * B)) := by
  have hb := weightedSum_bounds ws xs B hB hxs
  have hlt : posWeightSum ws * B < M * B := Int.mul_lt_mul_of_pos_right hcap hB
  rw [← hbal] at hb
  omega

/-- Cyclotomic polynomials Phi_q(z) for q in {2, 3, 4, 5, 6, 7, 11, 13}. -/
def cycPoly : Nat → Poly
  | 2  => [1, 1]
  | 3  => [1, 1, 1]
  | 4  => [1, 0, 1]
  | 5  => [1, 1, 1, 1, 1]
  | 6  => [1, -1, 1]
  | 7  => [1, 1, 1, 1, 1, 1, 1]
  | 11 => [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1]
  | 13 => [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1]
  | _  => [1]

def qPoly (D : Nat) (ps : List Nat) : Poly :=
  ps.foldl (fun acc p => polyMul acc (cycPoly p)) (polyPow [-1, 1] (D + 1))

def hFromFactors (qs : List Nat) : Poly :=
  qs.foldl (fun acc q => polyMul acc (cycPoly q)) [1]

/-- Exact polynomial remainder mod monic Phi_p(z) = 1 + z + ... + z^{p-1} over Z:
    since Phi_p is monic and irreducible over Q, Phi_p divides H iff rem == 0! -/
def trimPoly (p : Poly) : Poly :=
  (p.reverse.dropWhile (· == 0)).reverse

def remModPhiPLoop (p : Nat) : Nat → Poly → Poly
  | 0, r => r
  | fuel + 1, r =>
      let rt := trimPoly r
      if rt.length < p then rt
      else
        let lead := rt.getLast!
        let sh := rt.length - p
        let sub := List.replicate sh (0 : Int) ++ List.replicate p (-lead)
        remModPhiPLoop p fuel (trimPoly (polyAdd rt sub))

def isCoprimeToPhiP (H : Poly) (p : Nat) : Bool :=
  !(remModPhiPLoop p (H.length + 2) H).all (· == 0)

def checkOnePolyPeel (D : Nat) (prev : List Nat) (p : Nat) (Hfacs : List Nat) (expL expK : Nat) : Bool :=
  let H := hFromFactors Hfacs
  let W := polyMul H (qPoly D prev)
  isCoprimeToPhiP H p && posSum W == expL && negSum W == expL && (polyDeg W + (p - 1)) == expK

def all7OnePolyPeelsOk : Bool :=
  checkOnePolyPeel 8 [2, 3, 5, 7, 11] 13 [2, 3, 4] 16 49 &&
  checkOnePolyPeel 8 [2, 3, 5, 7] 11 [2, 2, 3, 3, 4, 6] 16 42 &&
  checkOnePolyPeel 8 [2, 3, 5] 7 [2, 2, 3, 4] 21 28 &&
  checkOnePolyPeel 8 [2, 3] 5 [2, 2, 3, 4, 7] 30 28 &&
  checkOnePolyPeel 16 [2, 3, 5, 7] 11 [2, 2, 2, 3, 3, 4] 424 49 &&
  checkOnePolyPeel 16 [2, 3, 5] 7 [2, 2, 2, 2, 2, 3, 3, 4, 4, 5] 330 47 &&
  checkOnePolyPeel 16 [2, 3] 5 [2, 2, 2, 2, 2, 2, 3, 3, 4, 4] 749 38

theorem all_7_one_poly_peels_and_coprimality : all7OnePolyPeelsOk = true := by decide

/-- D=8 higher-power slicer Q_b8 = (z-1)^9 * (z+1)^2 * Phi_3(z)^2 (L = 38 < 2*26). -/
def d8SlicerPoly : Poly :=
  polyMul (polyPow [-1, 1] 9) (polyMul (polyPow [1, 1] 2) (polyPow [1, 1, 1] 2))

theorem d8_slicer_norm_38 : posSum d8SlicerPoly = 38 ∧ negSum d8SlicerPoly = 38 := by decide

def dotPeriodic (H : Poly) (a : List Int) (p sh : Nat) : Int :=
  let rec go : Nat → Poly → Int
    | _, [] => 0
    | j, h :: hs => h * (a.getD ((j + sh) % p) 0) + go (j + 1) hs
  go 0 H

def checkSlicedDual (Qsl : Poly) (a : List Int) (p sh k capDen : Nat) (H : Poly) : Bool :=
  let W := polyMul H Qsl
  let wp := posSum W
  let wn := negSum W
  let dot := dotPeriodic H a p sh
  W.length ≤ k && wp == wn && wp > 0 && dot * Int.ofNat capDen ≥ Int.ofNat wp

def d8p5DualTable : List (List Int × List Poly) := [
  ([-1, -1, 0, 1, 1], [[0, 0, -1, -7, -20, -43, -77, -124, -183, -250, -320, -390, -449, -496, -523, -528, -511, -477, -426, -372, -317, -260, -209, -162, -118, -80, -51, -26, -11, -3, -1, 0, 0, 0], [0, 0, 0, 0, 0, 0, 0, -1, -3, -7, -13, -22, -33, -43, -52, -54, -47, -31, -6, 25, 60, 94, 123, 141, 148, 141, 122, 93, 62, 32, 12, 2, 0, 0], [0, -2, -6, -14, -27, -46, -73, -108, -150, -196, -245, -292, -334, -368, -391, -401, -396, -380, -353, -317, -274, -229, -183, -140, -102, -70, -45, -27, -15, -8, -3, -1, 0, 0], [0, 1, 3, 11, 25, 49, 78, 115, 158, 204, 255, 312, 367, 422, 474, 508, 526, 522, 494, 448, 389, 319, 249, 183, 124, 77, 43, 20, 7, 1, 0, 0, 0, 0], [0, 0, 0, 0, 0, -1, -2, -5, -10, -19, -32, -50, -71, -96, -127, -160, -196, -226, -247, -256, -251, -233, -206, -172, -134, -98, -66, -40, -21, -9, -3, -1, 0, 0]]),
  ([-1, -1, 1, 0, 1], [[0, 0, 0, -2, -6, -12, -17, -22, -26, -28, -28, -24, -16, -8, 0, 8, 12, 15, 15, 13, 9, 6, 3, 1, 0, 0, 0, 1, 1, 1, 0, 0, 0, 0], [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, -1, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1, 1, 1, 1, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, -1, -1, 0, -1, 0, -1, -1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, -1, -1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, -1, 0, 4, 11, 21, 36, 54, 78, 108, 139, 171, 202, 228, 249, 261, 262, 252, 232, 204, 171, 136, 102, 72, 47, 28, 14, 6, 2, 0]]),
  ([-1, 0, 0, 0, 1], [[100, 499, 1421, 3314, 6610, 11684, 18957, 28636, 40553, 54498, 69829, 85633, 100915, 114629, 125523, 132857, 135952, 134506, 128669, 119016, 106178, 91358, 75588, 59935, 45340, 32588, 21994, 13837, 7972, 4111, 1802, 644, 136, 0], [0, -132, -631, -1769, -4042, -7846, -13634, -21689, -32169, -44806, -59302, -74893, -90665, -105560, -118566, -128475, -134646, -136472, -133773, -126793, -116179, -102626, -87379, -71478, -55959, -41758, -29567, -19622, -12123, -6872, -3454, -1483, -521, -104], [0, 21, 105, 358, 989, 2252, 4531, 8234, 13692, 21161, 30610, 41710, 53797, 65947, 77115, 86107, 92018, 94206, 92379, 86723, 77841, 66597, 54078, 41462, 29784, 19811, 12032, 6528, 2989, 1119, 267, 0, 0, 0], [0, 0, 0, 0, -264, -1099, -2913, -6297, -11435, -18510, -27251, -37005, -46923, -55962, -63063, -67519, -68890, -67100, -62466, -55723, -47542, -38805, -30267, -22473, -15815, -10530, -6563, -3819, -2050, -1001, -434, -157, -46, -9], [0, 0, 0, -54, -267, -769, -1769, -3443, -5988, -9492, -13985, -19308, -25234, -31373, -37262, -42379, -46281, -48507, -48838, -47209, -43751, -38791, -32832, -26405, -20073, -14330, -9490, -5728, -3091, -1429, -517, -152, -30, 0]]),
  ([-1, 0, 0, 1, 0], [[9, 43, 7, -95, -409, -1081, -2221, -3933, -6406, -9505, -13225, -17399, -21685, -25682, -29149, -31485, -32526, -32228, -30541, -27688, -24092, -19965, -15738, -11786, -8285, -5410, -3286, -1803, -876, -397, -165, -60, -18, -4], [0, -146, -728, -1927, -4099, -7698, -12752, -19396, -27699, -37042, -46882, -56718, -65364, -71990, -76223, -77190, -74831, -69828, -62378, -53299, -43715, -34139, -25230, -17728, -11632, -7015, -3922, -1961, -816, -340, -123, -36, -7, 0], [0, 0, 29, 147, 433, 1054, 2212, 4141, 7113, 11358, 16932, 23683, 30976, 38231, 44650, 49141, 51296, 50870, 47755, 42671, 36273, 29169, 22215, 15980, 10705, 6642, 3778, 1878, 790, 272, 52, 0, 0, 0], [0, 0, 30, 90, 210, 427, 756, 1206, 1822, 2557, 3395, 4306, 5204, 5990, 6637, 7007, 7071, 6859, 6369, 5646, 4812, 3900, 2995, 2184, 1490, 933, 542, 281, 125, 53, 22, 8, 2, 0], [0, 15, 77, 232, 571, 1216, 2320, 4023, 6422, 9571, 13364, 17575, 21854, 25674, 28454, 29732, 29215, 27208, 23899, 19779, 15412, 11257, 7580, 4718, 2651, 1286, 522, 170, 15, 1, 0, 0, 0, 0]]),
  ([-1, 0, 1, -1, 1], [[0, 0, -184, -550, -1278, -2579, -4512, -7054, -10360, -13896, -17403, -20505, -22789, -24040, -24113, -23152, -21300, -18838, -16037, -13151, -10360, -7856, -5695, -3938, -2581, -1593, -903, -474, -216, -81, -22, -2, 5, 0], [0, -4, -19, -64, -177, -409, -839, -1569, -2710, -4392, -6702, -9654, -13116, -16679, -20115, -22700, -24103, -24301, -23174, -20883, -17907, -14506, -11037, -7950, -5354, -3347, -1987, -1135, -597, -332, -158, -62, -19, 0], [-12, -60, -204, -565, -1149, -2135, -3543, -5362, -7533, -9974, -12252, -14216, -15418, -15891, -15406, -14466, -13090, -11493, -9829, -8312, -6779, -5505, -4361, -3365, -2511, -1857, -1246, -828, -501, -268, -116, -59, 0, 0], [0, 0, -16, -82, -278, -671, -1362, -2357, -3488, -4629, -5381, -5406, -4697, -2827, -93, 3090, 6466, 9591, 11898, 13414, 13900, 13393, 12153, 10420, 8321, 6291, 4428, 2851, 1679, 904, 387, 146, 43, 0], [0, 0, 0, -4, -19, -65, -178, -402, -803, -1448, -2383, -3610, -5033, -6573, -8092, -9362, -10300, -10789, -10752, -10236, -9309, -8054, -6636, -5191, -3815, -2627, -1680, -973, -503, -233, -84, -25, -5, 0]])
]

def all25D8p5DualsOk : Bool :=
  d8p5DualTable.length == 5 &&
  d8p5DualTable.all (fun (a, hs) =>
    hs.length == 5 &&
    (List.range 5).all (fun sh => checkSlicedDual d8SlicerPoly a 5 sh 49 26 (hs.getD sh [])))

theorem d8_p5_all_25_sliced_duals_k49 : all25D8p5DualsOk = true := by decide

/-- D=16 higher-power slicer Q_b16 = (z-1)^17 * (z+1)^3 (L = 9622 < 2*6561) and
    SINGLE universal shift-invariant polynomial H16 (len(W) = 47 <= 48, ALL 3 shifts fit in k=50!). -/
def d16SlicerPoly : Poly :=
  polyMul (polyPow [-1, 1] 17) (polyPow [1, 1] 3)

def d16UniversalH : Poly := [191593188008152953529720, 2682304632114141349416080, 8474921408180925599918909, 0, -22145612813127747311111552, 0, 0, -78972414434136728576753256, 0, 0, -297575810076198385594546002, 0, 0, -1145684486041045945127034840, 0, 723195414832605005392562052, 0, 0, 180822286933532833776381036, 0, 0, 49960163256751392489529192, 0, -14480848959541612000952434, 0, 2112611764237178839143080, 336097326128642088045490]

def checkD16Universal : Bool :=
  let W := polyMul d16UniversalH d16SlicerPoly
  let wp := posSum W
  let wn := negSum W
  let dot := dotPeriodic d16UniversalH [1, -1, 0] 3 0
  posSum d16SlicerPoly == 9622 && negSum d16SlicerPoly == 9622 &&
  W.length + 2 ≤ 50 && wp == wn && wp > 0 && dot * 6561 == Int.ofNat wp

theorem d16_p3_universal_dual_6561_k50 : checkD16Universal = true := by decide

end VandermondeATG.MultiplierPeeling

end
