# Certified Tight Bounds on the Backward-Shift Operator Norm on $`H^6(\mathbb{D})`$

[![Verification](https://github.com/syz51/hardy-h6-backward-shift-norm/actions/workflows/verify.yml/badge.svg)](https://github.com/syz51/hardy-h6-backward-shift-norm/actions/workflows/verify.yml)
[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24857837.svg)](https://doi.org/10.5281/zenodo.24857837)
[![Palomar Registry](https://img.shields.io/badge/Palomar-PALOMAR--2026--12--06--000042-2ea44f.svg)](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-06-000042&version=1)
[![Hexagon](https://img.shields.io/badge/Hexagon-2612.03108-0969da.svg)](https://hexagonmath.org/2612.03108)
[![License: MIT / CC BY 4.0](https://img.shields.io/badge/License-MIT%20%2F%20CC%20BY%204.0-blue.svg)](LICENSE)

**[Read the Paper (PDF)](paper/hardy-h6-backward-shift-norm.pdf)** · **Hexagon:** [hexagon:2612.03108](https://hexagonmath.org/2612.03108) · [Zenodo Preprint (`v1.2.0`)](https://doi.org/10.5281/zenodo.24857837) · [Palomar Registry (`PALOMAR-2026-12-06-000042`)](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-06-000042&version=1) · [Yizhe Sun](https://orcid.org/0009-0005-6505-5461) (2026)

This repository contains the LaTeX source, end-to-end Mathlib-closed Lean 4 formalization (`leanprover/lean4:v4.36.0`, 7 original modules under `lean/HardyH6Shift/`, verified across five independent Lean kernels in three languages — start with [`lean/Headline.lean`](lean/Headline.lean) or [`lean/Statement.lean`](lean/Statement.lean)), and 60-digit FLINT / SymPy verification suite.

## Main Results

Let $`(B f)(z) = (f(z) - f(0))/z`$ denote the backward shift operator on the Hardy space $`H^p(\mathbb{D})`$. Building on the recent exact evaluation $`\lVert B \rVert_{H^4(\mathbb{D})} = \sqrt[4]{\varphi}`$ and characterization of $`H^4(\mathbb{D})`$ extremizers as inner-minus-constant functions $`I - 1/\sqrt{2\varphi}`$ (with $`I(0) = \sqrt{\varphi/2}`$) by Bampouras and Llinares (`arXiv:2605.10469v1`), this work establishes two main theorems and one companion single-square harmonic-SOS reproof:

### 1. Certified 0.00334% two-sided bracket on $`\lVert B \rVert_{H^6(\mathbb{D})}`$ (Theorem 1)

Every $`f \in H^6(\mathbb{D})`$ satisfies

$$\lVert B f \rVert_{H^6(\mathbb{D})}^6 \le \frac{4088731}{1000000} \lVert f \rVert_{H^6(\mathbb{D})}^6, \qquad \lVert B f \rVert_{H^6(\mathbb{D})} \le 1.264536656320 \lVert f \rVert_{H^6(\mathbb{D})},$$

certified by a 10-square exact rational degree 6 harmonic sum-of-squares identity integrated over concentric circles via Cauchy's mean-value theorem. Conversely, an explicit degree 8 rational polynomial $`f_8`$ in the disk automorphism $`w_{9/10}(z) = (z + 9/10)/(1 + 9z/10)`$ satisfies $`\lVert B f_8 \rVert_{H^6(\mathbb{D})}^6 > 4.087914116330 \lVert f_8 \rVert_{H^6(\mathbb{D})}^6`$, pinning

$$1.264494546052 < \lVert B \rVert_{H^6(\mathbb{D})} \le 1.264536656320.$$

### 2. Refutation of inner-minus-constant extremizers in $`H^6(\mathbb{D})`$ (Theorem 2)

Every inner function $`I`$ on $`\mathbb{D}`$ and every $`c \in \mathbb{C}`$ obey

$$\lVert B(I - c) \rVert_{H^6(\mathbb{D})}^6 \le \frac{407}{100} \lVert I - c \rVert_{H^6(\mathbb{D})}^6$$

(with strict inequality whenever $`I \not\equiv c`$), proved via algebraic phase alignment and a global 4-block facial-reduced degree 6 Putinar sum-of-squares certificate (25 strictly positive rational squares). Because $`407/100 < 4.087914116330`$, no inner-minus-constant function attains $`\lVert B \rVert_{H^6(\mathbb{D})}`$.

### Companion Corollary: Single-square harmonic-SOS reproof of Bampouras–Llinares's $`H^4(\mathbb{D})`$ bound (Proposition 5 & Corollary 6)

At $`p = 4`$, the same harmonic sum-of-squares framework collapses to a single exact algebraic square (Proposition 5), yielding a short elementary reproof of Bampouras and Llinares's known upper bound $`\lVert B f \rVert_{H^4(\mathbb{D})}^4 \le \varphi \lVert f \rVert_{H^4(\mathbb{D})}^4`$ (2026, Theorem 1.1) whose vanishing circle directly recovers their inner-minus-constant extremizer family (Remark 1; their exact attainment witness $`f_4`$ is verified in `lean/HardyH6Shift/Mobius.lean` for completeness and listed in Table B of [`lean/INDEX.md`](lean/INDEX.md)).

## Five-Kernel, Three-Language Verification Architecture

Zero lines of our own Python or shell scripts belong in CI's Trusted Computing Base. [`.github/workflows/verify.yml`](.github/workflows/verify.yml) checks all 8 original Table-A theorem declarations in [`lean/Statement.lean`](lean/Statement.lean) against [`lean/Solution.lean`](lean/Solution.lean) across **five independent Lean 4 kernels in three programming languages**, while [`.github/workflows/verify-paper-flint.yml`](.github/workflows/verify-paper-flint.yml) independently runs the 60-digit FLINT/SymPy verification suite and compiles the manuscript PDF:

| Kernel | Language | Tool & Verification Mode |
| :--- | :--- | :--- |
| **Kernel 1** | C++ | Built-in `bwrap`-sandboxed `lake comparator --config comparator.json` + `lake build --wfail` + `leanchecker` + `leanchecker-paranoid` |
| **Kernel 2** | Rust | `ammkrn/nanoda_lib` (`nanoda_bin`) inside sandboxed `lake comparator` |
| **Kernel 3** | Rust | `leanprover/con-ron` (`--verified` Aeneas-verified Rust port of `con-leche`) on SHA-256-checked `Solution.ndjson` |
| **Kernel 4** | Lean | `leanprover/con-leche` (`--verified` Lean FRO checker with machine-checked consistency proof) on `Solution.ndjson` |
| **Kernel 5** | Lean | `digama0/lean4lean` (`lean4lean --fresh Solution`, full transitive closure replay) |

## Repository Layout

```text
hardy-h6-backward-shift-norm/
├── .github/workflows/
│   ├── verify.yml                      # Path-filtered 5-kernel 3-language Lean 4 CI
│   └── verify-paper-flint.yml          # Path-filtered FLINT/SymPy + Tectonic PDF CI
├── .zenodo.json                        # Preprint metadata & creator ORCID
├── CITATION.cff                        # Citation metadata
├── LICENSE                             # MIT (code/Lean) / CC BY 4.0 (manuscript)
├── REFERENCES.md                       # Primary-source verification & prior-art log
├── paper/
│   ├── hardy-h6-backward-shift-norm.tex
│   ├── references.bib
│   └── hardy-h6-backward-shift-norm.pdf
├── lean/
│   ├── lean-toolchain                  # leanprover/lean4:v4.36.0
│   ├── lakefile.toml                   # autoImplicit = false, pinned Mathlib v4.36.0
│   ├── lake-manifest.json
│   ├── comparator.json                 # 8 original Table-A theorems, standard axioms only, enable_nanoda: true
│   ├── README.md                       # Audit guide & module summary
│   ├── INDEX.md                        # Two-table PDF-to-Lean map (Table A original vs. Table B classical)
│   ├── DEPARTURES.md                   # Bucket A / Bucket B (Bucket B = 0) modeling audit
│   ├── Headline.lean                   # 5-minute raw-Mathlib referee showcase
│   ├── Statement.lean                  # Proof-free specification of the 8 Table-A theorems (by sorry)
│   ├── Solution.lean                   # Re-exports all zero-sorry proof modules
│   └── HardyH6Shift/
│       ├── Defs.lean
│       ├── HarmonicSOS.lean
│       ├── Core.lean
│       ├── Upper.lean
│       ├── Mobius.lean
│       ├── Inner.lean
│       └── VerifyAxioms.lean
└── scripts/
    ├── pyproject.toml
    ├── uv.lock
    ├── verify_flint.py                 # 60-digit FLINT/Arb & exact SymPy cross-checks
    └── check_axioms.py                 # Optional local offline type/axiom audit helper
```

## Quick Local Reproduction

```bash
# 1. Lean 4 build, kernel replay, and axiom audit
cd lean
lake exe cache get
lake build --wfail HardyH6Shift Solution Headline
lake env leanchecker Solution Headline
lake env lean HardyH6Shift/VerifyAxioms.lean

# 2. 60-digit FLINT/Arb & exact SymPy verification suite
cd ../scripts
uv run python verify_flint.py
```

## Acknowledgments and Transparency Disclosure

I am an independent researcher who built and ran the AI-assisted research and formal-verification workflow (Gemini 4 Neon via Antigravity) and take sole responsibility for this release and its verification pipeline. Large-language-model agents carried out the mathematical derivations, literature and primary-source checks, Lean 4 formalization, Python/FLINT verification scripts, LaTeX manuscript drafting, and isolated adversarial referee audits. I did not independently hand-verify every mathematical proof step on paper; instead, mathematical soundness rests on end-to-end machine checking of every numbered result directly from standard Mathlib definitions in Lean 4 — including the five independent kernels in three languages listed above for the 8 original Table-A comparator theorems and full-closure replay via `leanchecker`, `leanchecker-paranoid`, and `lean4lean` for all modules in `lean/Solution.lean` — whose exact theorem statements can be audited directly in the companion Lean 4 specification files ([`lean/Headline.lean`](lean/Headline.lean), [`lean/Statement.lean`](lean/Statement.lean), and [`lean/HardyH6Shift/Defs.lean`](lean/HardyH6Shift/Defs.lean)).
