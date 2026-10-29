# Hydrodynamic route and coupling selection

Date: 2026-10-29. Status: exploratory derivation; the microscopic conjecture remains unresolved. No numerical computation was performed. The original input is preserved.

## Result

The hydrodynamic route exposes a sharper obstruction than the statement that the exponent alone is insufficient: the symmetry-compatible two-field theory contains an unfixed dimensionless nonlinear coupling. Its Gaussian stationary measure does not determine that coupling. Two independent scalar Burgers equations arise at a special value, and a short algebraic calculation proves that no constant invertible linear change of fields gives this decoupling at another value. This is a result about an effective equation, not a disproof of the XXX-chain limit.

A source-version distinction matters. The input cites [De Nardis–Gopalakrishnan–Vasseur, v3](https://arxiv.org/html/2212.03696v3), whose equation (6) lacks a velocity self-current. [Version 5](https://arxiv.org/html/2212.03696v5), published as PRL 131, 197102, adds this term in equation (8), makes the two-mode closure approximation explicit in equation (7), and proposes asymptotic Burgers decoupling. Its support for that decoupling is numerical; its Discussion retains the gap between two modes and the infinite hierarchy.

## Exact scalar obstruction

For the specified Hamiltonian, choose the bond spin current

\[
j_x=S_x^xS_{x+1}^y-S_x^yS_{x+1}^x,
\qquad
\partial_t S_x^z=j_{x-1}-j_x.
\]

At infinite temperature with a homogeneous chemical potential \(\mu\) for magnetization, the state is the product of one-site states proportional to \(e^{\mu S^z}\). Each one-site transverse spin expectation vanishes, so

\[
\langle j_x\rangle_\mu
=\langle S^x\rangle_\mu\langle S^y\rangle_\mu
-\langle S^y\rangle_\mu\langle S^x\rangle_\mu=0
\]

for every \(\mu\). Thus a scalar local-equilibrium closure with only magnetization has Euler current \(j(m)\equiv0\), including \(j''(0)=0\). It cannot supply the nonzero quadratic self-coupling of scalar stochastic Burgers theory. This statement does not forbid anomalous transport: omitted quasiparticle fields, memory, or nonlocal constitutive relations can change the effective description.

The same restriction is visible from spin flip. Magnetization and its current both reverse sign, while a scalar quadratic flux \(m^2\) does not. A second spin-flip-even field can supply an allowed flux \(m\phi\).

## Coupled equation

Consider the stationary, susceptibility-normalized effective system

\[
\begin{aligned}
\partial_t m+\partial_x\bigl(m\phi\bigr)
&=D_m\partial_x^2m+\sqrt{2D_m\chi}\,\partial_x\xi_m,\\
\partial_t\phi+\partial_x\left(\frac{m^2+\lambda\phi^2}{2}\right)
&=D_\phi\partial_x^2\phi+\sqrt{2D_\phi\chi}\,\partial_x\xi_\phi.
\end{aligned}
\tag{1}
\]

The noises are independent standard spacetime white noises. Products require a suitable regularization; the following nonlinear calculations can first be read in a periodic Fourier truncation preserving the stationary measure. Equation (1) is the normalized family studied in the revised hydrodynamic proposal. Its existence as a useful description of the quantum chain is an additional hypothesis throughout this note.

Under spin flip, \(m\mapsto-m\) and \(\phi\mapsto\phi\). Under spatial reflection, \(m(x)\mapsto m(-x)\) and the velocity field \(\phi(x)\mapsto-\phi(-x)\). Both transformations allow every value of \(\lambda\). The static distribution

\[
P(dm,d\phi)\propto
\exp\left[-\frac{1}{2\chi}\int(m^2+\phi^2)\,dx\right]
\tag{2}
\]

also leaves \(\lambda\) free. To see the relevant cancellation directly, set \(E=\tfrac12\int(m^2+\phi^2)dx\). The nonlinear part of (1) gives

\[
\begin{aligned}
\frac{dE}{dt}
&=\int\left[m_xm\phi+\frac{\phi_x}{2}(m^2+\lambda\phi^2)\right]dx\\
&=\int\partial_x\left(\frac{m^2\phi}{2}+\frac{\lambda\phi^3}{6}\right)dx=0.
\end{aligned}
\tag{3}
\]

The nonlinear vector field has zero phase-space divergence in the conservative finite-dimensional regularization, and the linear diffusion/noise part preserves (2) by fluctuation-dissipation. Thus the stationary Gaussian law cannot select \(\lambda=1\). Equation (3) is an algebraic cancellation; it does not on its own construct the singular continuum stochastic equation.

## Decoupling criterion

Define the quadratic flux map

\[
Q(m,\phi)=\left(m\phi,\frac{m^2+\lambda\phi^2}{2}\right)
\]

and its polarized commutative product

\[
v*w=\frac12\bigl[Q(v+w)-Q(v)-Q(w)\bigr].
\]

With \(e_m=(1,0)\) and \(e_\phi=(0,1)\),

\[
e_m*e_m=\frac12e_\phi,\qquad
e_m*e_\phi=\frac12e_m,\qquad
e_\phi*e_\phi=\frac\lambda2e_\phi.
\]

Consequently,

\[
(e_m*e_m)*e_\phi-e_m*(e_m*e_\phi)
=\frac{\lambda-1}{4}e_\phi.
\tag{4}
\]

Two independent Burgers nonlinearities have a diagonal quadratic map \(\widetilde Q(u_1,u_2)=(c_1u_1^2,c_2u_2^2)\). Its polarized product is associative. Any constant invertible linear change of the two fields gives an isomorphic product, so associativity is invariant. Equation (4) proves that **\(\lambda=1\) is necessary for linear decoupling of the nonlinear currents**. This excludes a hidden constant rotation or rescaling for every \(\lambda\ne1\), including the \(\lambda=0\) family appearing in the earlier source version.

The condition is sufficient for the nonlinear part. At \(\lambda=1\), define

\[
u_\pm=\frac{m\pm\phi}{\sqrt2}.
\]

Then

\[
\partial_tu_\pm+
\partial_x\left(\pm\frac{u_\pm^2}{\sqrt2}\right)
=D\partial_x^2u_\pm+\sqrt{2D\chi}\,\partial_x\xi_\pm
\tag{5}
\]

when \(D_m=D_\phi=D\). The orthogonal noise transformation preserves independence, and (2) gives independent stationary initial fields. Hence the full regularized stochastic dynamics decouples in this equal-diffusivity case. Unequal diffusivities leave off-diagonal diffusion and noise after rotation; discarding those at long scales needs an irrelevance argument.

This criterion concerns a fixed quadratic theory. It does not rule out renormalization of the coefficients, a nonlinear field transformation with additional terms, or equality of one selected two-point function without full dynamical decoupling.

## Conditional affirmative mechanism

In the decoupled setting (5), the two scalar stationary Burgers covariances have the same spatial profile: reversing the sign of the nonlinearity reverses chirality, while the stationary density two-point profile is even. If their common covariance is \(K(x,t)\), independence and \(m=(u_++u_-)/\sqrt2\) imply

\[
\langle m(x,t)m(0,0)\rangle
=\frac12\bigl(K(x,t)+K(x,t)\bigr)=K(x,t).
\tag{6}
\]

Thus the stationary two-point function can equal the scalar KPZ profile while the transferred magnetization has symmetric higher statistics. This explains why a higher-cumulant objection cannot refute the input's narrower target.

For normalization, suppose the scalar stationary KPZ asymptotic is written as

\[
K(x,t)\sim\frac{\chi}{B t^{2/3}}
f_{\mathrm{PS}}\left(\frac{x}{B t^{2/3}}\right),
\qquad B>0.
\]

If this covariance matches the microscopic covariance with \(\chi=1/4\), then the input's unit-variance normalization requires

\[
a=B\sqrt{v_{\mathrm{PS}}}.
\tag{7}
\]

The microscopic matching and a constant \(B\) have not been established here. Equation (7) is only the conversion of conventions.

## Comparison with the coupled fixed-point family

[Spohn, arXiv:2504.04162v2](https://arxiv.org/html/2504.04162v2), Sections 2.5 and 3.2, reports parameter-dependent scaling profiles in coupled equations and proposes a family of universality classes. Section 4 labels the exponent and profile evidence numerical, and discusses disagreement between approximate descriptions. This is evidence against assuming universal scalar-profile attraction for all coupled parameters, not a theorem identifying the XXX-chain limit.

The parameter correspondence can be obtained directly. For \(\lambda>0\), multiply the nonlinear currents in (1) by the common factor \(2/\lambda\), absorbing this factor into time/field units. Their relative form becomes

\[
\left(\frac{2}{\lambda}m\phi,
\frac{1}{\lambda}m^2+\phi^2\right).
\]

Up to the harmless common sign convention for currents, this is Spohn's cyclic form with

\[
X=Y=\frac1\lambda.
\tag{8}
\]

The diffusion/noise ratio is \(T=1\) when the two diffusivities agree. The scalar-decoupled point is \(X=Y=1\); the omitted-self-current case \(\lambda=0\) is the appropriately rescaled \(X=Y\to\infty\) limit. The papers therefore concern overlapping effective theories, not unrelated cautionary examples. Their different numerical conclusions make microscopic coupling selection a substantive task.

## Microscopic gap

The following steps would make the affirmative mechanism useful for the original question.

1. Construct the relevant coarse magnetization and giant-quasiparticle fields from the infinite-volume quantum dynamics, with estimates on the \(t^{2/3}\) spatial scale.
2. Control the elimination of the remaining infinitely many slow fields. Parity does not justify identifying every parity-even fluctuation with magnetization; orthogonal even fields can remain dynamically relevant.
3. Derive the effective coupling and its scale dependence, or prove a two-point identity bypassing that coupling. Symmetry and the Gaussian stationary measure leave \(\lambda\) undetermined.
4. Show convergence to the scalar stationary two-point shape, with a scale \(B(t)\to B\in(0,\infty)\). A nonconstant leading logarithm cannot be hidden in the allowed constant \(a\).
5. Bound the microscopic-to-effective error against every Schwartz test after taking the thermodynamic limit first. Convergence of a few moments, a fitted curve, or a stochastic effective model alone does not provide this bound.

A useful negative route would instead derive a different limiting profile or a genuinely different leading scale for the microscopic magnetization covariance. The associativity calculation only blocks one proof shortcut; it does not provide this negative result.

## Logarithmic scale and later source check

For an illustrative positive continuum profile \(L(t)^{-1}F(x/L(t))\), where \(F\) is an integrable probability density and \(L(t)=t^{2/3}\ell(t)\), the target-scale pairing is

\[
\int F(v)\varphi\bigl(\ell(t)v/a\bigr)\,dv.
\]

It tends to zero if \(\ell(t)\to\infty\), and to \(\varphi(0)\) if \(\ell(t)\to0\), by dominated convergence. Neither limit is the specified smooth KPZ profile. This elementary calculation illustrates the scale issue only. Applying it to the signed quantum correlations requires additional control and an actual microscopic asymptotic.

[De Nardis et al., arXiv:2001.06432v2](https://arxiv.org/abs/2001.06432v2) separates KPZ transport and logarithmically anomalous transport into different classes of isotropic magnets. That classification supplies no leading logarithm for the exact XXX observable in the input.

[Takeuchi et al., arXiv:2406.07150v3](https://arxiv.org/html/2406.07150v3) tests several two-point quantities against KPZ relations using classical and quantum simulations. It strengthens the positive evidence but does not bridge the infinite-volume, long-time limit. [Sharipov et al., arXiv:2610.07143v1](https://arxiv.org/html/2610.07143v1) uses a nonlinear equilibrium-current mechanism in discrete-time quantum circuits; the direct scalar-current calculation above explains why that mechanism does not transfer directly to this Hamiltonian. [Anand et al., arXiv:2602.15933](https://arxiv.org/abs/2602.15933) studies long-range models near integrability and finite-time KPZ-like behavior, not the required microscopic limit.

The focused primary-source search on 2026-10-29 found no proof or counterexample to the specified limit. This is a bounded search result, not an exhaustive absence claim. The most useful next hydrodynamic task is to derive or constrain the effective nonlinear coupling from the giant-quasiparticle hierarchy while retaining the neglected even modes.

## Full spin-rotation constraint

This section extends the exploration beyond the scalar spin-flip symmetry. The microscopic assertions below are exact; the vector stochastic equation is an explicitly stated closure hypothesis.

At zero field, coarse magnetization has three equally fluctuating components. For a real test function \(g\), define the equal-time block field

\[
M_\varepsilon^a(g)=\sqrt\varepsilon\sum_xg(\varepsilon x)S_x^a.
\]

The product trace gives

\[
\tau\bigl(M_\varepsilon^a(g)M_\varepsilon^b(h)\bigr)
=\frac{\delta_{ab}}4\varepsilon\sum_xg(\varepsilon x)h(\varepsilon x)
\longrightarrow\frac{\delta_{ab}}4\int gh.
\tag{9}
\]

Moreover,

\[
[M_\varepsilon^a(g),M_\varepsilon^b(h)]
=i\epsilon^{abc}\sqrt\varepsilon\,M_\varepsilon^c(gh),
\tag{10}
\]

whose tracial \(L^2\) norm tends to zero. The product-state central-limit expansion gives joint isotropic Gaussian equal-time fields: connected moments of order \(r>2\) are \(O(\varepsilon^{r/2-1})\). This establishes a classical Gaussian static limit, not a joint dynamical scaling limit. In particular, the two transverse components have the same static order as the longitudinal component.

Suppose one seeks a local, classical, quadratic, derivative-free Euler closure using only the full vector \(\boldsymbol m\) and one spin-rotation-invariant velocity field \(\phi\). Rotation covariance and spatial reflection allow, after normalizing the mixed coupling and susceptibilities,

\[
Q_{m_a}=\phi m_a,\qquad
Q_\phi=\frac{|\boldsymbol m|^2+\lambda\phi^2}{2}.
\tag{11}
\]

There is no additional quadratic vector made from a single commuting vector: \(\boldsymbol m\times\boldsymbol m=0\). Before normalizing the susceptibilities, writing \(Q_{m_a}=b\phi m_a\), \(Q_\phi=c|\boldsymbol m|^2+d\phi^2\), Gaussian stationarity imposes only

\[
\frac{c}{\chi_\phi}=\frac{b}{2\chi_m}.
\]

The self-coupling \(d\) remains arbitrary. In the normalized form,

\[
\frac{d}{dt}\frac12\int\bigl(|\boldsymbol m|^2+\phi^2\bigr)dx
=\int\partial_x\left(\frac{|\boldsymbol m|^2\phi}{2}+\frac{\lambda\phi^3}{6}\right)dx=0.
\tag{12}
\]

Thus full spin rotation and isotropic Gaussian stationarity still do not select \(\lambda=1\).

There is now a stronger linear-decoupling obstruction. For distinct spin directions \(i\ne j\), the polarized product of (11) obeys

\[
e_i*e_j=0,\qquad e_i*e_i=\frac12e_\phi,
\qquad e_\phi*e_j=\frac12e_j,
\]

and therefore

\[
(e_i*e_i)*e_j-e_i*(e_i*e_j)=\frac14e_j.
\tag{13}
\]

The associator is nonzero for every \(\lambda\). Consequently the full vector-plus-scalar quadratic model cannot be transformed by any constant invertible linear map into four independent scalar Burgers equations, even at \(\lambda=1\).

Nor is the pair \((m_z,\phi)\) an autonomous projection of (11): two configurations with the same \(m_z\) and \(\phi\), but different spatially varying \(m_x^2+m_y^2\), produce different values of \(\partial_t\phi\). Independent transverse stationary noises also prevent the deterministic subspace \(m_x=m_y=0\) from remaining invariant. This rules out an exact componentwise interpretation of the two-field equation as this joint isotropic closure. It does not rule out an effective description of a selected covariance, a closure with additional fields or memory, or the target two-point limit itself.

## Matrix Burgers connection

At \(\lambda=1\), (11) has a compact matrix form. Set

\[
U=\phi I+\boldsymbol m\cdot\boldsymbol\sigma.
\]

The Pauli identity gives

\[
\frac12U^2=\frac{\phi^2+|\boldsymbol m|^2}{2}I
+\phi\boldsymbol m\cdot\boldsymbol\sigma,
\]

so the inviscid vector theory is the Hermitian matrix conservation law

\[
\partial_tU+\frac12\partial_x(U^2)=0.
\tag{14}
\]

For a smooth solution with \(r=|\boldsymbol m|>0\) and \(\boldsymbol n=\boldsymbol m/r\), its eigenvalues \(w_\pm=\phi\pm r\) obey inviscid scalar Burgers equations, while

\[
\partial_t\boldsymbol n+\phi\partial_x\boldsymbol n=0.
\]

This nonlinear diagonalization does not evade the stochastic issue. Equal component diffusivity produces a radial term \(D(r_{xx}-r|\partial_x\boldsymbol n|^2)\), and projected isotropic noise has radial Ito corrections in a finite cutoff. Even at a single regularized cell with Gaussian \((\boldsymbol m,\phi)\), the eigenvalue density is proportional to

\[
(w_+-w_-)^2\exp\left[-\frac{w_+^2+w_-^2}{4\chi}\right],
\qquad w_+\geq w_-,
\tag{15}
\]

not two independent Gaussian slopes. The factor follows from the radial Jacobian \(r^2dr\,d\Omega\). Equation (15) is a finite-cell statement; pointwise eigenvalues of continuum white noise are not defined without regularization. Matrix Burgers or the corresponding spin-factor Jordan algebra is therefore a concrete alternative structure to investigate, rather than an already solved scalar reduction.

## Time-reversal constraint

Physical time reversal changes spin and velocity signs: \((\boldsymbol m,\phi)\mapsto(-\boldsymbol m,-\phi)\). Their quadratic currents are even. In a Gaussian-preserving finite cutoff, write the stochastic generator as \(L=L_{\mathrm{s}}+L_{\mathrm{a}}\), where the diffusion/noise generator \(L_{\mathrm{s}}\) is self-adjoint in the Gaussian stationary measure and the conservative nonlinear generator \(L_{\mathrm{a}}\) is skew-adjoint by (12). If \(\Theta F(u)=F(-u)\), then

\[
\Theta L_{\mathrm{s}}\Theta=L_{\mathrm{s}},\qquad
\Theta L_{\mathrm{a}}\Theta=-L_{\mathrm{a}},\qquad
L^*=\Theta L\Theta.
\tag{16}
\]

This generalized detailed-balance identity holds for every \(\lambda\). It supplies a family obeying the static and time-reversal requirements, so those requirements alone cannot imply \(\lambda=1\). This is not a claim that every microscopic Ward identity has been exhausted.

## Conditional boost identity

A stronger identity would select the special coupling. Apply

\[
\boldsymbol m'(x,t)=\boldsymbol m(x-ct,t),\qquad
\phi'(x,t)=\phi(x-ct,t)+c.
\tag{17}
\]

The magnetization equation is invariant. The velocity equation acquires the residual

\[
(\lambda-1)c\,\partial_x\phi.
\tag{18}
\]

Hence covariance under arbitrary common boosts (17) forces \(\lambda=1\) for this fixed quadratic family. This is a useful conditional positive route: derive an emergent boost Ward identity for the **same velocity field and the complete retained hierarchy**, and control terms excluded from (11).

No such exact boost identity follows from lattice translation, spin rotation, or time reversal. An energy-current-biased stationary state is a different ensemble, not automatically a Galilean transform of the original dynamics. In [Takeuchi et al.](https://arxiv.org/html/2406.07150v3), the energy-current test around Figure 4 uses the classical KPLL model; it is finite-time evidence for a moving profile, not an exact quantum boost Ward identity.

## Microscopic energy-current response

There is nevertheless an exact response calculation that any velocity-field construction should reproduce. On a sufficiently large periodic chain, define

\[
M=\sum_xS_x^z,\qquad
Q_3=\sum_x\boldsymbol S_x\cdot
(\boldsymbol S_{x+1}\times\boldsymbol S_{x+2}).
\tag{19}
\]

This sign convention makes \(Q_3\) the total energy current for
\(\dot h_{x,x+1}=j^E_x-j^E_{x+1}\), with
\(j^E_x=\boldsymbol S_{x-1}\cdot(\boldsymbol S_x\times\boldsymbol S_{x+1})\).
The identity \([H,Q_3]=0\) can be checked without a long-time approximation. Write the exchange permutation as \(P_x=2h_{x,x+1}+1/2\), so \(Q_3=(i/4)\sum_x[P_x,P_{x+1}]\). In the commutator with \(\sum_xP_x\), the two central terms reduce to \(2(P_{x+1}-P_x)\) using \(P_x^2=1\) and the braid relation; their sum telescopes. The two outer terms cancel by Jacobi and \([P_x,P_{x+2}]=0\). Also \([M,Q_3]=0\) by spin-rotation invariance.

The finite-volume state

\[
\rho_{\mu,\nu}=Z^{-1}\exp(\mu M+\nu Q_3)
\]

is therefore stationary under the fixed Hamiltonian. At \(\mu=\nu=0\), normalized Pauli traces give

\[
\left.\partial_\mu\langle S_0^z\rangle_{\mu,\nu}\right|_0=\frac14,
\qquad
\left.\partial_\mu\partial_\nu\langle j_0^z\rangle_{\mu,\nu}\right|_0
=\tau(j_0^zMQ_3)=\frac1{16}.
\tag{20}
\]

For the second identity, only the chirality triples on \((-1,0,1)\) and \((0,1,2)\) survive. The magnetization insertion must occupy the third site outside the current bond. Each triple contributes
\(4^{-3}\sum_{b,c}\epsilon^{zbc}\epsilon^{zbc}=1/32\).
All other terms contain a site with a single traceless spin. The normalization denominator contributes nothing because the lower-order current expectations vanish.

The same support argument gives

\[
\frac1L\tau(Q_3^2)=\frac{6}{4^3}=\frac3{32}.
\tag{21}
\]

Define the thermodynamic spin-current slope along this stationary family by

\[
v_{\mathrm{spin}}(\nu)=
\left.
\frac{\partial_\mu\langle j_0^z\rangle_{\mu,\nu}}
{\partial_\mu\langle S_0^z\rangle_{\mu,\nu}}
\right|_{\mu=0}.
\]

The local derivatives in (20) are independent of volume once wraparound is absent, and imply the exact high-temperature response

\[
v_{\mathrm{spin}}'(0)=\frac14.
\tag{22}
\]

This identifies an infinitesimal equilibrium advection response, not the shape or speed of a proven microscopic scaling limit. It fixes one normalization constraint on a proposed velocity variable. It does not determine \(\lambda\), whose meaning also requires a current and dynamics for that variable. In particular, identifying the whole local \(Q_3\) density with the isolated slow giant-velocity field would retain a conserved energy-current mode: the exact energy continuity equation couples it to energy density, and \(Q_3\)'s time correlation is constant because it is conserved. Projecting out that sector while preserving its drift response is an additional operation.

## Failure of exact two-moment closure

The giant-quasiparticle equation in [DNG v5, equations (4) and (7)](https://arxiv.org/html/2212.03696v5) admits a direct closure test. Freeze a small nonzero local magnetization background \(m_0\), and let \(v=v_{\xi,u}^{\mathrm{eff}}\) denote its rescaled odd-in-rapidity velocity. Within that linearized GHD description, define

\[
A_r(x,t)=\int f_{\xi,u}v_{\xi,u}^{r}\,\delta n_{\xi,u}(x,t)\,d\xi\,du.
\]

Then

\[
\partial_tA_r+\frac{|m_0|}{\chi}\partial_xA_{r+1}=0.
\tag{23}
\]

The retained magnetization and velocity are proportional to \(A_0\) and \(A_1\). Exact closure for arbitrary occupation perturbations would require \(A_2=cA_0\); parity excludes an \(A_1\) contribution. This is possible only if \(v^2=c\) almost everywhere on the relevant support of \(f\). A continuum of different velocity magnitudes does not satisfy it.

An explicit hidden even perturbation makes the obstruction quantitative. Choose a smooth nonnegative compact cutoff \(\rho(\xi,u)\), even in \(u\), in a region where \(v^2\) varies and \(f\ne0\). Define

\[
c=\frac{\int\rho f^2v^2}{\int\rho f^2},\qquad
\delta n=\rho f(v^2-c).
\]

It obeys

\[
A_0=A_1=0,\qquad
A_2=\int\rho f^2(v^2-c)^2>0.
\tag{24}
\]

Multiplying this perturbation by a nonconstant spatial amplitude gives two states with identical retained fields but different \(\partial_tA_1\). Its amplitude can be arbitrarily small. Thus parity cannot justify the two-moment identity; the discarded even mode has an explicit nonzero residual.

More generally, an exact finite polynomial-moment closure requires a nonzero polynomial \(p\) with \(p(v)=0\) on the velocity support. Continuous velocity support excludes this. These are statements inside frozen-coefficient GHD, not rigorous derivations of GHD from the quantum chain. They show exactly what an approximate or asymptotic closure must overcome.

There is also no automatic separation by propagation speed in the conjectured scaling regime. Under the usual fluctuation estimate \(|m_0|\sim\ell^{-1/2}\) and \(t\sim\ell^{3/2}\), every finite rescaled velocity travels a distance of order \(\ell\). Suppressing (24) therefore needs a dynamical estimate or a special projection identity, not just the fact that the quasiparticles are giant. A promising next target is to evaluate the projected residual's memory kernel and determine whether it renormalizes the coupling, changes the profile, or vanishes in the specific magnetization two-point channel.
