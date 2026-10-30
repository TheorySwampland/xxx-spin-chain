# The rapidity tangent of the Gaussian noise transformation

Date: 2026-10-29. Status: analytic stationary tangent construction and covariance calculation, not independently reviewed outside this exploration. No numerical computation was performed.

## Result

Fix \(\xi>0\). The [Gaussian-noise-preserving transformation](orientation-noise-transform.md)

\[
\mathcal T_{\xi,y}W(u)
=W(u)-2\xi[N_y(u)-N_y(0)]
\]

has a stationary rapidity derivative at \(y=0\) in every \(L^p\), \(0<p<2\). The topology is essential: the derivative is not square integrable, even after nontrivial smooth spatial testing. Let

\[
N=N_0,\qquad Z=\left.\partial_yN_y\right|_{y=0},\qquad
J_\xi=-2\xi Z.
\]

The height derivative and its distributional noise derivative are

\[
\boxed{
\left.\partial_y\mathcal T_{\xi,y}W(u)\right|_0
=J_\xi(u)-J_\xi(0),
\qquad
\left.\partial_y d(\mathcal T_{\xi,y}W)\right|_0=dJ_\xi.
}
\tag{1}
\]

The tangent current has the exact conditional law

\[
\boxed{
\mathbb P(J_\xi\in dj\mid N)
=\frac{4\,d^2j}{\pi(4+|j|^2)^2},
\qquad j\in T_NS^2.
}
\tag{2}
\]

Its one-point scale is independent of \(\xi\), its second moment is infinite, and its spatial scale is \(\xi^2\). It defines a Gaussian-measure-preserving derivation with values in \(L^p\), \(p<2\), on bounded smooth cylinder tests. The usual cylinder core is not mapped into \(L^2\).

As \(\xi\downarrow0\), the unrenormalized current and its gradient converge to zero against smooth spatial tests in every \(L^p\), \(p<2\). A nonzero limiting current would require an additional singular scaling. The regulated covariance below identifies the relevant logarithm but does not construct a Gaussian renormalized limit.

These derivatives are with respect to the transformation's rapidity parameter. No identification with Hamiltonian time is made.

## Stationary carrier and finite difference

All rapidities use the same two-sided Brownian noise and the stationary causal construction. Write

\[
D_y=\xi^2+y^2,\qquad
V_y(n)=\frac{\xi P_n+yR_n}{D_y},
\qquad P_n=I-nn^{\mathsf T},\quad R_nv=v\times n.
\]

The carrier satisfies

\[
dN_y=V_y(N_y)dW-\frac{N_y}{D_y}du.
\tag{3}
\]

The exact two-label law in [the joint orientation calculation](joint-boundary-spin-law.md#two-label-angle-law) determines the quotient

\[
Q_y=\frac{N_y-N_0}{y}.
\]

Its squared length has density

\[
\boxed{
\mathbb P(|Q_y|^2\in dq)
=\frac{\xi^2+y^2/4}{(1+\xi^2q)^2}\,dq,
\qquad0\leq q\leq\frac4{y^2}.
}
\tag{4}
\]

Conditional on \(N_0\), its azimuth is uniform. Also
\(N_0\cdot Q_y=-y|Q_y|^2/2\), so any tight limit lies in the tangent plane. Formula (4) implies

\[
\sup_{0<|y|\leq y_0}\mathbb E|Q_y|^p<\infty
\qquad(0<p<2)
\tag{5}
\]

for fixed \(\xi\) and sufficiently small \(y_0\). A limiting quotient law alone would not prove a derivative on the common-noise probability space. The next argument identifies that derivative.

## Differentiating the stationary limit

For a finite interval \([-T,0]\), start the rapidity-\(y\) equation at the fixed initial vector \(N_0(-T)\), without differentiating this initial vector. Denote its endpoint by \(\overline N_y^{(T)}(0)\). At \(y=0\) this is exactly \(N_0(0)\).

Finite-time stochastic-flow differentiation applies because the coefficients are smooth on the compact sphere. Thus

\[
\frac{\overline N_y^{(T)}(0)-N_0(0)}y
\longrightarrow Z^{(T)}(0)
\quad\hbox{in }L^p
\tag{6}
\]

for every fixed \(T\) and finite \(p\). Here the tangent is initialized at zero at \(-T\).

The remote-boundary error is controlled uniformly in the rapidity difference. For two carriers of the same label, driven by the same noise, the fractional synchronous contraction gives

\[
\mathbb E|N_y(u)-\widetilde N_y(u)|^p
\leq e^{-c_p(y)u}\mathbb E|N_y(0)-\widetilde N_y(0)|^p,
\]

\[
c_p(y)=\frac{\xi^2p(2-p)}{2D_y^2}>0,
\qquad0<p<2.
\tag{7}
\]

Apply this to \(N_y\) and \(\overline N_y^{(T)}\), whose initial difference is \(yQ_y(-T)\). Stationarity, (5), and independence of future input increments give

\[
\mathbb E\left|
Q_y(0)-\frac{\overline N_y^{(T)}(0)-N_0(0)}y
\right|^p
\leq C_p e^{-c_p(y)T}.
\tag{8}
\]

For \(y\) near zero, \(c_p(y)\) is bounded away from zero. Comparing two finite-window tangents through (6)–(8) makes \(Z^{(T)}(0)\) Cauchy in \(L^p\), first for \(1<p<2\) and then for all smaller positive \(p\). Let its limit be \(Z(0)\). The same bounds prove

\[
\boxed{Q_y(u)\longrightarrow Z(u)\quad\hbox{in }L^p,
\qquad0<p<2.}
\tag{9}
\]

The construction works jointly at every finite set of spatial positions. Since the finite quotients are stationary, their limit is stationary. It is a measurable factor of the input past. The finite-window tangent equation passes to the limit, as described below.

Equation (9) is an actual derivative on the common-noise space. This argument does not establish almost-sure differentiability with respect to all nearby rapidities, and no such stronger parameter topology is required here.

## Linearized sphere equation

At \(y=0\),

\[
dN=\frac1\xi P_NdW-\frac N{\xi^2}du.
\]

Differentiating (3) gives

\[
\boxed{
dZ
=-\frac{Z(N\cdot dW)+N(Z\cdot dW)}\xi
+\frac{dW\times N}{\xi^2}
-\frac Z{\xi^2}du,
\qquad N\cdot Z=0.
}
\tag{10}
\]

The finite-window tangents all use the same base path \(N\). On a fixed compact interval, their differences solve the homogeneous linear equation with bounded coefficients; its finite-interval maximal estimates lift convergence of the initial tangent in \(L^p\) to convergence of the continuous solutions. This passes the finite-window equations to (10). In particular the stationary tangent has a continuous semimartingale version.

For a homogeneous tangent \(H\), obtained by deleting the additive forcing in (10), Itô's formula gives

\[
d|H|^2=-\frac{2|H|^2}\xi N\cdot dW.
\]

Therefore

\[
\boxed{
\mathbb E|H(u)|^p
=e^{-p(2-p)u/(2\xi^2)}\mathbb E|H(0)|^p,
\qquad0<p<2.
}
\tag{11}
\]

This proves uniqueness of the stationary \(L^p\) tangent along the given stationary carrier. At the critical exponent \(p=2\), the homogeneous squared norm has zero drift rather than decay. This is the origin of the stationary second-moment singularity.

## Exact stationary tangent law

Let \(r=|Z|^2\). The cancellation between the linear drift and multiplicative noise in (10) yields

\[
dr=\frac2{\xi^4}du
-\frac{2r}\xi N\cdot dW
+\frac2{\xi^2}(N\times Z)\cdot dW,
\]

\[
d\langle r\rangle
=\frac{4r(1+\xi^2r)}{\xi^4}du.
\tag{12}
\]

The zero-flux stationary equation has normalized density

\[
\boxed{\pi_r(r)=\frac{\xi^2}{(1+\xi^2r)^2},\qquad r\geq0.}
\tag{13}
\]

The same density follows by taking the limit in (4), now justified by the common-noise derivative (9). Rotation covariance makes \(N\) uniform and the conditional tangent angle uniform. Hence

\[
\boxed{
\mathbb P(Z\in dz\mid N)
=\frac{\xi^2\,d^2z}{\pi(1+\xi^2|z|^2)^2},
\qquad z\in T_NS^2.
}
\tag{14}
\]

The tail and all finite fractional moments are explicit:

\[
\mathbb P(|Z|>R)=\frac1{1+\xi^2R^2},
\qquad
\mathbb E|Z|^p
=\xi^{-p}\Gamma(1+p/2)\Gamma(1-p/2),\quad0<p<2.
\tag{15}
\]

For \(J_\xi=-2\xi Z\), this gives (2) and

\[
\boxed{
\mathbb E|J_\xi|^p
=2^p\Gamma(1+p/2)\Gamma(1-p/2),\qquad0<p<2.
}
\tag{16}
\]

In particular \(\mathbb E|J_\xi|=\pi\), while its variance is infinite. Localized SDE estimates give continuous paths with local Hölder regularity below \(1/2\). These path properties do not restore a square-integrable stationary covariance.

## Exact regulated covariance

Keep a nonzero rapidity difference and define

\[
J_y(u)=-\frac{2\xi}y[N_y(u)-N_0(u)],\qquad
\varepsilon=\frac{y^2}{\xi^2},\qquad
\ell_y=\log\frac{2\xi}{|y|}.
\]

The equal-cut dot product is \(C_y=\mathbb E[N_y\cdot N_0]\), with

\[
1-C_y
=\frac\varepsilon2\left[
\left(1+\frac\varepsilon4\right)\log\left(1+\frac4\varepsilon\right)-1
\right].
\tag{17}
\]

For \(u\geq v\), the linear carrier drift gives
\(\mathbb E[N_y(u)\mid\mathcal F_v]=e^{-(u-v)/D_y}N_y(v)\).
Using this for each label and rotation covariance proves

\[
\boxed{
\mathbb E[J_y^\alpha(u)J_y^\beta(v)]
=\delta_{\alpha\beta}A_y
\left[e^{-|u-v|/D_y}+e^{-|u-v|/\xi^2}\right],
}
\tag{18}
\]

where

\[
A_y=\frac{4\xi^2(1-C_y)}{3y^2}
=\frac23\left[
\left(1+\frac\varepsilon4\right)\log\left(1+\frac4\varepsilon\right)-1
\right]
=\frac43\ell_y-\frac23+o(1).
\tag{19}
\]

Every component of the output-height quotient has variance

\[
\begin{aligned}
\mathbb E|J_y^\alpha(T)-J_y^\alpha(0)|^2
&=2A_y\left[2-e^{-T/D_y}-e^{-T/\xi^2}\right]\\
&\sim\frac{16}{3}\left(1-e^{-T/\xi^2}\right)\ell_y.
\end{aligned}
\tag{20}
\]

Thus the stationary logarithm occurs at every fixed \(\xi>0\), before any small-\(\xi\) limit.

For smooth compactly supported scalar tests, define

\[
\mathcal Q_y(f)=\int f\,dJ_y=-\int f'J_y\,du,
\]

\[
K_D(f,g)=\iint f'(u)g'(v)e^{-|u-v|/D}\,du\,dv
=\frac1{2\pi}\int\frac{2Dk^2}{1+D^2k^2}
\widehat f(k)\overline{\widehat g(k)}\,dk.
\]

Then

\[
\boxed{
\operatorname{Cov}(\mathcal Q_y^\alpha(f),\mathcal Q_y^\beta(g))
=\delta_{\alpha\beta}A_y[K_{D_y}(f,g)+K_{\xi^2}(f,g)].
}
\tag{21}
\]

For nonzero \(f\), \(K_{\xi^2}(f,f)>0\), so spatial smoothing does not remove the logarithmic divergence of the regulated second moment. The corresponding noise covariance contains both a delta term and a negative exponential term; their zero-frequency cancellation is retained automatically in (21).

## Infinite variance of the actual smooth tangent

The divergent regulated covariance is not the only evidence: the limiting tangent tested against a nonzero smooth function also has infinite variance.

Translate the test support into \([0,T]\). Conditional on \(N_0\) and the future input noise, the linear equation has the representation

\[
Z_u=H_{u,0}Z_0+F_u,
\]

where \(H\) is the homogeneous tangent propagator and \(F\) does not depend on \(Z_0\). The initial tangent retains the planar density (14), because future input increments are independent of the stationary past.

For a deterministic initial tangent vector \(v\), the homogeneous equation has

\[
\mathbb E|H_{u,0}v|^2=|v|^2,
\qquad
\mathbb E[H_{u,0}v\cdot H_{v',0}v]
=e^{-|u-v'|/\xi^2}|v|^2.
\]

Consequently

\[
\mathbb E\left|\int f'(u)H_{u,0}v\,du\right|^2
=|v|^2K_{\xi^2}(f,f)>0.
\]

After averaging initial tangent directions and rotations, each component test has a nonzero linear coefficient of \(Z_0\) with positive probability. Every nonzero one-dimensional projection of (14) has infinite variance. The affine conditional representation therefore gives

\[
\boxed{
\mathbb E\left|\int f\,dJ_\xi^\alpha\right|^2=\infty
\quad\hbox{for every nonzero smooth compactly supported }f.
}
\tag{22}
\]

The same tests are well-defined in every \(L^p\), \(p<2\), by (16) and integration by parts.

## A Gaussian-measure-preserving derivation

Rapidity is a curve of measure-preserving transformations, not an asserted one-parameter group. To place its tangent at the identity, define

\[
\mathcal S_y=\mathcal T_{\xi,y}\mathcal T_{\xi,0}^{-1},
\qquad \mathcal S_0=I.
\]

Let \(\omega=d\Omega\) be Gaussian white noise and put
\(W=\mathcal T_{\xi,0}^{-1}\Omega\). For a bounded smooth cylinder function

\[
F(\omega)=f(\langle\omega,g_1\rangle,\ldots,
\langle\omega,g_m\rangle),\qquad g_j\in C_c^\infty,
\]

define

\[
\boxed{
\mathfrak D_\xi F(\omega)
=\sum_j\partial_jf\,
\left\langle dJ_\xi(W),g_j\right\rangle,
\qquad
\langle dJ,g\rangle=-\int g'J\,du.
}
\tag{23}
\]

Equation (9) and the finite moments (16) justify differentiation in \(L^1\), and in lower fractional moments as appropriate. Since every \(\mathcal S_y\) preserves Gaussian measure \(\gamma\),

\[
\boxed{\int\mathfrak D_\xi F\,d\gamma=0.}
\tag{24}
\]

The chain rule gives the Leibniz identity. For bounded cylinder functions \(F,G\), it follows that

\[
\int F\,\mathfrak D_\xi G\,d\gamma
=-\int G\,\mathfrak D_\xi F\,d\gamma.
\tag{25}
\]

This is an explicit divergence-free derivation in the integrable \(L^p\) sense, with current (10), (14). It is not an \(L^2\) derivation on the usual smooth cylinder core: for the bounded cylinder exponential \(F=e^{i\langle\omega,g\rangle}\), the modulus of \(\mathfrak D_\xi F\) is the absolute value of the tangent test in (22).

## Small carrier scale

Here \(N_\xi\) denotes the zero-rapidity carrier at scale \(\xi\). Brownian scaling of (3) and (10) gives the exact process-law relation

\[
\boxed{(N_\xi(u),J_\xi(u))
\overset{\mathrm{law}}=
(N_1(u/\xi^2),J_1(u/\xi^2)).}
\tag{26}
\]

The stationary tangent is a measurable factor of two-sided Brownian noise, so spatial translation is ergodic. Rotation symmetry and (16) give \(\mathbb E J_1=0\). Ergodic averaging therefore implies, for every compactly supported smooth \(\varphi\),

\[
\boxed{
\int\varphi(u)J_\xi(u)\,du\longrightarrow0
\quad\hbox{in }L^p,\qquad0<p<2,
\quad\xi\downarrow0.
}
\tag{27}
\]

One way to justify the stated topology is to prove the claim first for step-function weights using the ergodic theorem. Choose \(q\) with \(\max(p,1)<q<2\); Minkowski's inequality and (16) bound the weighted averages in \(L^q\), giving uniform integrability in \(L^p\). Approximation of a smooth weight by step functions completes the argument. Schwartz weights follow by truncation using their integrable tails.

Taking \(\varphi=-f'\) proves the same weak-zero limit for \(dJ_\xi\). Its nonzero one-point law (2) persists, so this is a statement about smooth spatial testing, not pointwise convergence of the current. The centered derivation (23) also tends to zero in \(L^p\) on cylinders with bounded derivatives.

The regulated covariance shows why a nontrivial rescaling would be singular. For smooth tests,

\[
K_{\xi^2}(f,g)
=2\xi^2\int f'g'\,du+O(\xi^6).
\]

When \(|y|/\xi\to0\), equation (21) therefore has leading scale

\[
\boxed{
\frac{16}{3}\xi^2\log\frac{2\xi}{|y|}
\int f'g'\,du.
}
\tag{28}
\]

A finite local covariance depends on how the rapidity regulator and carrier scale approach zero together. Covariance matching alone is insufficient: at fixed \(\xi\), dividing \(J_y\), its increments, or its smooth tests by \(\sqrt{\ell_y}\) sends them to zero in every \(L^p\), \(p<2\), despite nonzero limiting normalized second moments. The apparent covariance comes from a loss of uniform integrability, not a demonstrated Gaussian tangent.

Thus this order of limits yields a well-defined but heavy-tailed stationary current, followed by a weak-zero unrenormalized small-scale limit. It does not produce a finite nonzero local nonlinear current. A proposed renormalized dynamics must specify its regulator, topology, and nontrivial limiting law separately.

## Microscopic matching and scope

The [finite-tail rapidity calculation](finite-tail-rapidity-tangent.md) differentiates the microscopic carrier recursion before taking its classical limit on a fixed scaled interval. Its initial auxiliary spin is rapidity independent. The stationary tangent here instead retains the derivative of the remote-boundary law and has the critical infinite variance (13). Those two orders of limits agree only in the topologies justified above; a fixed-window second-moment bound does not remain uniform when the stationary boundary is removed.

The [microscopic rapidity-flow calculation](rapidity-flow-limit.md) gives the corresponding exact harmonic-number divergence of the stationary derivative and the same packet logarithm. It also treats parameter-tested derivatives separately. The current note supplies the common-noise \(L^p\) derivative and its limiting heavy-tailed law rather than replacing that microscopic calculation.

The microscopic rapidity automorphism has a conserved-charge commutator tangent, and its fundamental swap point is related to the Hamiltonian. The present result identifies the continuum spatial rapidity tangent and a concrete singularity in matching that tangent uniformly. It does not identify \(\mathfrak D_\xi\), its small-\(\xi\) limit, or a prospective renormalization with physical XXX time evolution. In particular neither Gaussian invariance nor the logarithmic covariance establishes a KPZ current or scaling profile.
