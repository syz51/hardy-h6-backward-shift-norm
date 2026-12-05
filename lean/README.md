# Lean 4 Formalization (`HardyH6Shift`)

This directory contains the end-to-end Mathlib-closed Lean 4 (`leanprover/lean4:v4.36.0`) formalization of **Certified Tight Bounds on the Backward-Shift Operator Norm on $`H^6(\mathbb{D})`$**.

Every numbered theorem, proposition, and lemma in `paper/hardy-h6-backward-shift-norm.pdf` is proved directly from standard Mathlib definitions (`DifferentiableOn`, `Real.circleAverage`, `sSup`, `deriv`, `Metric.ball`, `Real.sqrt`) with **zero `sorry`**, **zero custom axioms** (`[propext, Classical.choice, Quot.sound]` only), and **zero proxy shortcuts**.

## Five-Minute Audit Path

1. **[`Headline.lean`](Headline.lean):** Restates the three headline results (the $`H^6`$ upper bound, the degree 8 $`H^6`$ lower bound + inner-minus-constant refutation, and the exact $`H^4`$ golden-ratio norm) directly in raw Mathlib primitives with zero custom wrapper types.
2. **[`HardyH6Shift/Defs.lean`](HardyH6Shift/Defs.lean):** Minimal human-auditable core definitions (`backwardShift`, `circleMeanPow`, `MemHardyP`, `hardyNormPow`, `hardyNorm`, `mobiusAtom`, `mobiusPoly`, `h6Deg8Witness`, `IsInnerFunction`, `h6HarmonicPoly`, `poissonQuadFormQ`, `innerH6NumReal`, `innerH6DenReal`, `innerH6DenComplex`).
3. **[`Statement.lean`](Statement.lean):** Proof-free specification (`by sorry`) of all 23 formally verified theorems, judged against [`Solution.lean`](Solution.lean) by `lake comparator --config comparator.json`.
4. **[`INDEX.md`](INDEX.md):** Complete 1-to-1 map from printed PDF theorem numbers to Lean declaration names.
5. **[`DEPARTURES.md`](DEPARTURES.md):** Honest log of every subtle difference between manuscript prose conventions and the Lean 4 statements.

## Module Architecture

| Module | Lines | Role |
| :--- | :---: | :--- |
| [`HardyH6Shift/Defs.lean`](HardyH6Shift/Defs.lean) | ~165 | Core Hardy-space, Möbius-polynomial, inner-function, and certificate definitions |
| [`HardyH6Shift/HarmonicSOS.lean`](HardyH6Shift/HarmonicSOS.lean) | ~235 | 10-square degree 6 harmonic SOS, exact single-square degree 4 harmonic SOS, exact rational degree 3/degree 8 Poisson evaluation, and Table 1 root bounds |
| [`HardyH6Shift/Core.lean`](HardyH6Shift/Core.lean) | ~560 | Poisson–Fubini radial monotonicity for even $`p = 2m`$, boundary evaluation on $`\overline{\mathbb{D}}`$, and $`\lVert B f \rVert_{H^{2m}}^{2m} = \lVert f - f(0) \rVert_{H^{2m}}^{2m}`$ |
| [`HardyH6Shift/Upper.lean`](HardyH6Shift/Upper.lean) | ~315 | Cauchy mean-value integration of harmonic SOS certificates giving $`\lVert B \rVert_{H^6} \le 1.264536656320`$ and $`\lVert B \rVert_{H^4}^4 \le \varphi`$ |
| [`HardyH6Shift/Mobius.lean`](HardyH6Shift/Mobius.lean) | ~585 | Exact Möbius–Poisson integral equality on `mobiusPoly`, explicit degree 3 (`> 1.2644582`) and degree 8 (`> 1.264494546052`) $`H^6`$ lower bounds, and exact $`H^4`$ attainment |
| [`HardyH6Shift/Inner.lean`](HardyH6Shift/Inner.lean) | ~585 | Exact $`H^6`$ norms of $`I - c`$ and $`B(I - c)`$, algebraic phase alignment, 4-block facial-reduced Putinar SOS (25 squares), and strict ceilings `< 407/100` (`< 1.2635694` in norm) |
| [`HardyH6Shift/VerifyAxioms.lean`](HardyH6Shift/VerifyAxioms.lean) | ~35 | `#print axioms` audit for all 23 verified theorems |

## Local Reproduction

```bash
cd lean
lake exe cache get
lake build --wfail HardyH6Shift Solution Headline
lake env leanchecker Solution Headline
lake env lean HardyH6Shift/VerifyAxioms.lean
```

On Linux with `bubblewrap` installed, you can also run the built-in sandboxed comparator:

```bash
cd lean
lake comparator --config comparator.json
```
