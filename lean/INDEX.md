# Theorem-to-Lean Declaration Map (`INDEX.md`)

Complete 1-to-1 correspondence between the numbered results in [`paper/hardy-h6-backward-shift-norm.pdf`](../paper/hardy-h6-backward-shift-norm.pdf) and the Lean 4 formalization in [`lean/HardyH6Shift/`](HardyH6Shift/), separating genuinely new original results (**Table A**, checked by [`comparator.json`](comparator.json) across five independent Lean 4 kernels in three languages) from known classical prerequisites and reproofs formalized for completeness (**Table B**, excluded from novel comparator counts).

## Table A — New Main Results & Substantive Technical Propositions (8 Comparator-Checked Theorems)

| Printed Number | Paper Statement | Lean 4 Declaration | Module |
| :--- | :--- | :--- | :--- |
| **Theorem 1(i)** | Certified $`H^6(\mathbb{D})`$ backward-shift upper bound $`\lVert B f \rVert_{H^6}^6 \le \frac{4088731}{1000000} \lVert f \rVert_{H^6}^6`$ (sixth-root corollary `≤ 1.264536656320` in `Upper.lean`) | `HardyH6Shift.h6_backwardShift_normPow_le` | [`Upper.lean`](HardyH6Shift/Upper.lean) |
| **Theorem 1(ii)** | Explicit degree 8 Möbius witness $`f_8 \in H^6(\mathbb{D})`$ (`> 4.087914116330` in 6th power, `> 1.264494546052` in norm; combining with Theorem 1(i) and `h6_bracket_rel_width_lt` in `HarmonicSOS.lean` yields Theorem 1(iii)'s `0.00334%` bracket) | `HardyH6Shift.h6_backwardShift_deg8_lower_bound` | [`Mobius.lean`](HardyH6Shift/Mobius.lean) |
| **Theorem 2** | Global inner-minus-constant ceiling $`\lVert B(I - c) \rVert_{H^6}^6 \le \frac{407}{100} \lVert I - c \rVert_{H^6}^6`$ (strict for $`I \not\equiv c`$; sixth-root corollary `< 1.2635694` in `Inner.lean`), refuting inner-minus-constant extremizers in $`H^6(\mathbb{D})`$ | `HardyH6Shift.inner_minus_constant_h6_ceiling` | [`Inner.lean`](HardyH6Shift/Inner.lean) |
| **Proposition 4** | 10-square exact rational degree 6 harmonic SOS certificate on $`\mathbb{R}^2`$ | `HardyH6Shift.h6_harmonic_sos_pointwise_nonneg` | [`HarmonicSOS.lean`](HardyH6Shift/HarmonicSOS.lean) |
| **Proposition 5** | Single-square exact degree 4 harmonic SOS identity (`= (φ - 1)(...)²`) | `HardyH6Shift.h4_harmonic_sos_golden_ratio_eq` | [`HarmonicSOS.lean`](HardyH6Shift/HarmonicSOS.lean) |
| **Proposition 8** | Exact $`H^6(\mathbb{D})`$ norm $`\lVert I - c \rVert_{H^6}^6 = D_{\mathbb{C}}(I(0), c)`$ for arbitrary inner functions $`I`$ directly from $`M_2(I, r)^2 \to 1`$, extending Bampouras–Llinares (2026, Lemma 3.1) from $`H^4`$ to $`H^6`$ (with immediate specialization `inner_hardyNormPow_backwardShift_six` in `Inner.lean`) | `HardyH6Shift.inner_hardyNormPow_sub_const_six` | [`Inner.lean`](HardyH6Shift/Inner.lean) |
| **Lemma 9** | Pure algebraic phase-alignment inequality $`D(\lvert w_0 \rvert, \lvert c \rvert) \le D_{\mathbb{C}}(w_0, c)`$ | `HardyH6Shift.innerH6DenReal_le_innerH6DenComplex` | [`Inner.lean`](HardyH6Shift/Inner.lean) |
| **Proposition 10** | Global 4-block facial-reduced degree 6 Putinar SOS certificate (25 strictly positive rational squares) | `HardyH6Shift.innerH6_putinar_sos_ceiling` | [`Inner.lean`](HardyH6Shift/Inner.lean) |

## Table B — Known / Classical Prerequisites & Reproofs Formalized for Completeness

The following classical results and known-theorem verifications are proved zero-`sorry` in `Solution.lean` directly from Mathlib (checked by `lake build --wfail`, `leanchecker`, `leanchecker-paranoid`, and `lean4lean --fresh Solution`, and transitively checked wherever invoked by Table A) but are **not** counted in the 8 novel comparator declarations in [`comparator.json`](comparator.json):

| Printed Number | Classical Attribution & Scope | Lean 4 Declaration(s) | Module |
| :--- | :--- | :--- | :--- |
| **Proposition 3(i)** | Radial monotonicity $`M_{2m}(f, r)^{2m} \le M_{2m}(f, R)^{2m}`$ for $`0 \le r \le R < 1`$ (Known; Hardy 1915, Duren Ch. 1; formalized for completeness) | `HardyH6Shift.circleMeanPow_even_mono` | [`Core.lean`](HardyH6Shift/Core.lean) |
| **Proposition 3(ii)** | Boundary evaluation $`\lVert f \rVert_{H^{2m}(\mathbb{D})}^{2m} = M_{2m}(f, 1)^{2m}`$ on $`\overline{\mathbb{D}}`$ (Known; Hardy 1915, Duren Ch. 1; formalized for completeness) | `HardyH6Shift.hardyNormPow_even_eq_circleMeanPow_one` | [`Core.lean`](HardyH6Shift/Core.lean) |
| **Proposition 3(iii)** | Backward-shift isometry $`\lVert B f \rVert_{H^{2m}(\mathbb{D})}^{2m} = \lVert f - f(0) \rVert_{H^{2m}(\mathbb{D})}^{2m}`$ (Known; Duren Ch. 1; formalized for completeness) | `HardyH6Shift.memHardyP_and_hardyNormPow_backwardShift_eq` | [`Core.lean`](HardyH6Shift/Core.lean) |
| **Corollary 6** | Single-square harmonic-SOS reproof of Bampouras–Llinares (2026, Theorem 1.1) $`\lVert B f \rVert_{H^4(\mathbb{D})}^4 \le \varphi \lVert f \rVert_{H^4(\mathbb{D})}^4`$ via Table A Proposition 5, plus completeness check of their exact witness $`f_4`$ (Lemma 3.1) | `HardyH6Shift.h4_backwardShift_normPow_le`, `HardyH6Shift.h4_backwardShift_golden_ratio_sharp` | [`Upper.lean`](HardyH6Shift/Upper.lean), [`Mobius.lean`](HardyH6Shift/Mobius.lean) |
| **Proposition 7** | Classical Poisson–Toeplitz Gram-matrix identity on $`L^2(\mathbb{T})`$ (Known; cf. Duren Ch. 1; formalized for completeness) and immediate $`H^6(\mathbb{D})`$ cube-polynomial specialization | `HardyH6Shift.circleAverage_mobiusPoly_norm_sq_eq_poissonQuadFormQ`, `HardyH6Shift.hardyNormPow_mobiusPoly_h6_ratio` | [`Mobius.lean`](HardyH6Shift/Mobius.lean) |

Elementary sixth-root, relative-width, and specialization helpers (`h6_backwardShift_norm_le`, `h6_bracket_rel_width_lt`, `inner_minus_constant_h6_norm_ceiling`, `inner_hardyNormPow_backwardShift_six`, `h4_harmonic_sos_golden_ratio_reproof`) likewise reside in `Solution.lean` without inflating `comparator.json`.

## Elementary Wrapper-Free Showcase (`Headline.lean`)

In addition to the 8 comparator-checked Table-A theorems above, [`Headline.lean`](Headline.lean) proves standalone inline-typed statements written exclusively in raw Mathlib primitives without referencing `Defs.lean`: Headline Theorem 1 (`elementary_h6_upper_bound`), Headline Theorem 2 (`elementary_h6_lower_bound_and_inner_refutation`), and the Companion Corollary (`corollary_h4_harmonic_sos_reproof`, presenting Proposition 5's single-square harmonic-SOS reproof of Bampouras–Llinares 2026, Theorem 1.1), together with concrete non-vacuity `example` witnesses.
