# Theorem-to-Lean Declaration Map (`INDEX.md`)

Complete 1-to-1 correspondence between the numbered results in [`paper/hardy-h6-backward-shift-norm.pdf`](../paper/hardy-h6-backward-shift-norm.pdf) and the 23 theorems checked by [`comparator.json`](comparator.json) (`Statement.lean` vs. `Solution.lean`) across five independent Lean 4 kernels in three languages.

## Numbered Paper Results

| Printed Number | Paper Statement | Lean 4 Declaration(s) | Module |
| :--- | :--- | :--- | :--- |
| **Theorem 1(i)** | $`H^6(\mathbb{D})`$ backward-shift upper bound (`≤ 4088731/1000000` in 6th power, `≤ 1.264536656320` in norm) | `HardyH6Shift.h6_backwardShift_normPow_le`, `HardyH6Shift.h6_backwardShift_norm_le` | [`Upper.lean`](HardyH6Shift/Upper.lean) |
| **Theorem 1(ii)** | Explicit degree 8 Möbius witness $`f_8 \in H^6(\mathbb{D})`$ (`> 4.087914116330` in 6th power, `> 1.264494546052` in norm) | `HardyH6Shift.h6_backwardShift_deg8_lower_bound` | [`Mobius.lean`](HardyH6Shift/Mobius.lean) |
| **Theorem 1(iii)** | Unified `0.00334%` bracket & strict separation from inner-minus-constant family | `HardyH6Shift.h6_backwardShift_certified_bracket_and_refutation`, `HardyH6Shift.h6_poisson_deg8_lower_bound_and_bracket` | [`Inner.lean`](HardyH6Shift/Inner.lean), [`HarmonicSOS.lean`](HardyH6Shift/HarmonicSOS.lean) |
| **Theorem 2** | Global ceiling $`\lVert B(I - c) \rVert_{H^6}^6 \le \frac{407}{100} \lVert I - c \rVert_{H^6}^6`$ (strict for $`I \not\equiv c`$, `< 1.2635694` in norm) and refutation of inner-minus-constant extremizers | `HardyH6Shift.inner_minus_constant_h6_ceiling`, `HardyH6Shift.inner_minus_constant_h6_norm_ceiling`, `HardyH6Shift.h6_backwardShift_certified_bracket_and_refutation` | [`Inner.lean`](HardyH6Shift/Inner.lean) |
| **Theorem 3(i)** | Single-square harmonic-SOS proof of $`\lVert B \rVert_{H^4(\mathbb{D})}^4 \le \varphi = (1 + \sqrt{5})/2`$ and $`\sqrt[4]{\varphi} \in (1.1278384, 1.1278385)`$ | `HardyH6Shift.h4_backwardShift_normPow_le`, `HardyH6Shift.table1_operator_norm_root_bounds` | [`Upper.lean`](HardyH6Shift/Upper.lean), [`HarmonicSOS.lean`](HardyH6Shift/HarmonicSOS.lean) |
| **Theorem 3(ii)** | Exact attainment $`\lVert B f_4 \rVert_{H^4(\mathbb{D})}^4 = \varphi \lVert f_4 \rVert_{H^4(\mathbb{D})}^4`$ by $`f_4(z) = w_{\sqrt{\varphi/2}}(z) - 1/\sqrt{2\varphi}`$ | `HardyH6Shift.h4_backwardShift_golden_ratio_sharp` | [`Mobius.lean`](HardyH6Shift/Mobius.lean) |
| **Proposition 4(i)** | Radial monotonicity $`M_{2m}(f, r)^{2m} \le M_{2m}(f, R)^{2m}`$ for $`0 \le r \le R < 1`$ | `HardyH6Shift.circleMeanPow_even_mono` | [`Core.lean`](HardyH6Shift/Core.lean) |
| **Proposition 4(ii)** | Boundary evaluation $`\lVert f \rVert_{H^{2m}(\mathbb{D})}^{2m} = M_{2m}(f, 1)^{2m}`$ on $`\overline{\mathbb{D}}`$ | `HardyH6Shift.hardyNormPow_even_eq_circleMeanPow_one` | [`Core.lean`](HardyH6Shift/Core.lean) |
| **Proposition 4(iii)** | Backward-shift isometry $`\lVert B f \rVert_{H^{2m}(\mathbb{D})}^{2m} = \lVert f - f(0) \rVert_{H^{2m}(\mathbb{D})}^{2m}`$ | `HardyH6Shift.memHardyP_and_hardyNormPow_backwardShift_eq` | [`Core.lean`](HardyH6Shift/Core.lean) |
| **Proposition 5** | 10-square exact rational degree 6 harmonic SOS certificate | `HardyH6Shift.h6_harmonic_sos_pointwise_nonneg` | [`HarmonicSOS.lean`](HardyH6Shift/HarmonicSOS.lean) |
| **Proposition 6** | Single-square exact degree 4 harmonic SOS identity (`= (φ - 1)(...)² ≥ 0`) | `HardyH6Shift.h4_harmonic_sos_golden_ratio_eq`, `HardyH6Shift.h4_harmonic_sos_golden_ratio_reproof` | [`HarmonicSOS.lean`](HardyH6Shift/HarmonicSOS.lean) |
| **Proposition 7(i)** | Exact $`L^2(\mathbb{T})`$ Möbius–Poisson integral equality | `HardyH6Shift.circleAverage_mobiusPoly_norm_sq_eq_poissonQuadFormQ` | [`Mobius.lean`](HardyH6Shift/Mobius.lean) |
| **Proposition 7(ii)–(iii)** | Exact $`H^6(\mathbb{D})`$ norm ratio for `mobiusPoly` & certified degree 3 (`> 1.2644582`) and degree 8 (`> 1.264494546052`) witnesses | `HardyH6Shift.hardyNormPow_mobiusPoly_h6_ratio`, `HardyH6Shift.h6_backwardShift_deg3_lower_bound`, `HardyH6Shift.h6_poisson_deg8_lower_bound_and_bracket`, `HardyH6Shift.table1_operator_norm_root_bounds` | [`Mobius.lean`](HardyH6Shift/Mobius.lean), [`HarmonicSOS.lean`](HardyH6Shift/HarmonicSOS.lean) |
| **Proposition 8** | Exact $`H^6(\mathbb{D})`$ norms $`\lVert I - c \rVert_{H^6}^6 = D_{\mathbb{C}}(I(0), c)`$ and $`\lVert B(I - c) \rVert_{H^6}^6 = N(\lvert I(0) \rvert)`$ | `HardyH6Shift.inner_hardyNormPow_sub_const_six`, `HardyH6Shift.inner_hardyNormPow_backwardShift_six` | [`Inner.lean`](HardyH6Shift/Inner.lean) |
| **Lemma 9** | Algebraic phase-alignment inequality $`D(\lvert w_0 \rvert, \lvert c \rvert) \le D_{\mathbb{C}}(w_0, c)`$ | `HardyH6Shift.innerH6DenReal_le_innerH6DenComplex` | [`Inner.lean`](HardyH6Shift/Inner.lean) |
| **Proposition 10** | Global 4-block facial-reduced degree 6 Putinar SOS (25 rational squares) | `HardyH6Shift.innerH6_putinar_sos_ceiling` | [`Inner.lean`](HardyH6Shift/Inner.lean) |

## Elementary Wrapper-Free Showcase (`Headline.lean`)

In addition to the 23 comparator-checked theorems above, [`Headline.lean`](Headline.lean) proves three self-contained elementary corollaries (`elementary_h6_upper_bound`, `elementary_h6_lower_bound_and_inner_refutation`, `elementary_h4_exact_golden_ratio`) written exclusively in raw Mathlib expressions without referencing any definition from `Defs.lean`.
