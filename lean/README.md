# Lean 4 Formalization (`HardyH6Shift`)

This directory contains the end-to-end Mathlib-closed Lean 4 (`leanprover/lean4:v4.36.0`) formalization of **Certified Tight Bounds on the Backward-Shift Operator Norm on $`H^6(\mathbb{D})`$** (7 original Lean modules under `HardyH6Shift/`, zero third-party ported prerequisites).

Every numbered theorem, proposition, corollary, and lemma in `paper/hardy-h6-backward-shift-norm.pdf` is proved directly from standard Mathlib definitions (`DifferentiableOn`, `Real.circleAverage`, `sSup`, `deriv`, `Metric.ball`, `Real.sqrt`) with **zero `sorry`**, **zero custom axioms** (`[propext, Classical.choice, Quot.sound]` only), and **zero proxy shortcuts**.

## Five-Minute Audit Path

1. **[`Headline.lean`](Headline.lean):** Restates Headline Theorems 1–2 (the $`H^6`$ upper bound, the degree 8 $`H^6`$ lower bound, and the inner-minus-constant refutation) plus Companion Corollary 6 (the single-square harmonic-SOS reproof of Bampouras–Llinares's $`H^4`$ upper bound) directly in raw Mathlib primitives with zero custom wrapper types.
2. **[`HardyH6Shift/Defs.lean`](HardyH6Shift/Defs.lean):** Minimal human-auditable core definitions (`backwardShift`, `circleMeanPow`, `MemHardyP`, `hardyNormPow`, `hardyNorm`, `mobiusAtom`, `mobiusPoly`, `h6Deg8Witness`, `IsInnerFunction`, `h6HarmonicPoly`, `poissonQuadFormQ`, `innerH6NumReal`, `innerH6DenReal`, `innerH6DenComplex`).
3. **[`Statement.lean`](Statement.lean):** Proof-free specification (`by sorry`) of the 8 original Table-A theorems, judged against [`Solution.lean`](Solution.lean) by `lake comparator --config comparator.json`.
4. **[`INDEX.md`](INDEX.md):** Complete two-table map from printed PDF theorem numbers to Lean declaration names (**Table A** original results vs. **Table B** classical prerequisites and reproofs formalized for completeness).
5. **[`DEPARTURES.md`](DEPARTURES.md):** Explicit Bucket A / Bucket B log (`Bucket B = 0`) documenting every modeling convention and scope boundary.

## Module Architecture

| Module | Lines | Role |
| :--- | :---: | :--- |
| [`HardyH6Shift/Defs.lean`](HardyH6Shift/Defs.lean) | ~155 | Core Hardy-space, Möbius-polynomial, inner-function, and certificate definitions |
| [`HardyH6Shift/HarmonicSOS.lean`](HardyH6Shift/HarmonicSOS.lean) | ~160 | 10-square degree 6 harmonic SOS (Prop. 4), exact single-square degree 4 harmonic SOS identity (Prop. 5), and exact rational degree 8 Poisson evaluation |
| [`HardyH6Shift/Core.lean`](HardyH6Shift/Core.lean) | ~550 | Classical even $`p`$ radial monotonicity, boundary evaluation on $`\overline{\mathbb{D}}`$, and backward-shift isometry (Prop. 3; Hardy 1915, Duren Ch. 1; Table B) |
| [`HardyH6Shift/Upper.lean`](HardyH6Shift/Upper.lean) | ~325 | Cauchy mean-value integration of harmonic SOS certificates giving Theorem 1(i) and Corollary 6 (single-square reproof of Bampouras–Llinares 2026 Thm. 1.1) |
| [`HardyH6Shift/Mobius.lean`](HardyH6Shift/Mobius.lean) | ~520 | Classical Poisson–Toeplitz Gram-matrix identity (Prop. 7; Table B), explicit degree 8 $`H^6`$ lower bound (Thm. 1(ii)), and completeness check of Bampouras–Llinares's $`H^4`$ witness $`f_4`$ |
| [`HardyH6Shift/Inner.lean`](HardyH6Shift/Inner.lean) | ~555 | Exact $`H^6`$ norms of $`I - c`$ and $`B(I - c)`$ (Prop. 8), algebraic phase alignment (Lem. 9), 4-block facial-reduced Putinar SOS (Prop. 10), and Theorem 2 strict ceiling `< 407/100` |
| [`HardyH6Shift/VerifyAxioms.lean`](HardyH6Shift/VerifyAxioms.lean) | ~30 | `#print axioms` audit for all Table-A and Table-B theorems |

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
