# Stage 31 independent publication review of the crossover manuscript

Date: 2026-11-22.  Reviewed `PAPER.md`, the Stage 30 publication review,
the Stage 29 critical-input audit, and the three available replay programs.
The scope is the weak-interplane-coupling limit of fixed rectangular critical
Ising planes.  Nothing in this review is an isotropic three-dimensional
closed-form solution.

## Replay record

The following commands were run from the project root.

```sh
python3 -B work/manuscripts/crossover/STAGE30_ODD_MOMENT_BOUND.py
python3 -B work/critical_slab_pressure_20261118/verify_amplitude_bounds.py
python3 -B work/critical_slab_pressure_20261118/verify_crossover.py
python3 -B work/manuscripts/crossover/STAGE23_NEUTRAL_FOUR.py
```

All four programs exited with status 0.  The recorded checks include the
exact four-site plus-tile odd-moment calculation, the Euler--Maclaurin bounds
for the lattice spin normalization, the vertical resolvent recurrence, the
four-charge lower sum, and the endpoint comparison for the upper amplitude.
The replay outputs give

\[
  0.747017 < A_{\rm iso} < 2.580 .
\]

The strict endpoint inequalities are certified by rational outward rounding.

## Claims that are supported within the stated scope

For each fixed finite, positive rectangular critical pair satisfying
\(\sinh(2K_x)\sinh(2K_y)=1\), the manuscript has a coherent chain of
finite-volume comparisons, fixed-window scaling, horizontal boundary control,
and thickness comparison leading to

\[
 p_K(s)-p_K(0)=A(K)|s|^{8/7}+o_K(|s|^{8/7}),\qquad A(K)>0.
\]

The pressure is the thermodynamic limit per spin.  The comparison with finite
open stacks and the \(h\to\infty\) squeeze is kept separate from the
\(s\downarrow0\) fixed-window limit.  The resulting anisotropy formula is

\[
 \frac{A(K)^7}{A_{\rm iso}^7}
 =\frac{\sinh(2K_x)+\sinh(2K_y)}2 .
\]

The square-plane absolute interval above is supported by the independent
neutral-pair lower bound and the plus-boundary second-moment upper bound.

For any fixed finite planar couplings, the local conditional estimate in
Section 2 gives the one-sided decoupling derivatives

\[
 p'_{K}(0^+)=m(K)^2,\qquad p'_{K}(0^-)=-m(K)^2,
\]

where \(m(K)\) is the planar plus-state spontaneous magnetization.  The
proof takes the finite-window limit before the window radius tends to infinity,
so it does not incorrectly infer the derivative from an even finite periodic
box.  At a planar critical pair \(m(K)=0\).

The manuscript also gives a finite-stack simultaneous-limit corollary.  It is
a consequence of the pressure theorem and its boundary estimate, rather than
an independent input to the theorem.

## External inputs that must remain explicit

The proof uses the zero-mass planar scaling theorems of Chelkak--Izyurov--
Mahfouf, the wired one-point estimates of Chelkak--Hongler--Izyurov, the FK
RSW and arbitrary-wiring estimates of Duminil-Copin--Li--Manolescu, and the
integrability estimate of Caravenna--Sun--Zygouras.  It also uses the
random-current switching inequality for the even moments.  The manuscript
states the domain, angle, and boundary restrictions needed at each use.  A
submission should preserve the exact citation and theorem-number mapping,
because the fixed nondegenerate critical pair is essential for the uniform
angle constants.

The pressure comparison with a thick stack uses Griffiths monotonicity and
Hölder/Kelly--Sherman inequalities.  The thermodynamic bridge is valid only
after the horizontal area limit at fixed \(h,k\), followed by the mesh and
window limits in the order written in Sections 4--6.  A reader should not
replace that order by an unrestricted simultaneous limit without invoking the
corollary in Section 6.

## Editorial changes required before circulation

1. In Section 8, the sentence that both planar couplings can tend to infinity
   should be marked as a check for the general derivative theorem, not as a
   limit along the rectangular critical curve.  Along that critical curve the
   product of the two \(\sinh(2K_j)\) is one, so the two couplings cannot both
   diverge.
2. Keep the phrase “fixed nondegenerate rectangular critical pair” in the
   abstract and theorem statement.  Uniformity as a critical pair approaches
   an axis-degenerate endpoint is not proved.
3. Keep the \(8/7\) statement labelled as a direction in coupling space.  Do
   not call it a three-dimensional isotropic critical exponent or a solution
   for nonzero interplane coupling.
4. The Liu--Stanley attribution concerns an interchange-of-limits calculation
   and is not needed for the present zero-field derivative proof.  It should
   remain labelled as historical context rather than as a logical input.
5. The square-lattice numbers are certified by the listed scripts, but an
   external submission should ship those scripts and the exact rational
   endpoint data because the proof is not a numerical fit.

## Classification

**Strictly established in this project.**  The fixed-plane weak-coupling
pressure asymptotic, positivity of its lattice amplitude, the anisotropy ratio,
the square amplitude interval, and the signed one-sided derivative at the
decoupling plane, subject to the stated planar scaling inputs and limit order.

**Completed but requiring ordinary external referee verification.**  The
passage from the conditional FK boundary event to the uniform \(O(k)\) line
cost, the random-current odd-moment bookkeeping in the upper endpoint, and
the theorem-number normalizations in the cited planar papers.  The project
has replayed all finite arithmetic and has prior internal audits for these
steps, but no outside referee has checked the full proof.

**Not established.**  A closed free energy for the isotropic three-dimensional
model, its isotropic critical temperature or any exact bulk critical exponent,
or uniform control when the rectangular critical pair degenerates.

## Verdict

The manuscript can be circulated as a standalone rigorous result about the
weakly coupled stack of critical two-dimensional Ising planes, with the four
editorial qualifications above.  It must be kept separate from the main
three-dimensional Ising strict-solution claim.
