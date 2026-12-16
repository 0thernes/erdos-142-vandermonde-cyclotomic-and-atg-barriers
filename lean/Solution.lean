module
-- SPDX-License-Identifier: Apache-2.0
-- Copyright (c) 2026 Alexander Stephen Donahue

public import Challenge

@[expose] public section

namespace Solution

open VandermondeATG.Challenge
open VandermondeATG.VandermondeCyclotomic
open VandermondeATG.MultiplierPeeling
open VandermondeATG.Tier6Bounds
open VandermondeATG.ATGSpectralBarriers

theorem t1_repeated_root_and_vandermonde_tower : T1_Prop :=
  ⟨optimal_third_mult_fits_4D, repeated_root_z1_norms_exact, vandermonde_Fm_exact_and_hadamard,
   vandermonde_asymptotic_exponent_beats_obryant⟩

theorem t2_one_poly_peeling_and_d8_d16_duals : T2_Prop :=
  ⟨dual_strict_contradiction_principle, all_7_one_poly_peels_and_coprimality,
   d8_p5_all_25_sliced_duals_k49, d16_p3_universal_dual_6561_k50⟩

theorem t3_first_complete_tier6_world_records : T3_Prop :=
  ⟨tier6_gamma32_thin_set_bounds, all_tier6_bounds_k33_64_certified,
   strict_dominance_over_obryant_tier6⟩

theorem t4_rankin_code_spectral_width_and_k4_nogo : T4_Prop :=
  ⟨universal_pairwise_order_statistic_identity, rankin_code_reed_solomon_duality,
   k4_matching_euclidean_nogo_wall, convex_quadrilateral_spectral_law, convex_pentagon_spectral_law⟩

theorem t5_quadratic_kAP_telescope_and_detour_rigidity : T5_Prop :=
  ⟨fun a v n => ⟨universal_quadratic_kAP_telescope a v n, quadStepDeviationSum_eq_zero_iff a v n⟩,
   two_phase_detour_exact, noisy_capset_rigidity_nonvanishing⟩

theorem t6_sac_scale_window_and_nullstellensatz : T6_Prop :=
  ⟨sac_scale_window_I28_enclosed, two_leaf_T_over_3_conservation,
   weak_nullstellensatz_obstruction, stanley4_nullstellensatz_3ap_free⟩

end Solution

end
