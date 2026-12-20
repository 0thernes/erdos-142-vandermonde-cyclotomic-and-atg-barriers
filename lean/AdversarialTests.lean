module
-- SPDX-License-Identifier: Apache-2.0
-- Copyright (c) 2026 Alexander Stephen Donahue
-- Kernel-proved adversarial refutations confirming tight certification margins.

public import VandermondeATG

@[expose] public section

namespace VandermondeATG.AdversarialTests

open VandermondeATG.ExactQ
open VandermondeATG.Tier6Bounds
open VandermondeATG.ATGSpectralBarriers

/-- The specific six-factor calculation for k = 64 exceeds this proposed value. -/
theorem refutes_over_tight_c64_target :
    Q.ltBool (Q.pow (Q.mkPos 16139 1000) 6)
      (tier6Pow6Lower 9 10 11 24 1 5 1 26 1 6561 1 2) = true := by
  decide

/-- The specific six-factor calculation for k = 33 exceeds this proposed value. -/
theorem refutes_over_tight_c33_target :
    Q.ltBool (Q.pow (Q.mkPos 21090 1000) 6)
      (tier6Pow6Lower 6 7 11 24 1 5 1 81 1 65536 1 1) = true := by
  decide

/-- Refutes 3-AP-freeness on {0, 1, 2, 4} (contains 3-AP 0, 1, 2!). -/
theorem refutes_3ap_containing_set :
    check3APFreeNullstellensatz [0, 1, 2, 4] = false := by
  decide

/-- Refutes non-coprime multiplier Phi_7 in D=8 p=7 peeling. -/
theorem refutes_non_coprime_phi7 :
    VandermondeATG.MultiplierPeeling.isCoprimeToPhiP
      (VandermondeATG.MultiplierPeeling.cycPoly 7) 7 = false := by
  decide

end VandermondeATG.AdversarialTests

end
