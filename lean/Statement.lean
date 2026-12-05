import Mathlib.Analysis.Complex.MeanValue
import Mathlib.Analysis.Complex.Poisson
import Mathlib.Analysis.Complex.RemovableSingularity
import Mathlib.Analysis.SpecialFunctions.Pow.Real
import Mathlib.MeasureTheory.Integral.CircleAverage
import Mathlib.MeasureTheory.Integral.Prod
import Mathlib.Tactic
import HardyH6Shift.Defs

/-!
# Proof-Free Theorem Specification (`Statement.lean`)

Exact theorem statements corresponding to every numbered result in the manuscript,
paired with `Solution.lean` via `comparator.json`. Contains no proofs (`sorry` only),
enabling independent human auditing of all statements and verification of statement/definition
equality by `lake comparator`, `nanoda_bin`, `con-ron`, `con-leche`, and `lean4lean`.
-/

namespace HardyH6Shift

theorem h6_harmonic_sos_pointwise_nonneg (x y : ℝ) :
    0 ≤ ((4088731 : ℝ) / 1000000) * (x ^ 2 + y ^ 2) ^ 3
        - ((x - 1) ^ 2 + y ^ 2) ^ 3
        - h6HarmonicPoly x y := by
  sorry

theorem h4_harmonic_sos_golden_ratio_eq (φ x y : ℝ) (hφ_eq : φ ^ 2 = φ + 1) :
    φ * (x ^ 2 + y ^ 2) ^ 2 - ((x - 1) ^ 2 + y ^ 2) ^ 2
      - ((8 * φ + 4) * (x - 1) - 2 * (φ + 1) * ((x - 1) ^ 2 - y ^ 2)) =
    (φ - 1) * (x ^ 2 + y ^ 2 + 2 * φ * x - (3 * φ + 1)) ^ 2 := by
  sorry

theorem h4_harmonic_sos_golden_ratio_reproof (φ x y : ℝ)
    (hφ_eq : φ ^ 2 = φ + 1) (hφ_gt : 1 < φ) :
    0 ≤ φ * (x ^ 2 + y ^ 2) ^ 2 - ((x - 1) ^ 2 + y ^ 2) ^ 2
        - ((8 * φ + 4) * (x - 1) - 2 * (φ + 1) * ((x - 1) ^ 2 - y ^ 2)) := by
  sorry

theorem h6_poisson_deg8_lower_bound_and_bracket :
    let c3 : List ℚ := [-8 / 25, 1, -1 / 10, 1 / 20]
    let c8 : List ℚ :=
      [-1621 / 5000, 1, -1003 / 10000, 493 / 10000, 7 / 5000, 41 / 10000,
        1 / 1000, 3 / 5000, 3 / 10000]
    let lb6 : ℚ := 4087914116330 / 1000000000000
    let ub6 : ℚ := 4088731 / 1000000
    let lbNorm : ℚ := 1264494546052 / 1000000000000
    let ubNorm : ℚ := 1264536656320 / 1000000000000
    408720971 / 100000000 < h6PoissonRatioQ (9 / 10) c3 ∧
    lb6 < h6PoissonRatioQ (9 / 10) c8 ∧
    lbNorm ^ 6 < lb6 ∧
    ub6 < ubNorm ^ 6 ∧
    (ubNorm - lbNorm) / lbNorm < 334 / 10000000 := by
  sorry

theorem table1_operator_norm_root_bounds :
    ((12644582 : ℝ) / 10000000) ^ 6 < (408720971 : ℝ) / 100000000 ∧
    ((407 : ℝ) / 100) < ((12635694 : ℝ) / 10000000) ^ 6 ∧
    ((11278384 : ℝ) / 10000000) ^ 4 < (1 + Real.sqrt 5) / 2 ∧
    (1 + Real.sqrt 5) / 2 < ((11278385 : ℝ) / 10000000) ^ 4 := by
  sorry

theorem circleMeanPow_even_mono {f : ℂ → ℂ} (hf : DifferentiableOn ℂ f (Metric.ball 0 1))
    (m : ℕ) {r R : ℝ} (hr : 0 ≤ r) (hrR : r ≤ R) (hR1 : R < 1) :
    circleMeanPow f (2 * m) r ≤ circleMeanPow f (2 * m) R := by
  sorry

theorem hardyNormPow_even_eq_circleMeanPow_one {f : ℂ → ℂ} (m : ℕ)
    (hf : DiffContOnCl ℂ f (Metric.ball 0 1)) :
    MemHardyP (2 * m) f ∧ hardyNormPow (2 * m) f = circleMeanPow f (2 * m) 1 := by
  sorry

theorem memHardyP_and_hardyNormPow_backwardShift_eq {m : ℕ} (hm : 1 ≤ m)
    {f : ℂ → ℂ} (hf : MemHardyP (2 * m) f) :
    MemHardyP (2 * m) (fun z => f z - f 0) ∧
    MemHardyP (2 * m) (backwardShift f) ∧
    hardyNormPow (2 * m) (backwardShift f) = hardyNormPow (2 * m) (fun z => f z - f 0) := by
  sorry

theorem h6_backwardShift_normPow_le {f : ℂ → ℂ} (hf : MemHardyP 6 f) :
    hardyNormPow 6 (backwardShift f) ≤ ((4088731 : ℝ) / 1000000) * hardyNormPow 6 f := by
  sorry

theorem h6_backwardShift_norm_le {f : ℂ → ℂ} (hf : MemHardyP 6 f) :
    hardyNorm 6 (backwardShift f) ≤
      ((1264536656320 : ℝ) / 1000000000000) * hardyNorm 6 f := by
  sorry

theorem h4_backwardShift_normPow_le {f : ℂ → ℂ} (hf : MemHardyP 4 f) :
    hardyNormPow 4 (backwardShift f) ≤ ((1 + Real.sqrt 5) / 2) * hardyNormPow 4 f := by
  sorry

theorem circleAverage_mobiusPoly_norm_sq_eq_poissonQuadFormQ
    (a : ℚ) (ha : |(a : ℝ)| < 1) (q : List ℚ) :
    Real.circleAverage (fun z => ‖mobiusPoly (a : ℝ) q z‖ ^ 2) 0 1 =
      (poissonQuadFormQ a q : ℝ) := by
  sorry

theorem hardyNormPow_mobiusPoly_h6_ratio (a : ℚ) (ha : |(a : ℝ)| < 1) (c0 : ℚ) (rest : List ℚ) :
    let c := c0 :: rest
    let f0 := polyEvalQ a c
    let g := (c0 - f0) :: rest
    MemHardyP 6 (mobiusPoly (a : ℝ) c) ∧
    hardyNormPow 6 (mobiusPoly (a : ℝ) c) =
      (poissonQuadFormQ a (polyMulQ (polyMulQ c c) c) : ℝ) ∧
    hardyNormPow 6 (backwardShift (mobiusPoly (a : ℝ) c)) =
      (poissonQuadFormQ a (polyMulQ (polyMulQ g g) g) : ℝ) ∧
    hardyNormPow 6 (backwardShift (mobiusPoly (a : ℝ) c)) /
      hardyNormPow 6 (mobiusPoly (a : ℝ) c) = (h6PoissonRatioQ a c : ℝ) := by
  sorry

theorem h6_backwardShift_deg3_lower_bound :
    MemHardyP 6 h6Deg3Witness ∧
    0 < hardyNormPow 6 h6Deg3Witness ∧
    ((408720971 : ℝ) / 100000000) * hardyNormPow 6 h6Deg3Witness <
      hardyNormPow 6 (backwardShift h6Deg3Witness) ∧
    ((12644582 : ℝ) / 10000000) * hardyNorm 6 h6Deg3Witness <
      hardyNorm 6 (backwardShift h6Deg3Witness) := by
  sorry

theorem h6_backwardShift_deg8_lower_bound :
    MemHardyP 6 h6Deg8Witness ∧
    0 < hardyNormPow 6 h6Deg8Witness ∧
    ((4087914116330 : ℝ) / 1000000000000) * hardyNormPow 6 h6Deg8Witness <
      hardyNormPow 6 (backwardShift h6Deg8Witness) ∧
    ((1264494546052 : ℝ) / 1000000000000) * hardyNorm 6 h6Deg8Witness <
      hardyNorm 6 (backwardShift h6Deg8Witness) := by
  sorry

theorem h4_backwardShift_golden_ratio_sharp :
    let φ : ℝ := (1 + Real.sqrt 5) / 2
    let a : ℝ := Real.sqrt (φ / 2)
    let c : ℝ := (Real.sqrt (2 * φ))⁻¹
    let f : ℂ → ℂ := fun z => mobiusAtom a z - (c : ℂ)
    MemHardyP 4 f ∧
    0 < hardyNormPow 4 f ∧
    hardyNormPow 4 (backwardShift f) = φ * hardyNormPow 4 f := by
  sorry

theorem innerH6DenReal_le_innerH6DenComplex (w0 c : ℂ) (hw0 : ‖w0‖ ≤ 1) :
    innerH6DenReal ‖w0‖ ‖c‖ ≤ innerH6DenComplex w0 c := by
  sorry

theorem innerH6_putinar_sos_ceiling {a r : ℝ} (ha0 : 0 ≤ a) (ha1 : a ≤ 1) (hr0 : 0 ≤ r) :
    (1 - a) + (r - 1) ^ 6 ≤ 2 * (407 * innerH6DenReal a r - 100 * innerH6NumReal a) := by
  sorry

theorem inner_hardyNormPow_sub_const_six {I : ℂ → ℂ} (hI : IsInnerFunction I) (c : ℂ) :
    MemHardyP 6 (fun z => I z - c) ∧
    hardyNormPow 6 (fun z => I z - c) = innerH6DenComplex (I 0) c := by
  sorry

theorem inner_hardyNormPow_backwardShift_six {I : ℂ → ℂ} (hI : IsInnerFunction I) (c : ℂ) :
    hardyNormPow 6 (backwardShift (fun z => I z - c)) = innerH6NumReal ‖I 0‖ := by
  sorry

theorem inner_minus_constant_h6_ceiling {I : ℂ → ℂ} (hI : IsInnerFunction I) (c : ℂ) :
    hardyNormPow 6 (backwardShift (fun z => I z - c)) ≤
      ((407 : ℝ) / 100) * hardyNormPow 6 (fun z => I z - c) ∧
    (0 < hardyNormPow 6 (fun z => I z - c) →
      hardyNormPow 6 (backwardShift (fun z => I z - c)) <
        ((407 : ℝ) / 100) * hardyNormPow 6 (fun z => I z - c)) := by
  sorry

theorem inner_minus_constant_h6_norm_ceiling {I : ℂ → ℂ} (hI : IsInnerFunction I) (c : ℂ)
    (hpos : 0 < hardyNormPow 6 (fun z => I z - c)) :
    hardyNorm 6 (backwardShift (fun z => I z - c)) <
      ((12635694 : ℝ) / 10000000) * hardyNorm 6 (fun z => I z - c) := by
  sorry

theorem h6_backwardShift_certified_bracket_and_refutation :
    (∀ {f : ℂ → ℂ}, MemHardyP 6 f →
      hardyNorm 6 (backwardShift f) ≤ ((1264536656320 : ℝ) / 1000000000000) * hardyNorm 6 f) ∧
    (MemHardyP 6 h6Deg8Witness ∧
      0 < hardyNormPow 6 h6Deg8Witness ∧
      ((1264494546052 : ℝ) / 1000000000000) * hardyNorm 6 h6Deg8Witness <
        hardyNorm 6 (backwardShift h6Deg8Witness)) ∧
    (∀ {I : ℂ → ℂ} (c : ℂ), IsInnerFunction I →
      0 < hardyNormPow 6 (fun z => I z - c) →
      hardyNormPow 6 (backwardShift (fun z => I z - c)) / hardyNormPow 6 (fun z => I z - c) <
        ((407 : ℝ) / 100) ∧
      ((407 : ℝ) / 100) <
        hardyNormPow 6 (backwardShift h6Deg8Witness) / hardyNormPow 6 h6Deg8Witness) := by
  sorry

end HardyH6Shift
