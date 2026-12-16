import Solution

/-!
# Headline Five-Minute Referee Showcase (`Headline.lean`)

Elementary standalone statements written **directly in raw Mathlib primitives**
(`DifferentiableOn`, `Real.circleAverage`, `sSup`, `Set.Ico`, `deriv`, `Metric.ball`,
`Real.sqrt`) with zero custom wrapper definitions in the theorem signatures, so any
reader can audit the paper's main theorems in five minutes without even opening `Defs.lean`.

- **Headline Theorem 1 (`elementary_h6_upper_bound`):** Theorem 1(i), certified `H^6(𝔻)`
  upper bound `‖B f‖_{H^6}^6 ≤ (4088731 / 1000000) * ‖f‖_{H^6}^6`.
- **Headline Theorem 2 (`elementary_h6_lower_bound_and_inner_refutation`):** Theorems 1(ii)
  and 2, explicit degree-8 Möbius lower bound `> 4.087914116330` and global inner-minus-constant
  refutation ceiling `< 407 / 100`.
- **Companion Corollary (`corollary_h4_harmonic_sos_reproof`):** Corollary 6, presenting
  Proposition 5's new single-square harmonic-SOS reproof of Bampouras–Llinares's known `H^4(𝔻)`
  upper bound `‖B f‖_{H^4}^4 ≤ φ * ‖f‖_{H^4}^4` (2026, Theorem 1.1; NOT a standalone novel
  headline theorem; their exact attainment witness `f₄` is verified separately in `Mobius.lean`
  for completeness).
-/

namespace HardyH6Shift.Headline

/-- **Headline Theorem 1 (Theorem 1(i) — Certified Upper Bound on `‖B‖_{H^6(𝔻)}`):**
For every holomorphic function `f : ℂ → ℂ` on the open unit disk `𝔻 = Metric.ball 0 1`
with bounded sixth circle means `r ↦ (2π)⁻¹ ∫_0^{2π} ‖f(r e^{iθ})‖^6 dθ` on `[0, 1)`,
the backward shift `(B f)(z) = (f z - f 0) / z` (`(B f)(0) = f'(0)`) satisfies
`‖B f‖_{H^6}^6 ≤ (4088731 / 1000000) * ‖f‖_{H^6}^6`
(whence `‖B f‖_{H^6} ≤ 1.264536656320 * ‖f‖_{H^6}`). -/
theorem elementary_h6_upper_bound (f : ℂ → ℂ)
    (hholo : DifferentiableOn ℂ f (Metric.ball 0 1))
    (hbdd : BddAbove ((fun r => Real.circleAverage (fun z => ‖f z‖ ^ 6) 0 r) '' Set.Ico (0 : ℝ) 1)) :
    let Bf : ℂ → ℂ := fun z => if z = 0 then deriv f 0 else (f z - f 0) / z
    sSup ((fun r => Real.circleAverage (fun z => ‖Bf z‖ ^ 6) 0 r) '' Set.Ico (0 : ℝ) 1) ≤
      ((4088731 : ℝ) / 1000000) *
        sSup ((fun r => Real.circleAverage (fun z => ‖f z‖ ^ 6) 0 r) '' Set.Ico (0 : ℝ) 1) :=
  HardyH6Shift.h6_backwardShift_normPow_le ⟨hholo, hbdd⟩

/-- **Headline Theorem 2 (Theorems 1(ii) & 2 — Certified `0.00334%` Bracket & Refutation of Inner-Minus-Constant Extremizers in `H^6(𝔻)`):**
There exists a concrete nonzero function `f ∈ H^6(𝔻)` (explicitly a degree-8 polynomial
in the disk automorphism `(z + 9/10)/(1 + 9z/10)`) with
`‖B f‖_{H^6}^6 > 4.087914116330 * ‖f‖_{H^6}^6` (so `‖B f‖_{H^6} > 1.264494546052 * ‖f‖_{H^6}`),
whereas every inner function `I` on `𝔻` and every constant `c ∈ ℂ` with `‖I - c‖_{H^6} > 0` obey
`‖B(I - c)‖_{H^6}^6 < (407 / 100) * ‖I - c‖_{H^6}^6`. -/
theorem elementary_h6_lower_bound_and_inner_refutation :
    (∃ f : ℂ → ℂ,
      let Bf : ℂ → ℂ := fun z => if z = 0 then deriv f 0 else (f z - f 0) / z
      DifferentiableOn ℂ f (Metric.ball 0 1) ∧
      BddAbove ((fun r => Real.circleAverage (fun z => ‖f z‖ ^ 6) 0 r) '' Set.Ico (0 : ℝ) 1) ∧
      0 < sSup ((fun r => Real.circleAverage (fun z => ‖f z‖ ^ 6) 0 r) '' Set.Ico (0 : ℝ) 1) ∧
      ((4087914116330 : ℝ) / 1000000000000) *
        sSup ((fun r => Real.circleAverage (fun z => ‖f z‖ ^ 6) 0 r) '' Set.Ico (0 : ℝ) 1) <
        sSup ((fun r => Real.circleAverage (fun z => ‖Bf z‖ ^ 6) 0 r) '' Set.Ico (0 : ℝ) 1)) ∧
    (∀ (I : ℂ → ℂ) (c : ℂ),
      DifferentiableOn ℂ I (Metric.ball 0 1) →
      (∀ z ∈ Metric.ball (0 : ℂ) 1, ‖I z‖ ≤ 1) →
      sSup ((fun r => Real.circleAverage (fun z => ‖I z‖ ^ 2) 0 r) '' Set.Ico (0 : ℝ) 1) = 1 →
      let g : ℂ → ℂ := fun z => I z - c
      let Bg : ℂ → ℂ := fun z => if z = 0 then deriv g 0 else (g z - g 0) / z
      0 < sSup ((fun r => Real.circleAverage (fun z => ‖g z‖ ^ 6) 0 r) '' Set.Ico (0 : ℝ) 1) →
      sSup ((fun r => Real.circleAverage (fun z => ‖Bg z‖ ^ 6) 0 r) '' Set.Ico (0 : ℝ) 1) <
        ((407 : ℝ) / 100) *
          sSup ((fun r => Real.circleAverage (fun z => ‖g z‖ ^ 6) 0 r) '' Set.Ico (0 : ℝ) 1)) := by
  refine ⟨⟨HardyH6Shift.h6Deg8Witness, ?_⟩, ?_⟩
  · have h := HardyH6Shift.h6_backwardShift_deg8_lower_bound
    exact ⟨h.1.1, h.1.2, h.2.1, h.2.2.1⟩
  · intro I c hholo hbdd hnorm2 g Bg hpos
    exact (HardyH6Shift.inner_minus_constant_h6_ceiling ⟨hholo, hbdd, hnorm2⟩ c).2 hpos

/-- **Companion Corollary (Corollary 6 — Single-Square Harmonic-SOS Reproof of Bampouras–Llinares 2026, Theorem 1.1):**
Integrates Proposition 5's new single-square degree-4 harmonic-SOS identity to give an elementary
reproof of Bampouras–Llinares's known `H^4(𝔻)` upper bound: for `φ = (1 + √5)/2`, every
`f ∈ H^4(𝔻)` obeys `‖B f‖_{H^4}^4 ≤ φ * ‖f‖_{H^4}^4`.
(Not a standalone novel headline theorem; attainment by Bampouras–Llinares's exact witness
`f₄(z) = w_{√(φ/2)}(z) - 1/√(2φ)` is verified separately in `HardyH6Shift/Mobius.lean` for
completeness and listed in Table B of `INDEX.md`.) -/
theorem corollary_h4_harmonic_sos_reproof (f : ℂ → ℂ)
    (hholo : DifferentiableOn ℂ f (Metric.ball 0 1))
    (hbdd : BddAbove ((fun r => Real.circleAverage (fun z => ‖f z‖ ^ 4) 0 r) '' Set.Ico (0 : ℝ) 1)) :
    let φ : ℝ := (1 + Real.sqrt 5) / 2
    let Bf : ℂ → ℂ := fun z => if z = 0 then deriv f 0 else (f z - f 0) / z
    sSup ((fun r => Real.circleAverage (fun z => ‖Bf z‖ ^ 4) 0 r) '' Set.Ico (0 : ℝ) 1) ≤
      φ * sSup ((fun r => Real.circleAverage (fun z => ‖f z‖ ^ 4) 0 r) '' Set.Ico (0 : ℝ) 1) :=
  HardyH6Shift.h4_backwardShift_normPow_le ⟨hholo, hbdd⟩

/-! ## Concrete Non-Vacuity Witnesses -/

/-- Concrete witness: `f(z) = z` satisfies Headline Theorem 1's raw-Mathlib hypotheses and bound. -/
example :
    let f : ℂ → ℂ := fun z => z
    let Bf : ℂ → ℂ := fun z => if z = 0 then deriv f 0 else (f z - f 0) / z
    sSup ((fun r => Real.circleAverage (fun z => ‖Bf z‖ ^ 6) 0 r) '' Set.Ico (0 : ℝ) 1) ≤
      ((4088731 : ℝ) / 1000000) *
        sSup ((fun r => Real.circleAverage (fun z => ‖f z‖ ^ 6) 0 r) '' Set.Ico (0 : ℝ) 1) := by
  have hdc : DiffContOnCl ℂ (fun z : ℂ => z) (Metric.ball 0 1) :=
    ⟨differentiableOn_id, continuousOn_id⟩
  have hmem := (HardyH6Shift.hardyNormPow_even_eq_circleMeanPow_one 3 hdc).1
  exact elementary_h6_upper_bound (fun z : ℂ => z) hmem.1 hmem.2

/-- Concrete witness: `I(z) = z` at `c = 0` satisfies Headline Theorem 2's strict `< 407/100` ceiling. -/
example :
    let g : ℂ → ℂ := fun z => z - (0 : ℂ)
    let Bg : ℂ → ℂ := fun z => if z = 0 then deriv g 0 else (g z - g 0) / z
    sSup ((fun r => Real.circleAverage (fun z => ‖Bg z‖ ^ 6) 0 r) '' Set.Ico (0 : ℝ) 1) <
      ((407 : ℝ) / 100) *
        sSup ((fun r => Real.circleAverage (fun z => ‖g z‖ ^ 6) 0 r) '' Set.Ico (0 : ℝ) 1) := by
  have hI := HardyH6Shift.id_isInnerFunction
  have hpos : 0 < HardyH6Shift.hardyNormPow 6 (fun z : ℂ => z - (0 : ℂ)) := by
    rw [(HardyH6Shift.inner_hardyNormPow_sub_const_six hI 0).2]
    unfold HardyH6Shift.innerH6DenComplex
    norm_num
  exact elementary_h6_lower_bound_and_inner_refutation.2 (fun z : ℂ => z) 0 hI.1 hI.2.1 hI.2.2 hpos

end HardyH6Shift.Headline
