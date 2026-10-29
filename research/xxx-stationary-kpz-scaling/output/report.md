# Stationary KPZ research report

Date: 2026-10-29. **Verdict: unresolved.** The specified infinite-temperature, infinite-volume XXX two-point limit has neither a proof nor a counterexample in this exploration. The work below sharpens the analytic target and rules out several incomplete routes to a conclusion. The derivations are not independently reviewed.

## Scope

The question is whether one fixed \(a>0\) gives

\[
4\sum_{x\in\mathbb Z}C(x,t)\,
\varphi\!\left(\frac{x}{at^{2/3}}\right)
\longrightarrow
\int_{\mathbb R}f_{\mathrm{KPZ}}(u)\varphi(u)\,du
\]

for every complex Schwartz test, with the thermodynamic limit taken first and the exact variance-one stationary density profile specified in [the authoritative input](../input/98-xxx-stationary-kpz-scaling.md). Neither a transport exponent nor higher-current statistics decide this question. No numerical computation was used.

## Exact analytic result

Let \(F(k,t)=4\sum_xC(x,t)e^{-ikx}\). Compressing unitary Heisenberg evolution to the orthonormal one-spin subspace of tracial operator Hilbert space proves

\[
|F(k,t)|\leq1
\]

uniformly in momentum and time. Therefore the desired convergence is exactly weak-* convergence of \(F(q/(at^{2/3}),t)\) to \(\widehat f_{\mathrm{KPZ}}(q)\) in \(L^\infty\). Subsequence compactness already follows; a bound on total variation of the signed spatial measure is unnecessary for the stated topology. Identification of the limit remains the substantive problem. See [the complete derivation](../work/exact-structure.md).

Temporal spectral positivity also yields

\[
F(k,t)=\int\cos(\omega t)\,d\nu_k(\omega),\qquad
\nu_k(\mathbb R)=1,\qquad
\int\omega^2\,d\nu_k=1-\cos k.
\]

Exact current identities give \(0\leq4\sum_xx^2C(x,t)\leq t^2/2\). These identities are compatible with KPZ scaling and do not imply convergence of spatial moments.

There is also a concrete microscopic drift-response datum. Let \(M=\sum_xS_x^z\) and \(Q_3=\sum_x\boldsymbol S_x\cdot(\boldsymbol S_{x+1}\times\boldsymbol S_{x+2})\), the conserved energy current with this sign convention. In the stationary family proportional to \(e^{\mu M+\nu Q_3}\), local product traces give

\[
\left.\partial_\mu\partial_\nu\langle j_0^z\rangle\right|_0=\frac1{16},
\qquad
\left.\partial_\mu\langle S_0^z\rangle\right|_0=\frac14.
\]

Thus the spin-current slope with respect to magnetization has derivative \(v_{\mathrm{spin}}'(0)=1/4\) under the energy-current bias. This constrains a proposed velocity field's normalization; it does not establish a moving KPZ profile or determine that field's self-current. The [hydrodynamic note](../work/hydrodynamic-route.md) derives conservation of \(Q_3\) and the surviving local traces.

A more targeted result uses

\[
R(k,z)=\int_0^\infty e^{-zt}F(k,t)\,dt,\qquad z>0.
\]

For a fixed \(a>0\), the original conjecture is equivalent to

\[
\int_{\mathbb R}\psi(p)\,
\varepsilon^{3/2}R(\varepsilon p,\varepsilon^{3/2}z)\,dp
\longrightarrow
\int_{\mathbb R}\psi(p)
\int_0^\infty e^{-z\tau}
\widehat f_{\mathrm{KPZ}}(ap\tau^{2/3})\,d\tau\,dp
\]

for every Schwartz \(\psi\) and every \(z>0\). Positive temporal spectral measures make the converse possible: the target normalization prevents frequency mass from escaping, and weak convergence of those measures recovers the time correlation. This is an equivalence at the requested topology, not an assumption of pointwise Fourier convergence. See [the resolvent theorem](../work/resolvent-criterion.md).

## Profile information in the current memory

A finite-volume Schur complement, followed by the thermodynamic limit, gives

\[
R(k,z)=\frac1{z+4\sin^2(k/2)\mathcal K(k,z)},
\]

where \(\mathcal K\) is a projected current resolvent. The conjecture requires information about its joint limit at \(k=\varepsilon p\), \(z=\varepsilon^{3/2}\zeta\), inside the averaged reciprocal above.

The closure \(\varepsilon^{1/2}\mathcal K\to D\zeta^{-1/3}\), independent of \(p\), gives a Mittag–Leffler Fourier profile and a Wright-function spatial profile with a nonzero cusp slope at the origin. It has spreading exponent \(2/3\), but cannot equal the smooth specified KPZ profile after any dilation. The [memory calculation](../work/memory-route.md) gives the inversion and the target-dependent momentum correction explicitly.

This is a failure of a proposed closure, not a counterexample for XXX. It shows why even an exact zero-momentum power law would leave essential shape information undetermined.

## Coupling selection in effective hydrodynamics

A source update changes the relevant effective equation. [De Nardis–Gopalakrishnan–Vasseur v5](https://arxiv.org/html/2212.03696v5) adds a velocity self-current absent from the v3 cited in the input. The normalized nonlinear flux is

\[
Q(m,\phi)=\left(m\phi,\frac{m^2+\lambda\phi^2}{2}\right).
\]

The stationary Gaussian measure and the basic spin and spatial symmetries allow a free \(\lambda\). The polarized quadratic product is associative only at \(\lambda=1\), which proves that a constant invertible linear transformation can yield two independent Burgers nonlinearities only at that value. At \(\lambda=1\), equal diffusivities and matching noises give a conditional mechanism for the KPZ two-point covariance.

The mapping \(X=Y=1/\lambda\), for \(\lambda>0\), connects this family directly to [Spohn's coupled-equation study](https://arxiv.org/html/2504.04162v2). Its evidence for parameter-dependent profiles makes coupling selection a concrete unresolved issue. Neither effective theory proves the microscopic limit.

Extending the closure to a full spin vector still leaves \(\lambda\) free. In that vector-plus-scalar model, transverse couplings obstruct linear decoupling into independent Burgers modes even at \(\lambda=1\). Conversely, a genuine boost covariance would select \(\lambda=1\) in the longitudinal model, but such a microscopic Ward identity has not been established. These conditional statements, including their scope, are derived in [the hydrodynamic note](../work/hydrodynamic-route.md).

At \(\lambda=1\), the inviscid vector closure is a Hermitian matrix Burgers equation for \(U=\phi I+\boldsymbol m\cdot\boldsymbol\sigma\). Its eigenvalue variables have radial coupling and a nonfactorizing stationary law once fluctuations are included. This provides a possible connection to matrix stochastic evolution, with no claim that it describes the quantum chain.

## Singular integrable limit

The exact permutation identity \(h_{x,x+1}=P_{x,x+1}/2-I/4\) does not transfer an exclusion-process theorem to real-time quantum dynamics. The two-time kernel \(|\langle\eta|e^{-itH_L}|\xi\rangle|^2\) is doubly stochastic but fails the semigroup law; a one-bond calculation already demonstrates this.

At infinite temperature with a small-field regulator, thermodynamic Bethe ansatz gives a second obstruction. Every fixed string species has dressed magnetization tending to zero with the field. Every finite string cutoff therefore loses the full zero-field susceptibility, although the exact susceptibility tends to \(1/4\). An unbounded string resummation is necessary even for static normalization.

In a susceptibility-normalized continuum description, a velocity-moment projection onto two fields also leaves a residual with strictly positive variance whenever the squared effective velocity varies over the thermal support. Static equilibrium data can compute a projection coefficient; they cannot make the discarded slow hierarchy vanish. The precise assumptions, derivation, form-factor starting points, and missing dynamical input are in [the integrable note](../work/integrable-route.md).

Retaining the residual by a Schur complement shows that its memory term has the same scaling order as frequency in the frozen giant-string hierarchy. This makes the missing dynamical elimination estimate explicit; it does not establish whether the residual changes the microscopic limiting profile.

## Continuation priority

The strongest next direction is to control the averaged resolvent through a thermal resummation uniform in the giant-string regime. Kinetic arguments suggest string size and rapidity of order \(t^{1/3}\), with position of order \(t^{2/3}\); this scaling prescription itself has not been established as a microscopic limit here.

Two concrete routes remain:

1. Develop a thermal form-factor or resolvent representation with uniform estimates on this regime, retaining the momentum dependence needed by the exact criterion.
2. Derive the continuum giant-string fluctuation theory with its residual slow modes, then compute its magnetization covariance or a symmetry identity that fixes it. An assumed two-field truncation is insufficient.

A negative resolution would require an actual microscopic alternative profile, leading scale, or failure of the specified distributional convergence. None of the closure obstructions supplies that result.

The focused primary-source search found no proof or counterexample beyond the input's baseline; this is a bounded literature assessment. The research remains active. Its central unresolved estimate is the joint low-momentum, low-frequency asymptotic, with the thermodynamic limit already taken and errors controlled against the stated test functions.
