# The local quadratic kernel of the singular giant generator

Date: 2026-10-29. Status: exact Pauli-sector calculation and symmetry constraint, not independently reviewed. No numerical computation was performed.

Here $Q_a=aX_{a-1/2}(0)$ is the zero-rapidity charge, so $Q_1=2H$. Define the microscopic interpolation and its critically accelerated version by

\[
K_a=\frac{Q_a}{2a^3},\qquad
\mathscr K_{\delta,\xi}=\delta^{-3}K_a
=\frac{Q_a}{2\xi^3},\qquad \xi=\delta a.
\tag{1}
\]

The Pauli-weight-two sector has an exact exponential spatial kernel. Its leading low-momentum term can be removed by an on-site Casimir constant, but the remaining quadratic symbol tends to zero in the small-$\xi$ smooth-field limit. On equilibrium spin packets, the same sector instead gives a commutator norm asymptotic to $\sqrt2\|\varphi'\|_2/(3\xi)$. The exact first-chaos compression of every scalar-charge derivation vanishes, excluding a divergent translation or ordinary spin-rotation counterterm with a weakly bounded remainder. These are generator constraints, not a construction or identification of the singular finite-time flow.

## Exact weight-two interaction

Put $c_a=a^2-1/4$ and $r_a=1-a^{-2}$. In the exact transfer-charge density construction used in [the locality estimate](charge-locality-rate.md), a weight-two Pauli word has two nonidentity endpoints and only identities between them. The endpoint pair contracts to $2c_a/(3a^3)$ for $Q_a$, and the identity propagator acts on the intervening auxiliary spin-one sector by $r_a$. This gives

\[
\boxed{
Q_a^{[2]}=
\frac{2c_a}{3a^3}
\sum_x\sum_{d\geq1}r_a^{d-1}
\boldsymbol\sigma_x\cdot\boldsymbol\sigma_{x+d}.
}
\tag{2}
\]

For $a=1$, $r_a=0$ and only the nearest-neighbor term survives, giving $Q_1^{[2]}=2H$. For every fixed $a>1$, the series is exponentially convergent in the local density Hilbert space.

The corresponding sector of $K_a$ is

\[
K_a^{[2]}=
\frac{c_a}{3a^6}
\sum_x\sum_{d\geq1}r_a^{d-1}
\boldsymbol\sigma_x\cdot\boldsymbol\sigma_{x+d}.
\tag{3}
\]

Completing the diagonal changes this extensive expression only by a scalar:

\[
K_a^{[2]}\equiv
\frac{c_a}{6a^6r_a}
\sum_{x,y}r_a^{|x-y|}
\boldsymbol\sigma_x\cdot\boldsymbol\sigma_y
\quad\text{modulo a scalar multiple of }I.
\tag{4}
\]

The equality is understood first in a finite interval or with a finite spatial cutoff; its local commutator limit is unambiguous. The diagonal uses $\boldsymbol\sigma_x^2=3I$.

## Exact Fourier subtraction

For $a>1$, the translation-invariant quadratic coefficient in (4) is

\[
\boxed{
J_a(k)=\frac{c_a}{6a^6r_a}
\frac{1-r_a^2}{1-2r_a\cos k+r_a^2}.
}
\tag{5}
\]

Subtracting $J_a(0)$ from this Fourier symbol adds only the on-site scalar $-J_a(0)\sum_x\boldsymbol\sigma_x^2$, so it leaves the microscopic derivation exactly unchanged. The subtracted symbol is

\[
\boxed{
J_a(k)-J_a(0)
=-J_a(0)
\frac{2r_a(1-\cos k)}{a^{-4}+2r_a(1-\cos k)}.
}
\tag{6}
\]

Moreover $a^2J_a(0)\to1/3$. At $k=p/a^2$,

\[
a^2J_a(p/a^2)\longrightarrow\frac1{3(1+p^2)}.
\tag{7}
\]

Thus the weight-two part is a resolvent kernel on the static carrier length $a^2$, rather than a nearest-neighbor Hamiltonian with a divergent prefactor.

On the coarse physical momentum $k=\delta^2p$, with $a=\xi/\delta$ and fixed $\xi>0$,

\[
\delta^{-3}J_a(\delta^2p)
=\frac1{3\delta\xi^2}\frac1{1+\xi^4p^2}
+o(\delta^{-1}),
\]

\[
\boxed{
\delta^{-3}[J_a(\delta^2p)-J_a(0)]
=-\frac1\delta\frac{\xi^2p^2}{3(1+\xi^4p^2)}
+o(\delta^{-1}).
}
\tag{8}
\]

The coarse spin commutator supplies the customary factor $\delta$ in a formal classical Lie–Poisson generator. After that factor, the subtracted quadratic symbol in (8) vanishes as $\xi\downarrow0$ at fixed $p$. Its leading local term before subtraction is the formal pointwise spin Casimir. Equation (6) is the exact microscopic identity underlying that observation.

## A divergent equilibrium commutator

The smooth-field inference does not extend to the tracial equilibrium field. Fix a real Schwartz function $\varphi$ and one spin component $\alpha$, and define

\[
A_\delta^\alpha[\varphi]
=\delta\sum_x\varphi(\delta^2x)\sigma_x^\alpha,
\qquad
C_{\delta,a}=\frac{c_a}{3a^3\xi_\delta^3},
\qquad \xi_\delta=\delta a.
\]

Let $P_2$ denote the tracial orthogonal projection onto Pauli weight two. Commutation with a one-spin packet preserves the support and Pauli weight of each nonzero Pauli word. Hence (2) gives the exact identity

\[
P_2i[\mathscr K_{\delta,\xi_\delta},A_\delta^\alpha]
=2\delta C_{\delta,a}
\sum_{x\in\mathbb Z}\sum_{d\geq1}r_a^{d-1}
[\varphi(\delta^2(x+d))-\varphi(\delta^2x)]
(\boldsymbol\sigma_x\times\boldsymbol\sigma_{x+d})^\alpha.
\tag{8a}
\]

Different unordered pairs are orthogonal, and each component of a two-site Pauli cross product has squared tracial norm two. Therefore

\[
\boxed{
\|P_2i[\mathscr K_{\delta,\xi_\delta},A_\delta^\alpha]\|_2^2
=8\delta^2 C_{\delta,a}^2
\sum_{x\in\mathbb Z}\sum_{d\geq1}r_a^{2(d-1)}
|\varphi(\delta^2(x+d))-\varphi(\delta^2x)|^2.
}
\tag{8b}
\]

Take $\delta\downarrow0$ with $\xi_\delta\to\xi>0$. Exponential domination and a Riemann sum give

\[
\begin{aligned}
\lim_{\delta\downarrow0}
\|P_2i[\mathscr K_{\delta,\xi_\delta},A_\delta^\alpha]\|_2^2
&=\frac8{9\xi^8}\int_{\mathbb R}du\int_0^\infty ds\,
e^{-2s/\xi^2}|\varphi(u+s)-\varphi(u)|^2\\
&=\frac8{9\xi^2}\int_{\mathbb R}\frac{dp}{2\pi}
\frac{p^2|\widehat\varphi(p)|^2}{4+\xi^4p^2}.
\end{aligned}
\tag{8c}
\]

Consequently the iterated small-label asymptotic is

\[
\boxed{
\lim_{\delta\downarrow0}
\|P_2i[\mathscr K_{\delta,\xi_\delta},A_\delta^\alpha]\|_2^2
\sim\frac2{9\xi^2}\|\varphi'\|_2^2
\qquad(\xi\downarrow0).
}
\tag{8d}
\]

This lower bound on the full microscopic commutator norm uses only the quadratic sector; no higher-weight term can cancel it in tracial $L^2$. The zero-rapidity charge already produces a singular rough-field generator despite the vanishing formal smooth-field symbol. Equations (8b)–(8d) concern the microscopic generator and its iterated norm limit. They do not assert convergence of its weight-two projection to an $L^2$ projection of the continuum tangent; the full fixed-label continuum tangent need not be square integrable.

## What the Casimir subtraction does not prove

The subtraction changes no microscopic dynamics at all: it is an on-site constant. It therefore cannot by itself cure a divergent norm of the full charge derivation. On white-noise spin fields, the expression $\int|W(u)|^2du$ is not an ordinary finite random variable; treating the leading quadratic term as a harmless finite classical Hamiltonian would require a separate renormalization theorem. The exact lattice identity avoids making that assertion.

Likewise, Pauli weight two is not an invariant sector under the full charge commutator on arbitrary observables. The higher even-weight sectors of $Q_a(0)$ retain nonvanishing Hilbert-space weight. Their effects can survive in weak carrier-current forms even when the smooth quadratic symbol vanishes. No conclusion about the complete singular flow follows from (8) alone.

## Translation and global-spin subtraction

At zero rapidity, $Q_a(0)$ is an SU(2) scalar and is even under spatial reflection. Its derivation therefore commutes with reflection. A spatial-translation tangent is reflection odd. On a reflection-even coarse spin packet, the two resulting vectors belong to orthogonal reflection sectors. Consequently a comoving translation counterterm cannot cancel the divergent zero-rapidity generator in a strong Hilbert-space estimate. Any nonzero such counterterm adds an orthogonal contribution there.

Global spin rotations also cannot provide the cancellation on spin packets. Their action stays in Pauli weight one, whereas a scalar transfer-charge commutator with a one-spin packet has Pauli weight at least two. The corresponding vectors are exactly orthogonal in the tracial Hilbert space.

The global Casimir $M^2$ is not an extensive quasilocal density with a finite susceptibility norm. Introducing it would change the thermodynamic problem. In particular the mean-field normalization $M^2/L$ acts trivially on every fixed local observable in tracial $L^2$ as $L\to\infty$: its commutator is a sum of $O(L)$ orthogonal magnetization terms divided by $L$, with norm $O(L^{-1/2})$. It cannot supply a finite local counterterm in the prescribed thermodynamic-first limit.

These facts exclude translation and ordinary global-spin subtraction as explanations of the singular scalar flow. The exact on-site Casimir subtraction (6) is available, but does not alter the full derivation.

## Exact first-chaos constraint

There is a weak formulation that does not require a square-integrable continuum tangent. Let $P_1$ be the microscopic one-spin projection. An SU(2)-scalar extensive charge has no Pauli-weight-one component: such a component would be a nonzero invariant vector in the spin-one representation. Its identity component commutes with every observable. The support-preserving commutator observation used in (8a) thus proves, for every scalar transfer charge $Q$,

\[
\boxed{P_1\,i[Q,\cdot]\,P_1=0.}
\tag{8e}
\]

The statement holds first for finite density truncations and then for every packet where the quasilocal commutator is defined. In particular, the pairing of $i[Q,A_\delta(f)]$ with any other one-spin packet is exactly zero, regardless of the charge size and normalization.

The corresponding fixed-positive-label continuum generator has the same first-chaos constraint, understood as a dual pairing. Let $\mathsf D_\xi$ be the generator of [the regularized rapidity group](regularized-rapidity-flow.md), with any fixed scalar clock factor. Its packet tangent exists in $L^p$ for $1<p<2$, while a Gaussian packet belongs to the conjugate $L^q$ for every finite $q$. Thus its stationary covariance may be differentiated at time zero by Hölder duality. Translation invariance, isotropy, reflection invariance, and stationarity make this covariance symmetric in the two packets and even in time. Its derivative is zero:

\[
\boxed{
\mathbb E[W(g)\,\mathsf D_\xi W(f)]=0
\qquad(f,g\text{ smooth vector tests}).
}
\tag{8f}
\]

This is a weak compression identity, not the claim that $W(f)$ belongs to the $L^2$ generator domain. It can also be obtained by combining the skew symmetry from invariance of Gaussian measure with the reflection-even scalar first-chaos kernel.

For example, suppose a proposed decomposition on these packets is

\[
\mathsf D_\xi=c_\xi\mathsf P
+\boldsymbol\Omega_\xi\cdot\boldsymbol{\mathsf R}
+\mathsf B_\xi,
\]

where $\mathsf P$ generates spatial translation and $\boldsymbol{\mathsf R}$ generates global spin rotation. Their actions preserve first chaos. Taking equal spin components and suitable distinct spatial tests detects $c_\xi$; taking distinct spin components with the same spatial test detects each component of $\boldsymbol\Omega_\xi$. Equation (8f) therefore forces the corresponding pairings of $\mathsf B_\xi$ to cancel those coefficients exactly. If every fixed first-chaos pairing of the remainder stays bounded as $\xi\downarrow0$, both $c_\xi$ and $\boldsymbol\Omega_\xi$ must stay bounded. A divergent translation or ordinary spin-rotation term cannot be isolated with such a remainder.

## Subquadratic-moment obstruction

The [stationary quantum tangent theorem](stationary-quantum-tangent.md) proves joint microscopic-to-continuum generator matching at each fixed $\xi>0$ in tracial $L^p$, $1<p<2$, including physical packets and bounded physical cylinder tests. In its notation let

\[
\mathsf L_\xi=-\frac{\mathsf A_\xi}{2\xi^2},
\qquad
V_\xi^\alpha[\varphi]=\mathsf L_\xi W^\alpha(\varphi),
\]

so that $\mathsf L_\xi$ is the continuum generator matched to $i[Q_a/(2\xi_\delta^3),\cdot]$. Spatial reflection identifies that theorem's backward-coordinate convention with the forward-coordinate formulas above.

For fixed $\xi$, define the Gaussian second-chaos variable

\[
\boxed{
B_\xi^\alpha[\varphi]
=\frac2{3\xi^4}\sum_{\beta,\gamma}
\epsilon_{\alpha\beta\gamma}
\int_{u<v}e^{-(v-u)/\xi^2}
[\varphi(v)-\varphi(u)]\,dW^\beta(u)dW^\gamma(v).
}
\tag{8g}
\]

This is an ordinary ordered double Wiener integral with a square-integrable deterministic kernel. Its squared norm is exactly the right side of (8c). For every finite quadratic Gaussian cylinder $F_2$ in homogeneous second chaos,

\[
\boxed{
\mathbb E[V_\xi^\alpha[\varphi]F_2]
=\mathbb E[B_\xi^\alpha[\varphi]F_2].
}
\tag{8h}
\]

To prove this, lift $F_2$ to centered symmetrized quadratic physical-packet products. Their overlap with the microscopic commutator receives only its Pauli-weight-two part; any finite-spacing weight-one correction has zero overlap by (8e). Equation (8a), deterministic Riemann convergence, and Gaussian packet moment convergence then give the right side. The fixed-label tangent theorem gives the left side: bounded truncation of the quadratic test is removed by Hölder, uniform packet moments of every order, and the uniform tangent bound in some intermediate exponent between one and two. No $L^2$ convergence of the full generator is used.

Finite-rank quadratic kernels approximate (8g) in $L^2$ and in every finite $L^q$, by the Gaussian homogeneous-chaos norm inequality

\[
\|F_2\|_q\leq(q-1)\|F_2\|_2,\qquad q\geq2.
\]

Thus (8h) extends to $F_2=B_\xi^\alpha[\varphi]$, although $V_\xi$ itself need not be square integrable. Writing $q=p/(p-1)$ gives

\[
\boxed{
\|V_\xi^\alpha[\varphi]\|_p
\geq(p-1)\|B_\xi^\alpha[\varphi]\|_2,
\qquad
\liminf_{\xi\downarrow0}\xi\|V_\xi^\alpha[\varphi]\|_p
\geq\frac{(p-1)\sqrt2}{3}\|\varphi'\|_2,
\quad1<p<2.
}
\tag{8i}
\]

No asymptotic for the full $L^p$ norm is asserted. The same lower bound holds after subtracting any first-chaos variable from $V_\xi$, since its pairing with $B_\xi$ vanishes. In particular no choice of a $\xi$-dependent spatial translation or global spin rotation removes this $\xi^{-1}$ divergence, even in the available subquadratic-moment topology.

The obstruction also appears on bounded observables. For $F=e^{iW^\alpha(\varphi)}$, the $L^p$ chain rule gives $\mathsf L_\xi F=iF V_\xi^\alpha[\varphi]$, so its generator norm equals that in (8i). Subtracting a translation or rotation has the same unit-modulus factor and leaves the lower bound intact.

Using the dressed normalization $\gamma_\infty^{-1}=3/4$ rescales $B_\xi$ by $3/4$. Its squared norm then has asymptotic $\|\varphi'\|_2^2/(8\xi^2)$, and the lower-bound coefficient in (8i) becomes $(p-1)/(2\sqrt2)$. This normalized clock remains singular on these fixed cylinder tests. Divergence of the instantaneous generator still does not exclude a finite-time or scalar-resolvent limit.

## Relation to dressed matching

The fundamental normalization in (1) is exact. The regular fusion recurrence supplied by the separate dressed-charge calculation has $u_n(0)=n(n+2)/3$, with $n=2a-1$. Its normalized zero-frequency factor is therefore

\[
\gamma_a=\frac{u_{2a-1}(0)}{a^2}
=\frac43-\frac1{3a^2},
\qquad \gamma_1=1.
\tag{9}
\]

The limit $4/3$ agrees with the giant-versus-fundamental weak-current normalization in [the weak current form](weak-current-form.md). It is distinct from the bare local coefficient in (3), whose nearest-neighbor Hamiltonian projection tends to zero. Thus a dressed or weak matching coefficient is not evidence that the bare giant generator is a local Hamiltonian plus translation.

The exact kernel and symmetry statements here leave open a singular limiting generator on an appropriate nonlocal carrier-test domain. Proving its finite-time flow still requires control beyond a formal local-charge expansion, and no interchange with the Hamiltonian critical-time limit is inferred.

## Microscopic size crossover

The exact geometric kernel retains a second distinction between the finite-spin boundary and the giant limit, after the dressed clock has been normalized. Let $a=a_\delta\geq1$ be any allowed auxiliary size, possibly fixed, and suppose only that $\xi_\delta=\delta a_\delta\to0$. Equation (8b) and

\[
\sum_{d\geq1}d^2r_a^{2(d-1)}
=\frac{1+r_a^2}{(1-r_a^2)^3}
\]

give

\[
\boxed{
\xi_\delta^2
\|P_2i[\mathscr K_{\delta,\xi_\delta},A_\delta^\alpha[\varphi]]\|_2^2
=C_{\rm raw}(a_\delta)\|\varphi'\|_2^2+o(1),
}
\tag{10}
\]

\[
C_{\rm raw}(a)
=\frac{8(a^2-1/4)^2(2a^4-2a^2+1)}
{9a^2(2a^2-1)^3},
\qquad
C_{\rm raw}(1)=\frac12,
\quad
C_{\rm raw}(\infty)=\frac29.
\tag{11}
\]

The error is uniform along these paths. Indeed replacing $\varphi(u+\delta^2d)-\varphi(u)$ by $\delta^2d\varphi'(u)$ costs a relative moment factor controlled by $\delta^2/(1-r_a^2)\leq\xi_\delta^2$; Schwartz regularity controls the spatial Riemann sum. Thus the derivation does not assume that $a$ tends to infinity first.

For the dressed-normalized generator $\mathscr K_{\delta,\xi_\delta}/\gamma_a$, the coefficient becomes

\[
\boxed{
C_{\rm corr}(a)
=\frac{C_{\rm raw}(a)}{\gamma_a^2}
=\frac{a^2(2a^4-2a^2+1)}{2(2a^2-1)^3},
\qquad
C_{\rm corr}(1)=\frac12,
\quad C_{\rm corr}(\infty)=\frac18.
}
\tag{12}
\]

The dressed energy normalization therefore does not match the ultraviolet quadratic-generator variance at the fundamental endpoint. This is a precise nonuniformity of the instantaneous generator. It does not disprove convergence of bounded-time spin covariances or averaged resolvents: high-frequency spectral weight can dominate this tangent norm while disappearing from those bounded observables.

## Spatial law of the quadratic divergence

The [ultraviolet fluctuation calculation](ultraviolet-generator-fluctuation.md) identifies the distribution of the explicit second-chaos component (8g): jointly for finitely many spin components and spatial tests,

\[
\xi B_\xi^\alpha[\varphi]
\Longrightarrow Z^\alpha[\varphi],\qquad
\mathbb E[Z^\alpha(\varphi)Z^\beta(\psi)]
=\frac29\delta_{\alpha\beta}\langle\varphi',\psi'\rangle.
\]

The limiting Gaussian field is independent of every fixed observable of the original spatial noise. After the dressed clock correction its covariance coefficient is $1/8$. The proof uses the vanishing operator norm of the deterministic quadratic Wiener kernel, while its Hilbert–Schmidt norm stays finite. Thus the quadratic divergence is a short-distance random fluctuation rather than a deterministic comoving drift. This is a spatial limit of the projected instantaneous generator; it does not identify the law of the full generator or noise in physical time.
