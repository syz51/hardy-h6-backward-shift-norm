import Mathlib.Analysis.Complex.Basic
import Mathlib.Tactic
import HardyH6Shift.Defs

/-!
# Algebraic Harmonic-SOS & Exact Poisson Lower-Bound Certificates (`HarmonicSOS.lean`)

Exact rational sum-of-squares and Poisson quadratic-form certificates underlying the
analytic $H^6(\mathbb{D})$ and $H^4(\mathbb{D})$ backward-shift operator-norm bounds:

1. `h6_harmonic_sos_pointwise_nonneg` (Proposition 4, Table A): 10-square exact rational `LDLᵀ`
   SOS certifying `((x - 1)² + y²)³ + U₆(x, y) ≤ (4088731 / 1000000) * (x² + y²)³` for all
   `(x, y) ∈ ℝ²`, where `U₆(x, y) = Re ∑_{k=1}^6 α_k ((x - 1) + i y)^k` is harmonic with
   `U₆(1, 0) = 0`.
2. `h4_harmonic_sos_golden_ratio_eq` (Proposition 5, Table A): exact single-square degree-4
   harmonic polynomial SOS identity underlying our elementary reproof of Bampouras–Llinares's
   `‖B‖_{H⁴}⁴ ≤ φ = (1 + √5) / 2`.
3. `h6_poisson_deg8_ratio_gt`: exact rational Poisson-kernel evaluation of the degree-8
   Möbius witness `h6Deg8WitnessCoeffs` at `a = 9/10` (`> 4.087914116330`).
-/

namespace HardyH6Shift

section HardyH6HarmonicSOS

lemma h6HarmonicPoly_at_one_zero : h6HarmonicPoly 1 0 = 0 := by
  unfold h6HarmonicPoly
  ring

/-- Each summand in `h6HarmonicPoly` is `Re((w - 1)^k)` for `w = x + i y`. -/
theorem h6HarmonicPoly_eq_re_complex (w : ℂ) :
    h6HarmonicPoly w.re w.im =
      ((33023438257 : ℝ) / 500000000) * ((w - 1) ^ 1).re
      + ((-27462529119 : ℝ) / 1000000000) * ((w - 1) ^ 2).re
      + ((1315774881 : ℝ) / 200000000) * ((w - 1) ^ 3).re
      + ((-267562843 : ℝ) / 1000000000) * ((w - 1) ^ 4).re
      + ((-38021471 : ℝ) / 1000000000) * ((w - 1) ^ 5).re
      + ((-1297393 : ℝ) / 500000000) * ((w - 1) ^ 6).re := by
  unfold h6HarmonicPoly
  simp only [pow_succ, pow_zero, one_mul, Complex.mul_re, Complex.mul_im,
    Complex.sub_re, Complex.sub_im, Complex.one_re, Complex.one_im]
  ring

/-- **Exact 10-Square Degree-6 Harmonic Polynomial SOS Certificate (Proposition 4, Table A):**
Decomposes `(4088731 / 1000000) |w|⁶ - |w - 1|⁶ - U₆(x, y)` into 10 strictly positively weighted
rational squares (`6` even in `y` + `4` odd in `y`) via exact rational `LDLᵀ`. -/
theorem h6_harmonic_sos_pointwise_nonneg (x y : ℝ) :
    0 ≤ ((4088731 : ℝ) / 1000000) * (x ^ 2 + y ^ 2) ^ 3
        - ((x - 1) ^ 2 + y ^ 2) ^ 3
        - h6HarmonicPoly x y := by
  have hid :
      ((4088731 : ℝ) / 1000000) * (x ^ 2 + y ^ 2) ^ 3
      - ((x - 1) ^ 2 + y ^ 2) ^ 3
      - h6HarmonicPoly x y =
      ((24830104049 : ℝ) / 250000000) * (1 + ((-33901067675 : ℝ) / 49660208098) * x + ((-26191657419 : ℝ) / 124150520245) * x ^ 2 + ((-93174805737 : ℝ) / 248301040490) * y ^ 2 + ((24748182793 : ℝ) / 397281664784) * x ^ 3 + ((8160879827 : ℝ) / 198640832392) * x * y ^ 2) ^ 2
      + ((3610798900991871163763 : ℝ) / 124150520245000000000) * (x + ((-7027644106963139596515 : ℝ) / 14443195603967484655052) * x ^ 2 + ((-126718341930363067335 : ℝ) / 7221597801983742327526) * y ^ 2 + ((-8810948251702772480673 : ℝ) / 28886391207934969310104) * x ^ 3 + ((-68944701395873446988855 : ℝ) / 187761542851577300515676) * x * y ^ 2) ^ 2
      + ((693608803236288658554573347 : ℝ) / 1444319560396748465505200000000000) * (x ^ 2 + ((-13989291109699263333138435626 : ℝ) / 9016914442071752561209453511) * y ^ 2 + ((269527832716821438644499385 : ℝ) / 1387217606472577317109146694) * x ^ 3 + ((17196472255414239351822783485 : ℝ) / 27050743326215257683628360533) * x * y ^ 2) ^ 2
      + ((983966034691013370095036407386783 : ℝ) / 586099438734663916478614478215000000000) * (y ^ 2 + ((3835243124293554898746931519488845 : ℝ) / 23615184832584320882280873777282792) * x ^ 3 + ((5280589775585857973715285479516945 : ℝ) / 5903796208146080220570218444320698) * x * y ^ 2) ^ 2
      + ((465192160509748219345836904323448254233 : ℝ) / 1416911089955059252936852426636967520000000000) * (x ^ 3 + ((-13919455037190868500488075824990504882195 : ℝ) / 6047498086626726851495879756204827305029) * x * y ^ 2) ^ 2
      + ((5745503146774606093971472477640772649020704719 : ℝ) / 4528366567266093066400114761446174686005715200000000) * (x * y ^ 2) ^ 2
      + ((28845760147 : ℝ) / 1250000000) * (y + ((-120315958465 : ℝ) / 230766081176) * x * y + ((-115889463920 : ℝ) / 374994881911) * x ^ 2 * y + ((-21097618697 : ℝ) / 57691520294) * y ^ 3) ^ 2
      + ((34474134230258839 : ℝ) / 5999918110576000000000) * (x * y + ((17274707475871600 : ℝ) / 103422402690776517) * x ^ 2 * y + ((2601094495789088 : ℝ) / 34474134230258839) * y ^ 3) ^ 2
      + ((71429935606869254685097 : ℝ) / 26217579082111847059500000000) * (x ^ 2 * y + ((-21661377897681110437797 : ℝ) / 71429935606869254685097) * y ^ 3) ^ 2
      + ((419756474681651767517514661 : ℝ) / 357149678034346273425485000000000) * (y ^ 3) ^ 2 := by
    unfold h6HarmonicPoly
    ring
  rw [hid]
  positivity

/-- **Exact Single-Square Degree-4 Harmonic SOS Identity (Proposition 5, Table A):**
For any `φ` satisfying `φ² = φ + 1` and all `(x, y) ∈ ℝ²`,
`φ (x² + y²)² - ((x - 1)² + y²)² - Re((8 φ + 4)(w - 1) - 2(φ + 1)(w - 1)²)
  = (φ - 1)(x² + y² + 2 φ x - (3 φ + 1))²`. -/
theorem h4_harmonic_sos_golden_ratio_eq (φ x y : ℝ) (hφ_eq : φ ^ 2 = φ + 1) :
    φ * (x ^ 2 + y ^ 2) ^ 2 - ((x - 1) ^ 2 + y ^ 2) ^ 2
      - ((8 * φ + 4) * (x - 1) - 2 * (φ + 1) * ((x - 1) ^ 2 - y ^ 2)) =
    (φ - 1) * (x ^ 2 + y ^ 2 + 2 * φ * x - (3 * φ + 1)) ^ 2 := by
  linear_combination
    (φ * (-4 * x ^ 2 + 12 * x - 9) - 4 * x ^ 3 + 6 * x ^ 2 - 4 * x * y ^ 2
      + 4 * x + 6 * y ^ 2 - 6) * hφ_eq

/-- Nonnegativity helper for `h4_harmonic_sos_golden_ratio_eq` when `φ > 1`. -/
theorem h4_harmonic_sos_golden_ratio_reproof (φ x y : ℝ)
    (hφ_eq : φ ^ 2 = φ + 1) (hφ_gt : 1 < φ) :
    0 ≤ φ * (x ^ 2 + y ^ 2) ^ 2 - ((x - 1) ^ 2 + y ^ 2) ^ 2
        - ((8 * φ + 4) * (x - 1) - 2 * (φ + 1) * ((x - 1) ^ 2 - y ^ 2)) := by
  have h1 : 0 < φ - 1 := by linarith
  rw [h4_harmonic_sos_golden_ratio_eq φ x y hφ_eq]
  positivity

/-- **Exact Rational Degree-8 Möbius–Poisson Evaluation at `a = 9/10`:**
Internal rational-arithmetic helper proving `h6PoissonRatioQ (9 / 10) h6Deg8WitnessCoeffs > 4.087914116330`
directly in Lean's kernel (`norm_num`), used by `Mobius.lean` to certify Theorem 1(ii). -/
lemma h6_poisson_deg8_ratio_gt :
    ((4087914116330 : ℚ) / 1000000000000) < h6PoissonRatioQ (9 / 10) h6Deg8WitnessCoeffs := by
  let c8 : List ℚ := h6Deg8WitnessCoeffs
  have hf0 : polyEvalQ (9 / 10) c8 = 534783808303 / 1000000000000 := by
    simp only [c8, h6Deg8WitnessCoeffs, polyEvalQ]; norm_num
  have hc8_2 : polyMulQ c8 c8 =
      [2627641 / 25000000, -1621 / 2500, 26625863 / 25000000, -5814153 / 25000000,
        10775233 / 100000000, -487401 / 50000000, 7761 / 800000, 46327 / 50000000,
        12111 / 10000000, 14743 / 25000000, 1859 / 100000000, 1973 / 50000000,
        169 / 25000000, 183 / 50000000, 3 / 3125000, 9 / 25000000, 9 / 100000000] := by
    simp only [c8, h6Deg8WitnessCoeffs, polyMulQ, polyAddQ, List.map]; norm_num
  have hc8_3 : polyMulQ (polyMulQ c8 c8) c8 =
      [-4259406061 / 125000000000, 7882923 / 25000000, -251056571769 / 250000000000,
        302662171039 / 250000000000, -203070679923 / 500000000000, 291044367 / 1562500000,
        -36228519697 / 1000000000000, 3829298871 / 200000000000, -1014852999 / 1000000000000,
        511331089 / 250000000000, 6009657 / 7812500000, 6512241 / 200000000000,
        53074759 / 500000000000, 12146079 / 1000000000000, 2347479 / 200000000000,
        2535263 / 1000000000000, 660987 / 500000000000, 36159 / 100000000000,
        15271 / 250000000000, 28431 / 1000000000000, 3393 / 500000000000,
        2403 / 1000000000000, 297 / 500000000000, 81 / 500000000000, 27 / 1000000000000] := by
    rw [hc8_2]; simp only [c8, h6Deg8WitnessCoeffs, polyMulQ, polyAddQ, List.map]; norm_num
  let g8 : List ℚ := [-858983808303 / 1000000000000, 1, -1003 / 10000, 493 / 10000,
    7 / 5000, 41 / 10000, 1 / 1000, 3 / 5000, 3 / 10000]
  have hg8_eq : ((-1621 / 5000 : ℚ) - 534783808303 / 1000000000000) ::
      [1, -1003 / 10000, 493 / 10000, 7 / 5000, 41 / 10000, 1 / 1000, 3 / 5000, 3 / 10000] = g8 := by
    simp only [g8]; norm_num
  have hg8_2 : polyMulQ g8 g8 =
      [737853182926725051739809 / 1000000000000000000000000, -858983808303 / 500000000000,
        5861560759727909 / 5000000000000000, -1426479017493379 / 5000000000000000,
        265637338341879 / 2500000000000000, -70666236140423 / 5000000000000000,
        4315841191697 / 500000000000000, 711998575091 / 2500000000000000,
        4451148575091 / 5000000000000000, 14743 / 25000000, 1859 / 100000000, 1973 / 50000000,
        169 / 25000000, 183 / 50000000, 3 / 3125000, 9 / 25000000, 9 / 100000000] := by
    simp only [g8, polyMulQ, polyAddQ, List.map]; norm_num
  have hg8_3 : polyMulQ (polyMulQ g8 g8) g8 =
      [-633803937038888384339255850689834127 / 1000000000000000000000000000000000000,
        2213559548780175155219427 / 1000000000000000000000000,
        -27989714476516515680685085281 / 10000000000000000000000000000,
        16260649415916080351523177511 / 10000000000000000000000000000,
        -2889063951939739682963464011 / 5000000000000000000000000000,
        2054253674330050663563996507 / 10000000000000000000000000000,
        -50934752793029256694780573 / 1000000000000000000000000000,
        90873936423431614365658281 / 5000000000000000000000000000,
        -27004886602465360334341719 / 10000000000000000000000000000,
        27480155842566613 / 25000000000000000000, 73941120301094169 / 100000000000000000000,
        -1537325111345457 / 50000000000000000000, 2382602559190379 / 25000000000000000000,
        313707639241653 / 50000000000000000000, 31866305100273 / 3125000000000000000,
        48942412175819 / 25000000000000000000, 117758237175819 / 100000000000000000000,
        36159 / 100000000000, 15271 / 250000000000, 28431 / 1000000000000,
        3393 / 500000000000, 2403 / 1000000000000, 297 / 500000000000,
        81 / 500000000000, 27 / 1000000000000] := by
    rw [hg8_2]; simp only [g8, polyMulQ, polyAddQ, List.map]; norm_num
  change ((4087914116330 : ℚ) / 1000000000000) < h6PoissonRatioQ (9 / 10) c8
  unfold h6PoissonRatioQ
  rw [hf0, hc8_3]
  dsimp only [c8, h6Deg8WitnessCoeffs]
  rw [hg8_eq, hg8_3]
  simp only [poissonQuadFormQ, poissonQuadFormQ.go]
  norm_num

/-- Elementary rational check for Theorem 1(iii)'s `< 0.00334%` relative bracket width. -/
lemma h6_bracket_rel_width_lt :
    (((1264536656320 : ℚ) / 1000000000000) - ((1264494546052 : ℚ) / 1000000000000)) /
      ((1264494546052 : ℚ) / 1000000000000) < (334 : ℚ) / 10000000 := by
  norm_num

/-- Concrete pointwise witness for `h6_harmonic_sos_pointwise_nonneg` at `(x, y) = (0, 0)`. -/
example : 0 ≤ ((4088731 : ℝ) / 1000000) * (0 ^ 2 + 0 ^ 2) ^ 3
    - ((0 - 1) ^ 2 + 0 ^ 2) ^ 3 - h6HarmonicPoly 0 0 :=
  h6_harmonic_sos_pointwise_nonneg 0 0

end HardyH6HarmonicSOS

end HardyH6Shift
