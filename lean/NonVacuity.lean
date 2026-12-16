module
-- SPDX-License-Identifier: Apache-2.0
-- Copyright (c) 2026 Alexander Stephen Donahue
-- Constructive non-vacuity witnesses confirming every core hypothesis is satisfiable.

public import VandermondeATG

@[expose] public section

namespace VandermondeATG.NonVacuity

open VandermondeATG.VandermondeCyclotomic
open VandermondeATG.MultiplierPeeling
open VandermondeATG.ATGSpectralBarriers

theorem nonvac_pythagorean_rectangle_k4 :
    let P : Int := 14
    let ef : Int := 10
    let D1 : Int := 7
    let D2 : Int := 3
    2 * D1 = P ∧ 3 * D1 + D2 = P + ef ∧ P < 2 * ef ∧
    (6 : Int) + 8 + 10 = 3 * D1 + D2 ∧ D1 < max (6 : Int) (max 8 10) := by
  decide

theorem nonvac_ap_and_non_ap_telescope :
    quadStepDeviationSum (fun i => 3 + 5 * Int.ofNat i) 5 4 = 0 ∧
    quadStepDeviationSum (fun i => Int.ofNat (i * i)) 1 4 > 0 := by
  decide

theorem nonvac_dual_hypotheses :
    let ws : List Int := [1, -1, 1, -1]
    let xs : List Int := [0, 3, 1, 2]
    posWeightSum ws = negWeightSum ws ∧ posWeightSum ws < 3 ∧
    (∀ x ∈ xs, 0 ≤ x ∧ x < 5) := by
  decide

end VandermondeATG.NonVacuity

end
