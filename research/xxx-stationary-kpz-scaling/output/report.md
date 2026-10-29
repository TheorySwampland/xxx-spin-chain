# Stationary KPZ research report

Date: 2026-10-29. **Verdict: unresolved.** The specified infinite-temperature, infinite-volume XXX two-point limit has neither a proof nor a counterexample in this exploration. The work establishes exact transport and response constraints, an equivalent resolvent target, and explicit giant-string data for a dynamical resummation. The derivations are not independently reviewed.

## Scope

The question is whether one fixed \(a>0\) gives

\[
4\sum_{x\in\mathbb Z}C(x,t)\,
\varphi\!\left(\frac{x}{at^{2/3}}\right)
\longrightarrow
\int_{\mathbb R}f_{\mathrm{KPZ}}(u)\varphi(u)\,du
\]

for every complex Schwartz test, with the thermodynamic limit taken first and the exact variance-one stationary density profile specified in [the authoritative input](../input/98-xxx-stationary-kpz-scaling.md). Neither a transport exponent nor higher-current statistics decide this question. No numerical simulation was used; a targeted exact symbolic calculation supports the local-current result below.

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

An optimized family of separation-weighted bilocal spin charges also gives an unconditional lower bound. With \(M_2(t)=4\sum_xx^2C(x,t)\) and \(\widetilde G(z)\) the Laplace transform of the total-current correlation per site,

\[
\liminf_{z\downarrow0}\widetilde G(z)\geq\frac18,
\qquad
\limsup_{t\to\infty}\frac{M_2(t)}t\geq1.
\]

The [transport calculation](../work/transport-bound.md) supplies the exact finite-\(z\) bound and its variational optimizer. It excludes \(M_2=o(t)\) without assuming mixing or a finite Green–Kubo integral. The entire chosen bilocal family gives a finite optimized low-frequency bound, so proving superdiffusion requires additional operator directions or dynamical information.

There is also a concrete microscopic drift-response datum. Let \(M=\sum_xS_x^z\) and \(Q_3=\sum_x\boldsymbol S_x\cdot(\boldsymbol S_{x+1}\times\boldsymbol S_{x+2})\), the conserved energy current with this sign convention. In the stationary family proportional to \(e^{\mu M+\nu Q_3}\), local product traces give

\[
\left.\partial_\mu\partial_\nu\langle j_0^z\rangle\right|_0=\frac1{16},
\qquad
\left.\partial_\mu\langle S_0^z\rangle\right|_0=\frac14.
\]

Thus the spin-current slope with respect to magnetization has derivative \(v_{\mathrm{spin}}'(0)=1/4\) under the energy-current bias. This constrains a proposed velocity field's normalization; it does not establish a moving KPZ profile or determine that field's self-current. The [hydrodynamic note](../work/hydrodynamic-route.md) derives conservation of \(Q_3\) and the surviving local traces.

The same response extends to an all-time correlation sum rule. If \(R_{\mathrm{bias}}(x,t)=\partial_\nu C_{0,\nu}(x,t)|_{\nu=0}\), then

\[
\sum_xR_{\mathrm{bias}}(x,t)=0,\qquad
4\sum_xxR_{\mathrm{bias}}(x,t)=\frac t4.
\]

The [boost analysis](../work/boost-identity.md) derives these identities and the microscopic lattice correction at short time. It separates a stationary-state bias by \(Q_3\) from changing the Hamiltonian to \(H+gQ_3\); those operations do not yield the same Ward identity.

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

The [thermal-resolvent analysis](../work/thermal-resolvent.md) gives a direct microscopic representation with controlled cutoffs. In the doubled spin chain, the Liouvillian changes Pauli weight by exactly one. Its one-spin resolvent is an exact block continued fraction; even weight truncations increase from below and odd truncations decrease from above. A locality estimate controls their error. At frequency \(\varepsilon^{3/2}z\), weight cutoff \(n=O(\varepsilon^{-3/2}[1+\log(1/\delta)])\) suffices for fixed scaled accuracy \(\delta\). A separate positive spectral bound controls the discarded energy-difference window.

This is an operational hierarchy at the required weak topology, but its blocks still contain arbitrary relative separations and the cutoff grows with the physical time scale. The static infinite-temperature transfer matrix's rank-one form does not collapse this dynamical problem.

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

At \(\lambda=1\), the vector closure is a Hermitian matrix Burgers equation for \(U=\phi I+\boldsymbol m\cdot\boldsymbol\sigma\). The [matrix analysis](../work/matrix-route.md) places the auxiliary torus equation within an existing coupled-KPZ construction and derives its Gaussian tangent-response formula. Standard matrix Cole–Hopf gives a different, one-sided nonlinearity; the tangent response also fails to preserve matrix positivity. The auxiliary triplet profile and its microscopic identification are both unresolved.

## Singular integrable limit

The exact permutation identity \(h_{x,x+1}=P_{x,x+1}/2-I/4\) does not transfer an exclusion-process theorem to real-time quantum dynamics. The two-time kernel \(|\langle\eta|e^{-itH_L}|\xi\rangle|^2\) is doubly stochastic but fails the semigroup law; a one-bond calculation already demonstrates this.

At infinite temperature with a small-field regulator, thermodynamic Bethe ansatz gives a second obstruction. Every fixed string species has dressed magnetization tending to zero with the field. Every finite string cutoff therefore loses the full zero-field susceptibility, although the exact susceptibility tends to \(1/4\). An unbounded string resummation is necessary even for static normalization.

In a susceptibility-normalized continuum description, a velocity-moment projection onto two fields also leaves a residual with strictly positive variance whenever the squared effective velocity varies over the thermal support. Static equilibrium data can compute a projection coefficient; they cannot make the discarded slow hierarchy vanish. The precise assumptions, derivation, form-factor starting points, and missing dynamical input are in [the integrable note](../work/integrable-route.md).

Retaining the residual by a Schur complement shows that its memory term has the same scaling order as frequency in the frozen giant-string hierarchy. This makes the missing dynamical elimination estimate explicit; it does not establish whether the residual changes the microscopic limiting profile.

## Explicit giant-string data

At infinite temperature with regulator \(e^{2hM}\), use \(\xi=(s+1)h\), \(y=hu\), and \(b=\xi\coth\xi\). The equilibrium susceptibility converges within TBA to the explicit positive density

\[
W(\xi,y)=
\operatorname{csch}^2\xi\,(b-1)^2\,
\frac{(b-1)y^2+(b+1)\xi^2/4}
{2\pi(y^2+\xi^2/4)^2}.
\]

Its total mass is exactly \(1/4\), with an elementary antiderivative proving normalization. The giant velocity is \(v=-\tfrac12\partial_y\log r\), where \(r\) is the rational fraction in this expression. Pushing the normalized weight \(4W\) through \(v\) gives an even probability law with

\[
P(|v|>R)\sim\frac4{9R^2}.
\]

The [measure calculation](../work/giant-string-measure.md) proves the continuum limit and tail. Free streaming with this law cannot yield the finite-variance KPZ target. It also explains why that calculation is incomplete dynamically: inserting \(h\asymp t^{-1/3}\) into the kinetic broadening scale gives \(\sqrt{D(h)t}\asymp ht\asymp t^{2/3}\). Both streaming and broadening contribute at leading order.

The [giant-string drift calculation](../work/giant-string-drift.md) establishes a complementary positive result within TBA. Under \(e^{2hM+\eta hQ_3}\),

\[
\frac{v_s^{\mathrm{eff}}(u;h,\eta h)}h
\longrightarrow v(\xi,y)+\frac{\eta}{4}
\]

uniformly on compact giant-label sets and bounded \(\eta\). The proof includes all source strings and a uniform analytic remainder. Leading occupations and densities are unchanged; the difference in dressed scattering kernels is \(O(h\log h^{-1})\) on compact giant-label sets. The coefficient matches the exact microscopic drift response.

The [nonthermal extension](../work/nonthermal-boost.md) proves the same common velocity shift uniformly over small bounded occupation perturbations supported on a compact giant-label shell, with arbitrary rapidity parity. This yields common-frame covariance of the deterministic giant Euler hierarchy on that class.

The shift is an external fast-background datum \(b\); leading giant occupations remain unchanged. Consequently it does not alone select \(\lambda\). The explicit family \(j_m=m(\phi+b)\), \(j_\phi=(m^2+\lambda\phi^2)/2+b\phi\) is common-frame covariant for every \(\lambda\). Identifying \(b\) with the same closed slow field and eliminating separate background dependence would require additional structure.

## Diffusion and critical fluctuation

The [giant-diffusion calculation](../work/giant-diffusion.md) retains the full GHD occupation diffusion operator. Its dressed scattering kernel has the continuum Green representation

\[
\widehat{\mathcal T}(\xi,\xi';k)
=2\left(-\partial_\xi^2+2\operatorname{csch}^2\xi+k^2/4\right)^{-1}(\xi,\xi').
\]

Both diagonal broadening and off-diagonal mode coupling survive at leading order. The full operator has a nonnegative pair form. For compact target labels, the small-string source edge contributes \(O(\epsilon)\), with a bound uniform before taking the field limit. Thus screened scattering controls this edge even though the free-streaming velocity law has a divergent second moment.

The coefficients depend only on relative velocities and inherit the common-frame symmetry. Their Gaussian linear covariance realization is not a derivation of independent white noise for the nonlinear quantum problem. The complete spin-channel domain, the appropriate fluctuation law, and microscopic matching remain unresolved.

The [critical-cell calculation](../work/critical-cell-fluctuation.md) makes one missing static step precise. On a cell \(L=\ell h^{-2}\),

\[
h\left(M_L-L\tanh h/2\right)\Longrightarrow{\cal N}(0,\ell/4)
\]

exactly by product-spin statistics. A fixed giant-label bin has only order-one particles on this cell. Independent counts with frozen dressed charges reproduce variance \(\ell/4\) but have a strictly positive fourth cumulant. There is no intermediate cell that is both small compared with \(h^{-2}\) and macroscopically occupied in each giant bin.

An exact [SU(2) collective law](../work/giant-static-law.md) supplies a positive static completion for the physical block spin: the joint radius \(hS\) and magnetization \(hM\) distribution contracts to the required Gaussian. Magnetic descendants contribute at order \(h^{-1}\) and cannot be discarded on these cells. The full Yang–Yang relative entropy and finite magnetic-tilt dilation explain why available-state density and dressed charge must vary together. They constrain, but do not yet construct, a joint spatial giant-string measure.

## Local current projection

The local density of \(Q_3\) cannot simply be used as the auxiliary slow velocity. An exact continuity calculation gives its current

\[
j_{3,x}=\frac12h_x+
(\boldsymbol S_{x-1}\times\boldsymbol S_x)\cdot
(\boldsymbol S_{x+1}\times\boldsymbol S_{x+2}).
\]

On the restricted Gibbs family \(e^{\mu M+\nu Q_3}\), the mean currents in density coordinates are \(j_m=(8/3)mq+O(4)\) and \(j_3=m^2/2-2q^2+O(4)\). Susceptibility normalization would give \(\lambda=-3/2\) for this naive candidate.

That number is not the giant-field coupling. Retaining energy \(e\) independently changes the second relation to \(j_3=e/2-(2/3)q^2+O(3)\): the apparent \(m^2\) term is carried by an omitted energy response. A further conserved charge, tracially orthogonal to these three densities, also has nonzero linear overlap with \(j_3\). The [Hessian derivation](../work/local-current-hessian.md) and [exact Pauli calculation](../work/local-current-algebra.py) make this projection issue explicit. They do not contradict the common equilibrium giant-string boost.

## Continuation priority

The strongest direct target is the averaged resolvent through the positive operator-weight hierarchy, with its controlled cutoffs retained. The giant-string route now has nonthermal frame covariance, a full diffusion form, and explicit collective static constraints. These do not establish the microscopic scaling limit or select the stationary profile.

Two concrete routes remain:

1. Evaluate or sharply bound the growing-weight block fraction in the near-degenerate spectral window, using integrability to improve on the general locality cutoff. Any reduction must retain the momentum dependence required by the exact criterion.
2. Construct the joint giant-state fluctuation law and nonlinear magnetization functional consistent with the SU(2) cell law and full entropy contraction. Then control the streaming, complete diffusion or projected-memory dynamics in the spin channel, and compare its covariance with the specified profile. The external frame parameter must remain distinct from an assumed closed slow velocity.

A negative resolution would require an actual microscopic alternative profile, leading scale, or failure of the specified distributional convergence. None of the closure obstructions supplies that result.

The focused primary-source search found no proof or counterexample beyond the input's baseline; this is a bounded literature assessment. The research remains active. Its central unresolved estimate is the joint low-momentum, low-frequency asymptotic, with the thermodynamic limit already taken and errors controlled against the stated test functions.
