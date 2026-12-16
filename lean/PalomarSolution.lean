module
-- SPDX-License-Identifier: Apache-2.0
-- Copyright (c) 2026 Alexander Stephen Donahue

public import Solution

@[expose] public section

namespace VandermondeATG.Palomar

open VandermondeATG.Challenge

theorem target_repeated_root_and_vandermonde_tower : T1_Prop :=
  Solution.t1_repeated_root_and_vandermonde_tower

theorem target_one_poly_peeling_and_d8_d16_duals : T2_Prop :=
  Solution.t2_one_poly_peeling_and_d8_d16_duals

theorem target_first_complete_tier6_world_records : T3_Prop :=
  Solution.t3_first_complete_tier6_world_records

theorem target_rankin_code_spectral_width_and_k4_nogo : T4_Prop :=
  Solution.t4_rankin_code_spectral_width_and_k4_nogo

theorem target_quadratic_kAP_telescope_and_detour_rigidity : T5_Prop :=
  Solution.t5_quadratic_kAP_telescope_and_detour_rigidity

theorem target_sac_scale_window_and_nullstellensatz : T6_Prop :=
  Solution.t6_sac_scale_window_and_nullstellensatz

end VandermondeATG.Palomar

end
