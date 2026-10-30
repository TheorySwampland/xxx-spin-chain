# Stationary KPZ research report

Date: 2026-10-29. **Verdict: unresolved.** The exploration has neither proved nor disproved the specified zero-field XXX-chain limit. Its strongest microscopic result is a divergent Abel current response, excluding finite ordinary second-moment diffusion. A weak-field comparison supplies a controlled regulator window. Neither result identifies an exponent or the stationary profile. The derivations await independent review.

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

## Divergent microscopic current response

For the physical current \(j_x=(\boldsymbol S_x\times\boldsymbol S_{x+1})^z\), define

\[
G(t)=\sum_x\tau(\alpha_t(j_x)j_0),\qquad
\widetilde G(z)=\int_0^\infty e^{-zt}G(t)\,dt.
\]

The [conserved-charge construction](../work/conserved-charge-dressing.md) gives

\[
\boxed{\liminf_{z\downarrow0}\widetilde G(z)=+\infty.}
\]

The proof uses smoothly cut products of magnetization with scalar conserved charges. A [canonical density gauge](../work/current-gauge-bound.md) bounds their full current Gram by twice their charge Gram. A sparse higher-auxiliary-spin transfer-charge family then has unbounded static contact capacity. Its Hilbert–Schmidt locality, contact overlaps and Gram estimates are derived from the selected-ray singlet Jacobi matrix; no conjectured closed all-spin kernel or full auxiliary gap is assumed.

Each finite charge family is fixed before the low-frequency limit, and the family is enlarged afterward. This proves divergence without a rate. The exact identity \(M_2''=8G\) implies

\[
\limsup_{t\to\infty}\frac{M_2(t)}t=\infty,
\qquad M_2(t)=4\sum_xx^2C(x,t).
\]

Thus finite ordinary second-moment diffusion is excluded. A ballistic contribution has not been independently excluded by this argument, and no pointwise exponent or momentum-dependent profile follows. The target's Schwartz convergence and microscopic moment convergence remain distinct requirements.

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

The leakage is larger than the \(|k|^3\) scale that would suggest a \(|k|^{3/2}\) frequency. Its leading operator is spin-current acceleration crossed with a distant spin. The [next local return](../work/current-acceleration-return.md) constructs an explicit weight-five correction reducing that leading leakage by \(13/19\). A Yangian-derived annihilator also proves that a correction suppressing it to the smaller scale must have range at least of order \(|k|^{-1}\). Fixed-range completion cannot do this; nonlocal dressing is necessary.

A separate [fusion-path representation](../work/fusion-path-dynamics.md) connects the SU(2) static law to a coherent rank-one tensor channel. The [local defect vertex](../work/fusion-defect-resolvent.md) obeys an exact rational Yang–Baxter identity, but a single spin defect branches into a pair. Two thirds of the local spin source norm remains in adjacent total-spin sectors at large volume. Vacuum cancellation, a spatial Bessel law, and large spin therefore do not close the finite-momentum temporal contraction.

The [energy-current bias identity](../work/boost-identity.md) also fixes the correlation first-moment response to \(t/4\) after susceptibility normalization. It is a separate exact constraint, not a profile identification.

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

## A controlled field-to-zero comparison

There is now a microscopic way to specify a sufficient regulator window. The [weak-field transfer bound](../work/weak-field-transfer.md) proves that connected spin correlations in \(e^{2h(t)M}\) and in the product trace agree against every Schwartz test on the \(t^{2/3}\) spatial scale if

\[
h(t)^2t\longrightarrow0.
\]

The argument combines spin-flip symmetry, an exact even-state density norm, uniform fourth moments of normalized spin packets, and locality. Equivalently, at \(k=\varepsilon p,\ z_{\rm micro}=\varepsilon^{3/2}z\), a field \(h_\varepsilon=o(\varepsilon^{3/4})\) can be removed from the averaged resolvent.

This transfers a finite-field result only if that result is proved uniformly in the specified window. The conventional \(h\asymp t^{-1/3}\) prescription is outside the comparison established here. Improving the window requires additional dynamical estimates.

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

The [boundary dynamics calculation](../work/spin-boundary-dynamics.md) retains a finite-string conserved moment and derives its complete material-pressure force and residual memory. The force has a nonzero functional curl, so it is not generically a closed scalar pressure. At zero field the scalar boundary regulator has susceptibility \(1/12\), rather than the physical component's \(1/4\), and its velocity tangent is singular. These are quantitative indications of the missing orientation and residual-sector dynamics. Time smoothing controls the tangent at a fixed positive field ratio, but not uniformly in the zero-field boundary limit.

The invariant fluctuation law must also be constructed. On cells \(L=\ell h^{-2}\), the [exact spin calculation](../work/critical-cell-fluctuation.md) gives

\[
h(M_L-L\tanh h/2)\Longrightarrow{\cal N}(0,\ell/4).
\]

A fixed giant-label bin contains only order-one particles on that cell. Independent counts with frozen dressed charges match the variance but have a nonzero fourth cumulant. The [full SU(2) cell law](../work/giant-static-law.md) provides an exact collective completion for the physical radius and magnetization, including magnetic descendants of order \(h^{-1}\). The Yang–Yang entropy and magnetic-tilt dilation show how available-state density and dressed charge must vary together. They do not yet give a joint spatial giant-label measure or its nonlinear spin functional.

The local energy-current density is not a ready replacement for that missing slow variable. Its [exact current Hessian](../work/local-current-hessian.md) couples to energy and further conserved charges. Likewise, the [two-field](../work/hydrodynamic-route.md) and [matrix Burgers](../work/matrix-route.md) models remain conditional descriptions; neither their symmetries nor known neighboring stochastic models establish the required microscopic profile.

## Current assessment and continuation

The divergent microscopic Abel response is substantial transport information, but it does not determine the conjecture. The profile-sensitive exclusions also remain relevant: a scalar power-law memory and the full linear giant surrogate give different profiles, while a low-weight microscopic truncation has a nearly complete zero atom whose explicit mode leaks under the full generator.

Two directions remain concrete:

1. Make the nonlocal charge dressing quantitative in frequency and momentum, tracking auxiliary-spin locality lengths and separation-cutoff errors. The current proof takes an iterated limit and gives no rate. A rank-one defect transfer relation offers an alternative organization of the same coherence problem.
2. Control the oriented boundary-pressure memory directly at zero field or uniformly in the proven weak-field transfer window. The collective fluctuation law must reproduce the exact static spin constraints and retain the calculated nonlinear vertex. A finite two-field coefficient or the excluded linear propagator cannot be inserted without deriving that reduction.

Any candidate result must be compared with the exact averaged-resolvent target, including its momentum dependence and one time-independent scale. An alternative profile becomes a counterexample only after it is established for the actual zero-field Hamiltonian covariance.

The focused primary-source assessment has found no proof or counterexample beyond the input's baseline; this is not an exhaustive absence theorem. The research remains active, with the microscopic long-time asymptotic still unproved.
