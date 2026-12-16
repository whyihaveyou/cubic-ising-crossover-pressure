# The pressure of weakly coupled critical Ising planes


[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25263755.svg)](https://doi.org/10.5281/zenodo.25263755)
**Manuscript completed 22 November 2026.** Author: Zhongpu Qiu.

## Theorem 1 — the 8/7 interplane pressure law

Fix finite positive planar couplings `K_x, K_y` on the rectangular Ising critical curve

    sinh(2 K_x) · sinh(2 K_y) = 1,

and let `p_K(s)` be the infinite-volume pressure per spin of the zero-field nearest-neighbour Ising ferromagnet on the simple cubic lattice at interplane coupling `s`. Then, as `s → 0`,

    F_K(s) := p_K(s) − p_K(0) = A(K) |s|^{8/7} + o_K(|s|^{8/7}),     A(K) > 0.

The exponent 8/7 is the crossover prediction of Harbus, Hankey, Stanley and Chang; this manuscript gives a rigorous proof. The lattice amplitude satisfies the anisotropy relation

    (A(K)/A_iso)^7 = (sinh 2K_x + sinh 2K_y)/2,     0.747017 < A_iso < 2.580.

For every fixed finite open-stack height `h ≥ 2` the amplitude `A_h(K)` has the same anisotropy ratio, with `κ_h = h/(h−1)`. The proof compares finite stacks with the bulk and controls the change of horizontal boundary condition on the scale `|s|^{−4/7}`.

## Theorem 2 — decoupling derivatives

At every fixed finite pair of ferromagnetic planar couplings, the two one-sided pressure derivatives at `s = 0` equal the signed square of the planar spontaneous magnetization:

    p'_{K,+}(0) = m(K)²,     p'_{K,−}(0) = −m(K)².

The same squared coefficient appears in Liu and Stanley's calculation for square planes under an interchange of limits.

## Contents

- `paper/PAPER.md` — manuscript
- `reviews/` — stage audits and independent reviews
- `code/` — exact verification scripts

## Reproducibility

All verification scripts use exact rational arithmetic where applicable.
