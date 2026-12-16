module
-- SPDX-License-Identifier: Apache-2.0
-- Copyright (c) 2026 Alexander Stephen Donahue
-- Exact zero-float rational arithmetic (no auto-gcd for fast kernel / con-ron evaluation)
-- plus 10-term range-reduced atanh bounds for ln(x) and log_2(x).

@[expose] public section

namespace VandermondeATG.ExactQ

/-- Exact positive-denominator rational (unreduced to avoid kernel Nat.gcd blowup). -/
structure Q where
  num : Int
  den : Nat
  den_pos : 0 < den

def Q.ofInt (n : Int) : Q := ⟨n, 1, Nat.zero_lt_one⟩
def Q.ofNat (n : Nat) : Q := ⟨Int.ofNat n, 1, Nat.zero_lt_one⟩

def Q.mkPos (n : Int) (d : Nat) (h : 0 < d := by decide) : Q := ⟨n, d, h⟩

def Q.add (a b : Q) : Q :=
  ⟨a.num * Int.ofNat b.den + b.num * Int.ofNat a.den, a.den * b.den, Nat.mul_pos a.den_pos b.den_pos⟩

def Q.sub (a b : Q) : Q :=
  ⟨a.num * Int.ofNat b.den - b.num * Int.ofNat a.den, a.den * b.den, Nat.mul_pos a.den_pos b.den_pos⟩

def Q.mul (a b : Q) : Q :=
  ⟨a.num * b.num, a.den * b.den, Nat.mul_pos a.den_pos b.den_pos⟩

def Q.neg (a : Q) : Q := ⟨-a.num, a.den, a.den_pos⟩

def Q.pow (a : Q) : Nat → Q
  | 0 => Q.ofNat 1
  | n + 1 => Q.mul a (Q.pow a n)

def Q.ltBool (a b : Q) : Bool :=
  decide (a.num * Int.ofNat b.den < b.num * Int.ofNat a.den)

def Q.leBool (a b : Q) : Bool :=
  decide (a.num * Int.ofNat b.den ≤ b.num * Int.ofNat a.den)

def Q.eqBool (a b : Q) : Bool :=
  decide (a.num * Int.ofNat b.den = b.num * Int.ofNat a.den)

/-- Positive-rational division a / b assuming b.num > 0. -/
def Q.divPos (a b : Q) : Q :=
  if h : 0 < b.num.toNat then
    ⟨a.num * Int.ofNat b.den, a.den * b.num.toNat, Nat.mul_pos a.den_pos h⟩
  else Q.ofNat 0

/-- Partial sum 2 * sum_{j=0}^{N-1} t^{2j+1} / (2j+1) for t = (m-1)/(m+1) in [0, 1/3]. -/
def atanhLoop (t2 : Q) : Nat → Nat → Q → Q → Q
  | 0, _, _, acc => acc
  | n + 1, j, p, acc =>
      let term : Q := ⟨p.num, p.den * (2 * j + 1), Nat.mul_pos p.den_pos (Nat.succ_pos _)⟩
      atanhLoop t2 n (j + 1) (Q.mul p t2) (Q.add acc term)

/-- Exact rational (lo, hi) enclosure of ln(m) for 1 <= m <= 2 via N-term atanh series.
    Remainder bound: 2 * t^{2N+1} / ((2N+1) * (1 - t^2)) where t = (m-1)/(m+1) in [0, 1/3]. -/
def lnUnitBounds (m : Q) (N : Nat := 10) : Q × Q :=
  let one := Q.ofNat 1
  let two := Q.ofNat 2
  let numT := Q.sub m one
  let denT := Q.add m one
  let t := Q.divPos numT denT
  let t2 := Q.mul t t
  let s := atanhLoop t2 N 0 t (Q.ofNat 0)
  let lo := Q.mul two s
  let pN := Q.mul t (Q.pow t2 N)
  let oneMinusT2 := Q.sub one t2
  let denomRem := Q.mul (Q.ofNat (2 * N + 1)) oneMinusT2
  let rem := Q.divPos (Q.mul two pN) denomRem
  (lo, Q.add lo rem)

/-- Range-reduce x >= 1 to x = 2^e * m with 1 <= m < 2 (fuel-bounded). -/
def reducePow2 : Nat → Nat → Q → Nat × Q
  | 0, e, m => (e, m)
  | fuel + 1, e, m =>
      if Q.leBool (Q.ofNat 2) m then
        reducePow2 fuel (e + 1) ⟨m.num, m.den * 2, Nat.mul_pos m.den_pos (by decide)⟩
      else
        (e, m)

/-- Exact rational (lo, hi) enclosure of ln(x) for x >= 1 (10-term atanh gives ~10^-11 accuracy). -/
def lnBounds (x : Q) (N : Nat := 10) : Q × Q :=
  if Q.eqBool x (Q.ofNat 1) then (Q.ofNat 0, Q.ofNat 0)
  else
    let (ln2Lo, ln2Hi) := lnUnitBounds (Q.ofNat 2) N
    let (e, m) := reducePow2 32 0 x
    let (mLo, mHi) := lnUnitBounds m N
    (Q.add (Q.mul (Q.ofNat e) ln2Lo) mLo, Q.add (Q.mul (Q.ofNat e) ln2Hi) mHi)

/-- Rigorous exact rational UPPER bound on log_2(x) for x >= 1: lnHi(x) / lnLo(2). -/
def log2Upper (x : Q) (N : Nat := 10) : Q :=
  if Q.eqBool x (Q.ofNat 1) then Q.ofNat 0
  else
    let (_, lnxHi) := lnBounds x N
    let (ln2Lo, _) := lnUnitBounds (Q.ofNat 2) N
    Q.divPos lnxHi ln2Lo

/-- Rigorous exact rational LOWER bound on log_2(x) for x >= 1: lnLo(x) / lnHi(2). -/
def log2Lower (x : Q) (N : Nat := 10) : Q :=
  if Q.eqBool x (Q.ofNat 1) then Q.ofNat 0
  else
    let (lnxLo, _) := lnBounds x N
    let (_, ln2Hi) := lnUnitBounds (Q.ofNat 2) N
    Q.divPos lnxLo ln2Hi

end VandermondeATG.ExactQ

end
