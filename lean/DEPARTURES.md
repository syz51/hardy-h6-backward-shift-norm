# Paper-to-Lean Departures Log (`DEPARTURES.md`)

This document records every difference in definitions, quantifiers, or scope between the prose manuscript [`paper/hardy-h6-backward-shift-norm.pdf`](../paper/hardy-h6-backward-shift-norm.pdf) and the Lean 4 formalization in [`lean/HardyH6Shift/`](HardyH6Shift/). None of these weaken any mathematical claim; they are documented transparently so external auditors can inspect every modeling choice.

1. **Radial-supremum Hardy norm vs. Fatou boundary $`L^p(\mathbb{T})`$ norm.**
   - *Manuscript:* Defines $`\lVert f \rVert_{H^p(\mathbb{D})}`$ directly via the classical radial supremum $`\sup_{0 \le r < 1} M_p(f, r)`$ (the standard definition in Duren, Garnett, and Bampouras–Llinares).
   - *Lean 4 (`Defs.lean`):* Uses the identical radial-supremum definition `hardyNormPow p f := sSup (circleMeanPow f p '' Set.Ico 0 1)` and `hardyNorm p f := (hardyNormPow p f) ^ ((p : ℝ)⁻¹)` via Mathlib's `Real.circleAverage`. No Fatou radial-limit theorem or boundary $`L^p(\mathbb{T})`$ identification is required anywhere in the formalization.

2. **Inner function characterization (`IsInnerFunction`).**
   - *Classical textbook definition:* Holomorphic on $`\mathbb{D}`$, $`\lvert I(z) \rvert \le 1`$ on $`\mathbb{D}`$, and radial boundary limit $`\lvert I^{\ast}(e^{i\theta}) \rvert = 1`$ almost everywhere on $`\mathbb{T}`$.
   - *Lean 4 (`Defs.lean`):* Defines `IsInnerFunction I` as `DifferentiableOn ℂ I (Metric.ball 0 1) ∧ (∀ z ∈ Metric.ball 0 1, ‖I z‖ ≤ 1) ∧ hardyNormPow 2 I = 1`.
   - *Equivalence:* For any bounded holomorphic function $`\lvert I \rvert \le 1`$ on $`\mathbb{D}`$, Fatou's theorem gives radial limits $`I^{\ast} \in L^\infty(\mathbb{T})`$ with $`\lvert I^{\ast} \rvert \le 1`$ a.e. and $`\lVert I \rVert_{H^2}^2 = \frac{1}{2\pi}\int_0^{2\pi} \lvert I^{\ast}(e^{i\theta}) \rvert^2 d\theta`$, so $`\lVert I \rVert_{H^2}^2 = 1`$ holds if and only if $`\lvert I^{\ast}(e^{i\theta}) \rvert = 1`$ almost everywhere on $`\mathbb{T}`$. Using the radial $`H^2`$ condition directly avoids formalizing Fatou's theorem while remaining mathematically equivalent for all inner functions (including singular inner functions and infinite Blaschke products).

3. **Operator-norm supremum vs. universal function-wise inequality.**
   - *Manuscript:* Expresses Theorem 1 as both function-wise inequalities $`\lVert B f \rVert_{H^6} \le 1.264536656320 \lVert f \rVert_{H^6}`$ and an operator-norm bracket $`1.264494546052 < \lVert B \rVert_{H^6(\mathbb{D})} \le 1.264536656320`$.
   - *Lean 4 (`Upper.lean`, `Mobius.lean`, `Inner.lean`):* Proves the universal upper bound for all `f` satisfying `MemHardyP 6 f` and exhibits the concrete witness `h6Deg8Witness` satisfying `MemHardyP 6 h6Deg8Witness`, `0 < hardyNormPow 6 h6Deg8Witness`, and `1.264494546052 * hardyNorm 6 h6Deg8Witness < hardyNorm 6 (backwardShift h6Deg8Witness)`. This avoids introducing a custom `ContinuousLinearMap` Banach-space wrapper for $`H^6(\mathbb{D})`$ while expressing the exact mathematical content of the operator norm.

4. **Strict inequality condition in Theorem 2 (`inner_minus_constant_h6_ceiling`).**
   - *Manuscript:* Writes $`I \not\equiv c`$ (equivalently $`\lVert I - c \rVert_{H^6(\mathbb{D})} > 0`$).
   - *Lean 4 (`Inner.lean`):* States the non-strict bound `≤ (407/100) * hardyNormPow 6 (fun z => I z - c)` unconditionally for all inner `I` and all `c : ℂ`, and the strict bound `< (407/100) * hardyNormPow 6 (fun z => I z - c)` under the hypothesis `0 < hardyNormPow 6 (fun z => I z - c)`.

5. **Exact rational bounds and `0 / 0 = 0` convention.**
   - *Lean 4:* Every bound in the top five rows of Table 1 (both power and operator-norm columns) is stated and verified over exact rationals (`4088731 / 1000000`, `1264536656320 / 1000000000000`, `4087914116330 / 1000000000000`, `1264494546052 / 1000000000000`, `408720971 / 100000000`, `12644582 / 10000000`, `407 / 100`, `12635694 / 10000000`, `11278384 / 10000000`, `11278385 / 10000000`, `334 / 10000000`), with no floating-point numbers anywhere.
   - *Proposition 7(ii) (`hardyNormPow_mobiusPoly_h6_ratio`):* The manuscript adds the hypothesis $`c \not\equiv 0`$ so the denominator $`Q_a(c^3)`$ is positive; in Lean, division by zero satisfies `0 / 0 = 0`, so the quotient equality holds for all non-empty coefficient lists `c0 :: rest` (including the zero polynomial).
   - *Manuscript:* Displays the same exact rational constants in decimal notation when exact (e.g., `1.264536656320` is literally `1264536656320 / 10^12`).

6. **Background literature remarks and numerical benchmarks not formalized in Lean 4.**
   - The following unnumbered remarks in the manuscript are **not** part of the Lean 4 formalization:
     - The consequence for the essential norm $`\lVert B \rVert_{e, H^6(\mathbb{D})} = \lVert B \rVert_{H^6(\mathbb{D})}`$ (citing Shargorodsky 2021) and the Riesz-projection upper bound $`\lVert B^n \rVert_{H^6(\mathbb{D})} \le \lVert P_+ \rVert_{L^6(\mathbb{T}) \to H^6(\mathbb{D})} = 2`$ ($`n \ge 2`$, citing Hollenbeck–Verbitsky 2000).
     - The two analytical Riesz–Thorin comparison baselines in Table 1 ($`2^{2/3}`$ and $`\varphi^{1/6} 2^{1/3}`$) and Remark 1 (the cutting-plane LP degree-6 harmonic-minorant barrier and the one-sentence $`H^4`$ extremizer recovery from Proposition 6's zero circle).
     - Section 6's two numerical comparison benchmarks (bottom two rows of Table 1): the 60-digit FLINT/Arb branch-and-bound enclosure `[4.0620742601832, 4.0620742601840]` of the exact inner-minus-constant supremum (`scripts/verify_flint.py`, Check 5) and the 65-digit FLINT Newton Euler–Lagrange convergence benchmark $`\lVert B \rVert_{H^6(\mathbb{D})}^6 \approx 4.08791549994566\dots`$ (`scripts/verify_flint.py`, Check 6).
   - Every numbered theorem, proposition, and lemma in the paper (Theorems 1–3, Propositions 4–8 and 10, Lemma 9) and every certified entry in the top five rows of Table 1 is 100% formalized and machine-checked in Lean 4.
