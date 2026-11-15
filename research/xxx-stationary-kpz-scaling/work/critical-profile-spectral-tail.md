# A necessary temporal spectral tail for the KPZ profile

Date: 2026-11-15. Status: conditional analytic consequence of the specified conjecture, not independently reviewed. No numerical computation was performed.

The original Schwartz-test conjecture forces an exact $R^{-4/3}$ tail in every nontrivial positive momentum-averaged critical temporal spectral measure. Consequently the limiting packet belongs to the fractional generator domain of order $s$ precisely when $0\leq s<2/3$. The endpoint fails logarithmically. This conclusion uses the target's variance, without assuming convergence of any microscopic spatial moment or existence of a limiting stochastic process.

The leading scalar resolvent coefficient was already identified in [the memory calculation](memory-route.md). The additional result here is the positive spectral tail, its domain consequence, and an obstruction to uniform critical graph bounds and reversible dissipative closures. These are necessary tests; they do not establish the profile or distinguish it from every other variance-one profile with the same spreading exponent.

## Positive packet spectrum

Use [the averaged resolvent criterion](resolvent-criterion.md), including its thermodynamic-limit convention:

\[
F(k,t)=\int\cos(\omega t)\,\nu_k(d\omega),
\qquad \nu_k(\mathbb R)=1.
\tag{1}
\]

Fix a nonzero nonnegative $\psi\in C_c^\infty(\mathbb R)$ and define

\[
M_0=\int\psi(p)\,dp,
\qquad m_2=M_0^{-1}\int p^2\psi(p)\,dp>0.
\]

Let $P_{\varepsilon,\psi}$ be the $\psi/M_0$ mixture of the laws of $\omega/\varepsilon^{3/2}$ under $\nu_{\varepsilon p}$. This is a symmetric probability measure. Its characteristic function is

\[
h_{\varepsilon,\psi}(t)
=M_0^{-1}\int\psi(p)F(\varepsilon p,\varepsilon^{-3/2}t)\,dp.
\tag{2}
\]

Assume the input conjecture with its single constant $a>0$. The averaged resolvent theorem gives weak convergence

\[
P_{\varepsilon,\psi}\Rightarrow P_{a,\psi},
\qquad
h_{a,\psi}(t)
=M_0^{-1}\int\psi(p)\widehat f_{\mathrm{KPZ}}(ap|t|^{2/3})\,dp.
\tag{3}
\]

This is a conclusion in the original weak spatial topology, rather than an assumption of convergence at an individual momentum. Positivity in (1) supplies the limiting probability measure. No positivity of the microscopic spatial correlations is required.

## The cusp and positive resolvent

Evenness and variance one give

\[
1-\widehat f_{\mathrm{KPZ}}(q)=\frac{q^2}{2}+o(q^2).
\]

Indeed divide the integral of $1-\cos(qu)$ by $q^2$ and use the integrable majorant $u^2/2$. Compact support of $\psi$ then gives

\[
\boxed{
1-h_{a,\psi}(t)
=c_\psi |t|^{4/3}+o(|t|^{4/3}),
\qquad c_\psi=\frac{a^2m_2}{2}>0.
}
\tag{4}
\]

Write

\[
r_\psi(z)=\int\frac{z}{z^2+\Omega^2}\,P_{a,\psi}(d\Omega),
\qquad
D_\psi(z)=1-zr_\psi(z).
\]

The positive spectral and time representations are

\[
D_\psi(z)
=\int\frac{\Omega^2}{z^2+\Omega^2}\,P_{a,\psi}(d\Omega)
=z\int_0^\infty e^{-zt}[1-h_{a,\psi}(t)]\,dt.
\tag{5}
\]

Moreover $0\leq1-h_{a,\psi}(t)\leq c_\psi |t|^{4/3}$ by the same cosine inequality. Substituting $s=zt$ in (5) and applying dominated convergence proves

\[
\boxed{
D_\psi(z)\sim d_\psi z^{-4/3},
\qquad d_\psi=c_\psi\Gamma(7/3).
}
\tag{6}
\]

In microscopic notation this is the ordered necessary test

\[
\lim_{z\to\infty}z^{4/3}\lim_{\varepsilon\downarrow0}
\left[
1-\frac z{M_0}\int\psi(p)\,
\varepsilon^{3/2}R(\varepsilon p,\varepsilon^{3/2}z)\,dp
\right]=d_\psi.
\tag{7}
\]

The hydrodynamic limit is inside the high-frequency limit. At a fixed microscopic scale, arbitrarily large frequency probes the ordinary microscopic short-time expansion instead.

## Exact tail by a positive Stieltjes transform

Let $Q$ be the push-forward of $P_{a,\psi}$ under $\Omega\mapsto\Omega^2$ and define the locally finite positive measure $d\eta(x)=x\,dQ(x)$. It satisfies $\int(1+x)^{-1}d\eta(x)\leq1$, and

\[
\mathscr S[\eta](s)
=\int\frac{d\eta(x)}{s+x}
=D_\psi(\sqrt s)
\sim d_\psi s^{-2/3}.
\tag{8}
\]

The positive-measure Stieltjes form of Karamata's theorem, at index $\beta=1/3$, yields

\[
H(s):=\eta([0,s])
\sim\frac{\sin(\pi/3)}{\pi/3}d_\psi s^{1/3}
=\frac{3\sqrt3}{2\pi}d_\psi s^{1/3}.
\tag{9}
\]

The theorem and its constant are stated in [Langer and Woracek, Theorem A.7 and Remark A.8](https://www.cambridge.org/core/journals/proceedings-of-the-royal-society-of-edinburgh-section-a-mathematics/article/karamatas-theorem-for-regularized-cauchy-transforms/ABA8623327863300AD92FA45C94E2CC5). Closed or open endpoint conventions have the same asymptotic here.

Integration by parts now gives

\[
Q((s,\infty))
=-\frac{H(s)}s+\int_s^\infty\frac{H(x)}{x^2}\,dx
\sim\frac12\frac{H(s)}s.
\tag{10}
\]

The boundary at infinity vanishes since $H(s)=O(s^{1/3})$. The integral asymptotic in (10) follows either by the usual regular-variation integral theorem or by rescaling $x=sy$ and using power upper bounds. Equations (9)–(10) prove

\[
\boxed{
P_{a,\psi}(|\Omega|>R)
\sim K_\psi R^{-4/3},
\qquad
K_\psi=
\frac{3\sqrt3}{4\pi}d_\psi
=\frac{\sqrt3\,\Gamma(4/3)}{2\pi}a^2m_2.
}
\tag{11}
\]

This tail statement does not assert that $P_{a,\psi}$ has a density, so no derivative asymptotic is silently inferred. The familiar formal density exponent $7/3$ is consistent with (11), but requires additional density regularity if asserted pointwise.

## Sharp fractional domain threshold

Realize the limiting covariance on its cyclic Hilbert space $L^2(P_{a,\psi})$, with source $X=1$ and self-adjoint generator $L$ acting by multiplication by $\Omega$. This representation only uses the two-point function.

Tail integration of (11) proves

\[
\boxed{
X\in D(|L|^s)\quad\Longleftrightarrow\quad 0\leq s<\frac23.
}
\tag{12}
\]

At the endpoint the explicit divergence is

\[
\boxed{
\int_{|\Omega|\leq R}|\Omega|^{4/3}\,P_{a,\psi}(d\Omega)
\sim\frac43K_\psi\log R.
}
\tag{13}
\]

For $q>4/3$ the same calculation gives

\[
\int_{|\Omega|\leq R}|\Omega|^q\,P_{a,\psi}(d\Omega)
\sim\frac{(4/3)K_\psi}{q-4/3}R^{q-4/3}.
\tag{14}
\]

In particular the truncated second moment is asymptotic to $2K_\psi R^{2/3}$, in agreement with (9).

Weak convergence in (3) and bounded continuous truncation imply that, for every $s\geq2/3$,

\[
\boxed{
\liminf_{\varepsilon\downarrow0}
\int|\Omega|^{2s}\,P_{\varepsilon,\psi}(d\Omega)=\infty.
}
\tag{15}
\]

Thus a proposed uniform order-$2/3$ or stronger graph bound on critical physical packets would contradict the target, rather than help prove it. Uniform bounds below this order are not supplied by the conjecture: weak convergence alone does not prevent microscopic high-frequency excess mass. Likewise (13) does not give a specified joint rate with $R=R(\varepsilon)$; the two limits must stay ordered unless an additional uniform estimate is proved.

The classical fixed-packet short-time cusp adopted in [the current-spectrum baseline](current-spectrum-baseline.md) concerns a different limit and has domain threshold one. It is compatible with (12): packet wavelength and time are rescaled before the macroscopic spectral tail is taken. Neither result authorizes exchanging these limits.

## A reversible dissipative closure is impossible

A separate immediate consequence of (4) is that this nonconstant covariance cannot have the form

\[
h_{a,\psi}(t)=\int_{[0,\infty)}e^{-\lambda t}\,\vartheta(d\lambda),
\qquad t\geq0,
\tag{16}
\]

for a probability measure $\vartheta$. If $\vartheta$ gives positive mass to any interval $[b,B]\subset(0,\infty)$, then

\[
\liminf_{t\downarrow0}\frac{1-h_{a,\psi}(t)}t
\geq b\,\vartheta([b,B])>0,
\]

contradicting (4). If it gives no such mass, $\vartheta=\delta_0$ and the covariance is constant, also contradicting $c_\psi>0$.

Consequently a stationary reversible Markov semigroup, or any self-adjoint nonpositive contraction generator with the physical source as its autocorrelation observable, cannot realize the target. The conclusion holds even with hidden variables if the full stationary semigroup is reversible. It does not apply to the actual unitary XXX group, reversible Hamiltonian dynamics with a time-reversal involution, or a nonreversible stochastic closure. Positive *Fourier* spectral measure (1) and positive *Laplace* mixture (16) are distinct properties.

The useful continuation target remains a positive joint low-frequency response estimate or a comparison of singular propagators. A regular critical generator bound, or a reversible dissipative replacement of the physical two-point function, is incompatible with the conjectured outcome.
