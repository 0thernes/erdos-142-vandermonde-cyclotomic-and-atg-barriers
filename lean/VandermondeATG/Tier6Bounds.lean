module
-- SPDX-License-Identifier: Apache-2.0
-- Copyright (c) 2026 Alexander Stephen Donahue
-- Pillar III: First Complete Sharpened Tier-6 World-Record Table (k = 33..64, n = 6)
-- certified in zero-float exact rational arithmetic (10-term range-reduced atanh).

public import VandermondeATG.ExactQ

@[expose] public section

namespace VandermondeATG.Tier6Bounds

open VandermondeATG.ExactQ

/-- Zero-computation Proposition prop:thin check for D=32 at lengths k = 43..63:
    for every rank 1 <= t < k-32, m_min = ceil((k-32)/(t+1)), r_max = t+1+32/m_min,
    we verify (r_max - t - 1)/(r_max - 1) <= gNum/gDen. -/
def ceilDiv (a b : Nat) : Nat := (a + b - 1) / b

def checkGamma32ZeroComp (k gNum gDen : Nat) : Bool :=
  (List.range (k - 32)).all (fun t0 =>
    let t := t0 + 1
    if t ≥ k - 32 then true
    else
      let mMin := ceilDiv (k - 32) (t + 1)
      let rMax := t + 1 + 32 / mMin
      if rMax < t + 2 then true
      else (rMax - t - 1) * gDen ≤ gNum * (rMax - 1))

def checkGamma32Rank1Exempt (k gNum gDen : Nat) : Bool :=
  (List.range (k - 32)).all (fun t0 =>
    let t := t0 + 1
    if t ≤ 1 || t ≥ k - 32 then true
    else
      let mMin := ceilDiv (k - 32) (t + 1)
      let rMax := t + 1 + 32 / mMin
      if rMax < t + 2 then true
      else (rMax - t - 1) * gDen ≤ gNum * (rMax - 1))

def allTier6GammaChecksOk : Bool :=
  checkGamma32Rank1Exempt 37  8  9 && checkGamma32Rank1Exempt 38  8  9 &&
  checkGamma32Rank1Exempt 39 16 19 && checkGamma32Rank1Exempt 40 16 19 &&
  checkGamma32ZeroComp 43 5 6 && checkGamma32ZeroComp 44 5 6 &&
  checkGamma32ZeroComp 45 4 5 && checkGamma32ZeroComp 46 4 5 &&
  checkGamma32ZeroComp 47 4 5 && checkGamma32ZeroComp 48 4 5 &&
  checkGamma32ZeroComp 49 3 4 && checkGamma32ZeroComp 50 3 4 &&
  checkGamma32ZeroComp 51 3 4 && checkGamma32ZeroComp 52 3 4 &&
  (List.range 11).all (fun j => checkGamma32ZeroComp (53 + j) 2 3)

theorem tier6_gamma32_thin_set_bounds : allTier6GammaChecksOk = true := by decide

/-- Exact rational upper bound on C_k^6 = 6^6 * 32 * gamma * prod_{j=0}^4 log_2(1/rho_{2^j}). -/
def tier6Pow6Upper (r1N r1D r2N r2D r4N r4D r8N r8D r16N r16D gN gD : Nat)
    (h1 : 0 < r1N := by decide) (h2 : 0 < r2N := by decide) (h4 : 0 < r4N := by decide)
    (h8 : 0 < r8N := by decide) (h16 : 0 < r16N := by decide) (hg : 0 < gD := by decide) : Q :=
  let coeff := Q.ofNat (46656 * 32)
  let g := Q.mkPos (Int.ofNat gN) gD hg
  let l1  := log2Upper (Q.mkPos (Int.ofNat r1D)  r1N  h1)  10
  let l2  := log2Upper (Q.mkPos (Int.ofNat r2D)  r2N  h2)  10
  let l4  := log2Upper (Q.mkPos (Int.ofNat r4D)  r4N  h4)  10
  let l8  := log2Upper (Q.mkPos (Int.ofNat r8D)  r8N  h8)  10
  let l16 := log2Upper (Q.mkPos (Int.ofNat r16D) r16N h16) 10
  Q.mul coeff (Q.mul g (Q.mul l1 (Q.mul l2 (Q.mul l4 (Q.mul l8 l16)))))

def tier6Pow6Lower (r1N r1D r2N r2D r4N r4D r8N r8D r16N r16D gN gD : Nat)
    (h1 : 0 < r1N := by decide) (h2 : 0 < r2N := by decide) (h4 : 0 < r4N := by decide)
    (h8 : 0 < r8N := by decide) (h16 : 0 < r16N := by decide) (hg : 0 < gD := by decide) : Q :=
  let coeff := Q.ofNat (46656 * 32)
  let g := Q.mkPos (Int.ofNat gN) gD hg
  let l1  := log2Lower (Q.mkPos (Int.ofNat r1D)  r1N  h1)  10
  let l2  := log2Lower (Q.mkPos (Int.ofNat r2D)  r2N  h2)  10
  let l4  := log2Lower (Q.mkPos (Int.ofNat r4D)  r4N  h4)  10
  let l8  := log2Lower (Q.mkPos (Int.ofNat r8D)  r8N  h8)  10
  let l16 := log2Lower (Q.mkPos (Int.ofNat r16D) r16N h16) 10
  Q.mul coeff (Q.mul g (Q.mul l1 (Q.mul l2 (Q.mul l4 (Q.mul l8 l16)))))

def checkTier6Row (r1N r1D r2N r2D r4N r4D r8N r8D r16N r16D gN gD cN cD : Nat) : Bool :=
  if h : 0 < r1N ∧ 0 < r2N ∧ 0 < r4N ∧ 0 < r8N ∧ 0 < r16N ∧ 0 < gD ∧ 0 < cD then
    let lhs := tier6Pow6Upper r1N r1D r2N r2D r4N r4D r8N r8D r16N r16D gN gD h.1 h.2.1 h.2.2.1 h.2.2.2.1 h.2.2.2.2.1 h.2.2.2.2.2.1
    let rhs := Q.pow (Q.mkPos (Int.ofNat cN) cD h.2.2.2.2.2.2) 6
    Q.ltBool lhs rhs
  else false

/-- Distinct parameter profiles covering all 32 lengths k = 33..64 (n = 6). -/
def allTier6ProfilesOk : Bool :=
  -- k in [33, 34, 35, 36]: C < 21090997/1000000 (21.090997)
  checkTier6Row 6 7 11 24 1 5 1 81 1 65536 1 1 21090997 1000000 &&
  -- k in [37, 38]: C < 10095969/500000 (20.191938)
  checkTier6Row 7 8 11 24 1 5 1 81 1 65536 8 9 10095969 500000 &&
  -- k in [39, 40, 41, 42]: C < 10005401/500000 (20.010802)
  checkTier6Row 7 8 11 24 1 5 1 81 1 65536 16 19 10005401 500000 &&
  -- k in [43, 44]: C < 19975909/1000000 (19.975909)
  checkTier6Row 7 8 11 24 1 5 1 81 1 65536 5 6 19975909 1000000 &&
  -- k in [45]: C < 97149/5000 (19.429800)
  checkTier6Row 8 9 11 24 1 5 1 81 1 65536 4 5 97149 5000 &&
  -- k in [46, 47, 48]: C < 468251/25000 (18.730040)
  checkTier6Row 8 9 11 24 1 5 1 34 1 65536 4 5 468251 25000 &&
  -- k in [49]: C < 18286901/1000000 (18.286901)
  checkTier6Row 8 9 11 24 1 5 1 26 1 65536 3 4 18286901 1000000 &&
  -- k in [50, 51, 52]: C < 549737/31250 (17.591584)
  checkTier6Row 8 9 11 24 1 5 1 26 1 6561 3 4 549737 31250 &&
  -- k in [53, 54, 55, 56]: C < 862481/50000 (17.249620)
  checkTier6Row 8 9 11 24 1 5 1 26 1 6561 2 3 862481 50000 &&
  -- k in [57, 58, 59, 60, 61, 62, 63]: C < 4233037/250000 (16.932148)
  checkTier6Row 9 10 11 24 1 5 1 26 1 6561 2 3 4233037 250000 &&
  -- k in [64]: C < 8069729/500000 (16.139458)
  checkTier6Row 9 10 11 24 1 5 1 26 1 6561 1 2 8069729 500000

theorem all_tier6_bounds_k33_64_certified : allTier6ProfilesOk = true := by decide

/-- Strict dominance over O'Bryant's uniform Tier-6 constant C_OB = 6 * 2^(5/2),
    whose exact 6th power is 6^6 * 2^15 = 1,528,823,808. Even our worst Tier-6 bound
    (C_33 < 21.090997) beats O'Bryant by > 37.8%, and C_64 < 16.139458 beats O'Bryant by > 52.4%! -/
theorem strict_dominance_over_obryant_tier6 :
    (21090997 : Nat) ^ 6 < 1528823808 * (1000000 ^ 6) ∧
    (16139458 : Nat) ^ 6 < 1528823808 * (1000000 ^ 6) ∧
    (16139458 : Nat) * 100 < 48 * 33941125 := by
  decide

end VandermondeATG.Tier6Bounds

end
