# Stationary KPZ research report

Date: 2026-10-29. **Verdict: unresolved.** The exploration has neither proved nor disproved the specified zero-field XXX-chain limit. It has obtained exact microscopic representations and bounds, excluded several incomplete effective descriptions, and isolated the nonlinear and boundary information that remains missing. The derivations await independent review.

## Fixed question

The task asks whether one constant \(a>0\) gives

\[
4\sum_{x\in\mathbb Z}C(x,t)
\varphi\!\left(\frac{x}{at^{2/3}}\right)
\longrightarrow
\int_{\mathbb R}f_{\mathrm{KPZ}}(u)\varphi(u)\,du
\]

for every complex Schwartz test, with the thermodynamic limit taken first and the magnetic field fixed to zero. The exact variance-one stationary density profile is specified in [the authoritative input](../input/98-xxx-stationary-kpz-scaling.md). The exponent, a current-variance asymptotic, or higher transferred-current statistics alone do not settle this question.

No numerical simulation has been used. A targeted [exact Pauli calculation](../work/local-current-algebra.py) supports the local-current identities; the remaining calculations are analytic. The [unit guide](../README.md) indexes the complete derivation record.

## Exact microscopic target

For \(F(k,t)=4\sum_xC(x,t)e^{-ikx}\), compression of unitary Heisenberg evolution gives the uniform bound \(|F(k,t)|\leq1\). The conjecture is consequently equivalent to weak-* \(L^\infty\) convergence of the rescaled Fourier multiplier; subsequential compactness is already available without a uniform total-variation bound on the signed spatial correlations. Temporal spectral positivity gives a symmetric probability measure with

\[
F(k,t)=\int\cos(\omega t)\,d\nu_k(\omega),
\qquad
\int\omega^2\,d\nu_k=1-\cos k.
\]

The [exact structure](../work/exact-structure.md) and [resolvent criterion](../work/resolvent-criterion.md) further prove that the original statement is equivalent to

\[
\int\psi(p)\varepsilon^{3/2}
R(\varepsilon p,\varepsilon^{3/2}z)\,dp
\longrightarrow
\int\psi(p)\int_0^\infty e^{-z\tau}
\widehat f_{\mathrm{KPZ}}(ap\tau^{2/3})\,d\tau\,dp,
\]

where \(R(k,z)=\int_0^\infty e^{-zt}F(k,t)\,dt\), for all Schwartz \(\psi\) and \(z>0\). Positivity of the temporal spectral measure controls the inverse passage from resolvents to time correlations. Pointwise convergence in momentum is unnecessary.

The [thermal-resolvent construction](../work/thermal-resolvent.md) provides a positive Hamiltonian spectral sum and an exact block continued fraction in Pauli weight. The Liouvillian changes that weight by one; even truncations increase from below and odd truncations decrease from above. Frequency and weight cutoffs have explicit errors. At frequency \(\varepsilon^{3/2}z\), a weight cutoff of order \(\varepsilon^{-3/2}[1+\log(1/\delta)]\) suffices for fixed scaled accuracy \(\delta\). This is a controlled representation, not an evaluation of its limiting profile.

## What the first microscopic blocks show

The [third-weight calculation](../work/weight-resolvent-asymptotic.md) solves the momentum fiber through weight three as a half-line Jacobi problem. It gives explicit two-sided bounds for the full density resolvent. The truncated model has a zero-frequency atom of weight

\[
Z_3(k)=1-|k|+O(k^2),
\]

with a gap of at least \(|\sin(k/2)|\) to its nonzero spectrum. Its explicit dressed zero mode, however, leaks into the next sector with squared norm

\[
\|P_4\mathcal L v_k\|^2=\frac{|k|}{2}+O(k^2).
\]

The leakage is larger than the \(|k|^3\) scale that would suggest a \(|k|^{3/2}\) frequency. Its leading operator is spin-current acceleration crossed with a distant spin. Optimizing the corresponding trial vector improves the lower bound but still does not squeeze the resolvent to the KPZ target. This identifies a specific next return channel, rather than just an unspecified higher-order correction.

A separate [fusion-path representation](../work/fusion-path-dynamics.md) connects the exact SU(2) static law to the microscopic Hamiltonian. It supplies local corner-recoupling amplitudes and explicit spin insertions. The static radius path is a spatial Bessel process, but the spin covariance evolves in a coherent rank-one tensor channel between pairs of paths. Eliminating those coherences produces memory. Neither the spatial Bessel law nor a classical corner-flip generator determines the physical-time profile.

Other exact constraints remain useful but weaker: the [bilocal-charge bound](../work/transport-bound.md) excludes sublinear growth of the normalized second moment, and the [energy-current bias identity](../work/boost-identity.md) fixes its correlation first-moment response to \(t/4\) after susceptibility normalization. They do not identify the stationary shape.

## The complete linear giant surrogate has a different profile

At a weak nonzero homogeneous field, the [giant-string measure](../work/giant-string-measure.md) gives an explicit susceptibility density \(W\) of mass \(1/4\). Its normalized free-streaming velocity law satisfies

\[
P(|v|>R)\sim\frac4{9R^2},
\qquad
1-\widehat P(k)\sim\frac49k^2\log\frac1{|k|}.
\]

The [full diffusion calculation](../work/giant-diffusion.md) retains diagonal and off-diagonal mode coupling, with a screened continuum scattering kernel and a nonnegative pair form. The [spin-channel analysis](../work/spin-diffusion-resolvent.md) proves the global diagonal form bound \(M_D=\int Wd<\infty\), constructs a specified minimal contraction semigroup, and derives

\[
\boxed{|F_{\mathrm{lin}}(k,T)-\widehat P(kT)|
\leq4M_Dk^2T.}
\]

Thus diffusion does not remove the logarithmic Fourier singularity at fixed \(T>0\). The surrogate's subsequent long-time profile is ballistic \(P\); its \(T^{2/3}\)-scaled distribution tends to zero. This excludes the complete frozen-background **linear** giant theory as a source of the required KPZ profile, not merely a diagonal diffusion approximation.

This result is not a microscopic counterexample. The [zero-field boundary calculation](../work/zero-field-boundary.md) separates the observation parameter \(\varepsilon\) from the actual field \(\gamma\varepsilon\). Its spin weight obeys

\[
W_\gamma(\xi,y)=\gamma^2W(\gamma\xi,\gamma y),
\qquad
\int W_\gamma=\frac14,
\qquad
\int_KW_\gamma\longrightarrow0
\]

on every fixed compact giant-label set as \(\gamma\downarrow0\). The physical Gaussian spin variance remains finite. Setting the field to zero inside the finite-label formula loses the spin mode; susceptibility resides in a singular boundary or collective orientation sector. No theorem identifies the original zero-field quantum correlation with the excluded finite-field linear surrogate.

## Nonlinear information and the missing collective law

The [nonthermal boost](../work/nonthermal-boost.md) is controlled within TBA for small bounded perturbations on compact giant shells: an energy-current bias shifts all rescaled velocities by the same amount while preserving leading occupations and scattering. This constrains the velocity functional, but the drift is a fast-background datum. The explicit family

\[
j_m=m(\phi+b),\qquad
j_\phi=\frac{m^2+\lambda\phi^2}{2}+b\phi
\]

has common-frame covariance for every \(\lambda\). Hence the boost does not select the slow self-coupling without an additional identification and closure.

The [current-Hessian calculation](../work/giant-vertex.md) supplies nonlinear data rather than an assumed coupling:

\[
\mathcal V_m(a,b)=
\mathcal T(a,b)\sqrt{N(a)N(b)}
[V(a)-V(b)]
\left[\frac{q(a)}{r(a)}-\frac{q(b)}{r(b)}\right].
\]

It vanishes on equal-velocity pairs. Its square divided by relative speed gives the full finite Onsager pair integral. The instantaneous vertex and its natural spin/current projection, however, have logarithmically divergent norms at the small-string edge. The projected mixed coefficient depends on the cutoff. This is a concrete nonlinear resummation problem; it does not prove a logarithmic time correction in the quantum chain.

The invariant fluctuation law must also be constructed. On cells \(L=\ell h^{-2}\), the [exact spin calculation](../work/critical-cell-fluctuation.md) gives

\[
h(M_L-L\tanh h/2)\Longrightarrow{\cal N}(0,\ell/4).
\]

A fixed giant-label bin contains only order-one particles on that cell. Independent counts with frozen dressed charges match the variance but have a nonzero fourth cumulant. The [full SU(2) cell law](../work/giant-static-law.md) provides an exact collective completion for the physical radius and magnetization, including magnetic descendants of order \(h^{-1}\). The Yang–Yang entropy and magnetic-tilt dilation show how available-state density and dressed charge must vary together. They do not yet give a joint spatial giant-label measure or its nonlinear spin functional.

The local energy-current density is not a ready replacement for that missing slow variable. Its [exact current Hessian](../work/local-current-hessian.md) couples to energy and further conserved charges. Likewise, the [two-field](../work/hydrodynamic-route.md) and [matrix Burgers](../work/matrix-route.md) models remain conditional descriptions; neither their symmetries nor known neighboring stochastic models establish the required microscopic profile.

## Current assessment and continuation

The strongest result is a set of profile-sensitive exclusions and exact representations, not a truth-value determination. A scalar power-law memory gives the wrong profile; the full linear giant surrogate also gives the wrong profile; and a low-weight microscopic truncation has a nearly complete zero atom whose explicit mode is not conserved by the full generator. These findings remove incomplete affirmative routes without refuting the specified conjecture.

Two directions remain concrete:

1. Analyze the weight-four return operator in the spin-current-acceleration–spin channel and construct the next controlled dressing. The doubled fusion-path rank-one resolvent supplies an alternative exact organization of the same microscopic coherence problem.
2. Retain the singular zero-field spin/orientation sector and resum the calculated nonlinear current vertex with a collective fluctuation law satisfying the exact static constraints. A finite two-field coefficient, independent giant counts, or the finite-field linear propagator cannot be inserted without deriving that reduction.

Any candidate result must be compared with the exact averaged-resolvent target, including its momentum dependence and one time-independent scale. An alternative profile becomes a counterexample only after it is established for the actual zero-field Hamiltonian covariance.

The focused primary-source assessment has found no proof or counterexample beyond the input's baseline; this is not an exhaustive absence theorem. The research remains active, with the microscopic long-time asymptotic still unproved.
