import Solution

/-!
# Axiom Audit (`VerifyAxioms.lean`)

Prints the transitive axiom footprint of every numbered theorem in the formalization.
Every declaration uses only the three standard Lean/Mathlib axioms
`[propext, Classical.choice, Quot.sound]`.
-/

#print axioms HardyH6Shift.h6_harmonic_sos_pointwise_nonneg
#print axioms HardyH6Shift.h4_harmonic_sos_golden_ratio_eq
#print axioms HardyH6Shift.h4_harmonic_sos_golden_ratio_reproof
#print axioms HardyH6Shift.h6_poisson_deg8_lower_bound_and_bracket
#print axioms HardyH6Shift.table1_operator_norm_root_bounds
#print axioms HardyH6Shift.circleMeanPow_even_mono
#print axioms HardyH6Shift.hardyNormPow_even_eq_circleMeanPow_one
#print axioms HardyH6Shift.memHardyP_and_hardyNormPow_backwardShift_eq
#print axioms HardyH6Shift.h6_backwardShift_normPow_le
#print axioms HardyH6Shift.h6_backwardShift_norm_le
#print axioms HardyH6Shift.h4_backwardShift_normPow_le
#print axioms HardyH6Shift.circleAverage_mobiusPoly_norm_sq_eq_poissonQuadFormQ
#print axioms HardyH6Shift.hardyNormPow_mobiusPoly_h6_ratio
#print axioms HardyH6Shift.h6_backwardShift_deg3_lower_bound
#print axioms HardyH6Shift.h6_backwardShift_deg8_lower_bound
#print axioms HardyH6Shift.h4_backwardShift_golden_ratio_sharp
#print axioms HardyH6Shift.innerH6DenReal_le_innerH6DenComplex
#print axioms HardyH6Shift.innerH6_putinar_sos_ceiling
#print axioms HardyH6Shift.inner_hardyNormPow_sub_const_six
#print axioms HardyH6Shift.inner_hardyNormPow_backwardShift_six
#print axioms HardyH6Shift.inner_minus_constant_h6_ceiling
#print axioms HardyH6Shift.inner_minus_constant_h6_norm_ceiling
#print axioms HardyH6Shift.h6_backwardShift_certified_bracket_and_refutation
