# The zero-field spin mode is a giant-label boundary limit

Date: 2026-10-29. Status: analytic consequence of the finite-field TBA scaling formulas, not independently reviewed. No numerical calculation was performed.

The original problem fixes the magnetic field to zero before taking long time. A vanishing-field giant-string construction does not automatically preserve that order. In the observation-scale label variables, the susceptibility of a state with a small magnetic-field ratio escapes to infinite labels as that ratio tends to zero. The physical spin fluctuation remains nondegenerate, so setting the field ratio to zero inside a finite-label integral loses the spin mode.

This gives a precise reason why the profile of the finite-field linear giant surrogate is not a counterexample to the microscopic conjecture. It also identifies a boundary sector that a zero-field nonlinear theory must retain.

## Separate the observation scale from the magnetic field

Use a small observation parameter \(\varepsilon>0\), with

\[
\xi=(s+1)\varepsilon,\qquad y=\varepsilon u,\qquad
X=\varepsilon^2x,\qquad T=\varepsilon^3t.
\]

Let the actual magnetic parameter in the auxiliary state be

\[
h_{\rm phys}=\gamma\varepsilon,\qquad
\rho\propto e^{2\gamma\varepsilon M},\qquad \gamma>0.
\]

The dimensionless ratio \(\gamma\) is unrelated to the length constant \(a\) in the KPZ conjecture. The original microscopic state corresponds to \(h_{\rm phys}=0\), not to a prescribed nonzero \(\gamma\).

Write \(r,N,q,W,V,\mathcal T\) for the unit-ratio giant data in [the measure](giant-string-measure.md) and [diffusion](giant-diffusion.md) notes. In the fixed observation labels, the finite magnetic-ratio data are

\[
\begin{aligned}
\bar n_\gamma(\xi)&=\gamma^2\operatorname{csch}^2(\gamma\xi),\\
r_\gamma(\xi,y)&=\gamma^2r(\gamma\xi,\gamma y),\\
N_\gamma(\xi,y)&=\gamma^4N(\gamma\xi,\gamma y),\\
q_\gamma(\xi)&=\gamma^{-1}q(\gamma\xi),\\
W_\gamma(\xi,y)&=\gamma^2W(\gamma\xi,\gamma y),\\
V_\gamma(\xi,y)&=\gamma V(\gamma\xi,\gamma y).
\end{aligned}
\tag{1}
\]

These follow by using \(h_{\rm phys}\), rather than \(\varepsilon\), in the exact finite-field formulas. In particular,

\[
\int W_\gamma\,d\xi\,dy=\frac14
\qquad\text{for every }\gamma>0.
\tag{2}
\]

The finite magnetic-tilt identity in [the collective static law](giant-static-law.md) is the same dilation.

## Loss of susceptibility on every finite label set

At fixed \(\xi>0,y\), let \(d=y^2+\xi^2/4\). Taking \(\gamma\downarrow0\) in (1) gives

\[
\bar n_\gamma\longrightarrow\frac1{\xi^2},\qquad
r_\gamma\longrightarrow r_0:=\frac{\xi^2}{4\pi d^2},\qquad
N_\gamma\longrightarrow N_0:=\frac1{4\pi d^2},
\]

\[
q_\gamma(\xi)=\frac{\gamma\xi^2}{3}+O(\gamma^3),\qquad
V_\gamma\longrightarrow V_0:=\frac{2y}{d}.
\tag{3}
\]

Thus the limiting finite-label thermodynamic background and velocities are nonzero, but the dressed spin weight vanishes:

\[
W_\gamma(\xi,y)
=\frac{\gamma^2\xi^4}{36\pi d^2}+O(\gamma^4).
\]

More generally, for every compact \(K\subset(0,\infty)\times\mathbb R\),

\[
\boxed{\int_KW_\gamma\,d\xi\,dy\longrightarrow0,}
\qquad
\boxed{\int W_\gamma\,d\xi\,dy=\frac14.}
\tag{4}
\]

The first assertion also follows without a local expansion: change variables to \((\zeta,v)=(\gamma\xi,\gamma y)\), so the integral is the mass of the integrable density \(W\) on the shrinking set \(\gamma K\). The normalized susceptibility measure is not tight in the observation-scale label plane as \(\gamma\to0\).

The statement is sharper than the failure of a fixed string cutoff. Even an entire fixed compact sector of strings with \(s\asymp\varepsilon^{-1}\) loses its spin susceptibility when the physical field is taken much smaller than \(\varepsilon\). The weight moves to labels of order \(\gamma^{-1}\), corresponding to still larger strings.

In whitened mode coordinates, let

\[
f_\gamma=q_\gamma\sqrt{N_\gamma}
=\gamma f(\gamma\xi,\gamma y),\qquad f=q\sqrt N.
\]

The dilation \(U_\gamma f=\gamma f(\gamma\xi,\gamma y)\) is unitary on \(L^2(d\xi\,dy)\). Hence

\[
\|f_\gamma\|_2^2=\frac14,\qquad
f_\gamma\rightharpoonup0
\quad(\gamma\downarrow0),
\tag{5}
\]

with no strong limit. Weak convergence follows first against compact-label tests and then by \(L^2\) density. A pointwise zero-field replacement of the dressed charge therefore removes the physical spin vector from this Hilbert-space representation.

## Physical spin does not disappear

The loss in (4) is a failure of uniform label representation, not a loss of the microscopic susceptibility. For \(L_\varepsilon=\lfloor\ell\varepsilon^{-2}\rfloor\), the exact product-spin calculation gives

\[
\varepsilon\left(M_{L_\varepsilon}
-\frac{L_\varepsilon}{2}\tanh(\gamma\varepsilon)\right)
\Longrightarrow {\cal N}(0,\ell/4)
\]

for every fixed \(\gamma\), including \(\gamma=0\). The joint SU(2) radius and magnetization law in [the collective static note](giant-static-law.md) also has a nondegenerate \(\gamma\to0\) limit: the conditional magnetization is uniform over the allowed orientation interval at a fixed radius.

Thus there is a concrete matching requirement. A zero-field description must retain the collective orientation or equivalent boundary charge that carries the finite spin variance, even though the charge assigned to every fixed giant-label mode in (3) vanishes. The calculations do not identify a block's total-spin radius with one infinite Bethe string; they demonstrate the missing boundary information without making that identification.

## Exact dilation of the linear giant surrogate

The finite-ratio linear GHD family makes the order-of-limits issue especially transparent. Its dressed scattering kernel obeys

\[
\mathcal T_\gamma(\xi,y;\xi',y')
=\mathcal T(\gamma\xi,\gamma y;\gamma\xi',\gamma y').
\]

In the whitened occupation space, let \(\mathscr D_\gamma\) denote the full diffusion operator, with the factor \(1/2\) retained in its spatial equation. The pair form gives

\[
U_\gamma^{-1}V_\gamma U_\gamma=\gamma V,\qquad
U_\gamma^{-1}\mathscr D_\gamma U_\gamma
=\gamma^{-1}\mathscr D.
\tag{6}
\]

For example the diagonal rate transforms as
\(d_\gamma(\xi,y)=\gamma^{-1}d(\gamma\xi,\gamma y)\).
Equation (6) follows by substituting (1) in the pair form and changing both label variables; it also holds for consistently dilated minimal label cutoffs.

For the normalized linear-surrogate spin correlation,

\[
F_\gamma^{\rm lin}(k,T)
=4\left\langle f_\gamma,
\exp\left[-ikV_\gamma T-\frac{k^2T}{2}\mathscr D_\gamma\right]
f_\gamma\right\rangle,
\]

one consequently obtains

\[
\boxed{
F_\gamma^{\rm lin}(k,T)
=F_1^{\rm lin}\left(\frac{k}{\gamma^2},\gamma^3T\right).
}
\tag{7}
\]

This identity concerns the well-defined linear surrogate in [the spin diffusion resolvent](spin-diffusion-resolvent.md), not the quantum correlation.

Two associated quantities scale in opposite directions. The susceptibility-weighted velocity law is the pushforward of \(P\) under \(v\mapsto\gamma v\), while the finite diagonal spin diffusion form satisfies

\[
\int W_\gamma d_\gamma\,d\xi\,dy
=\frac1\gamma\int Wd\,d\xi\,dy.
\tag{8}
\]

Thus the ballistic velocity distribution collapses toward zero while this broadening coefficient diverges. The joint label and time limit is singular; the finite-ratio propagator cannot be extrapolated by simply setting \(\gamma=0\) in its coefficients or charge vector.

## Consequence for the conjecture

The linear surrogate has been shown to preserve a nonanalytic Fourier signature inconsistent with the specified finite-variance profile. Equations (4)–(8) explain why that exclusion applies to the surrogate and its chosen order of limits, not to the original tracial Hamiltonian.

Any affirmative route through giant strings must make three distinct passages explicit: a regulator-dependent thermodynamic representation, its singular zero-field spin or orientation sector, and the long-time nonlinear microscopic covariance. The first passage alone does not supply the latter two. Conversely, disproving the original conjecture would require showing that the physical zero-field covariance actually inherits the alternative surrogate profile or another limiting obstruction; no such inheritance is established here.
