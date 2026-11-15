# Vanishing invariant area in the open three-spin chain

Date: 2026-11-15. Status: analytic invariant-projection theorem and exact residual-feedback coefficient; not independently reviewed. No numerical computation was performed.

The completed Yangian area of the actual open three-spin logarithmic chain has zero projection onto the full temporal invariant subspace. The proof retains the physical rotation accumulated during each shape period. Identity resonance has product-measure zero because the physical monodromy is a nonconstant analytic function on a connected regular invariant domain. The longitudinal area has zero orbit mean by an exact derivative identity; the transverse period impulses cancel geometrically on every nonresonant orbit.

Consequently the previously bounded low-frequency coefficients are exact: the residual feedback is $-(2/9)z^2+o(z^2)$ and its positive full-flow response is $(2/9)z+o(z)$.

## Model and conserved coordinate

Use the actual open chain and its unit-clock generator from [the residual-feedback calculation](three-spin-residual-feedback.md), writing its spins as $n,m,p$. Set

\[
S=n+m+p,\qquad
Y=n\times m+n\times p+m\times p,\qquad
V=n\times p,\qquad s=p-n.
\tag{1}
\]

The exact bounded-domain identities are

\[
AY=s,\qquad A(S\times Y)=Y+V.
\tag{2}
\]

Let $P$ denote the orthogonal projection onto the full kernel of the skew-adjoint Koopman generator $A$ in product-sphere $L^2$. Since $S\times Y$ and its derivative are bounded, the second identity gives $PV=-PY$. It remains to prove $PY=0$; rotational covariance alone would not establish that statement.

For the shape coordinates write

\[
a=1+n\cdot m,\qquad b=1+m\cdot p,\qquad c=1+n\cdot p,
\]

\[
E=ab,\qquad \sigma=a+b+c-2,\qquad R=|S|=\sqrt{1+2\sigma},
\qquad \tau=n\cdot(m\times p).
\tag{3}
\]

The [elliptic orbit reduction](three-spin-elliptic-orbit.md) proves conservation of $E,S$, and

\[
\tau^2=2Ec-\sigma^2,\qquad
\dot a=\tau/b,\qquad
h=2+\sigma-\frac{\sigma^2}{2E}.
\tag{4}
\]

## The connected regular invariant domain

Put $r=\sqrt E$. Nonconstant shape orbits have the invariant domain

\[
\boxed{
\mathcal D=\{(r,\sigma):0<r<2,\quad2r(r-1)<\sigma<2r\}.}
\tag{5}
\]

Indeed $h>2r$ is equivalent to

\[
(\sigma-r^2)^2<r^2(2-r)^2,
\]

which gives the two boundaries in (5). Every actual noncoplanar triple satisfies this inequality: by (4),

\[
0<\tau^2\leq2E(2+\sigma-2r)-\sigma^2.
\]

Conversely each point of (5) admits a noncoplanar configuration with

\[
a=b=r,\qquad c=2+\sigma-2r,\qquad\tau>0.
\tag{6}
\]

Here $0<c<2$ because $c>2(r-1)^2\geq0$ and $c<2$. The Gram matrix with diagonal entries one and off-diagonal entries $r-1,r-1,c-1$ has positive leading minors and determinant

\[
\tau^2=2r^2(2+\sigma-2r)-\sigma^2>0.
\]

It therefore defines such an oriented triple. Its Cholesky realization is real analytic on all of $\mathcal D$. The map $(r,u)\mapsto(r,2r(r-1)+u[2r-2r(r-1)])$, $0<u<1$, shows that $\mathcal D$ is connected. Also $R>0$ throughout the domain: $1+2\sigma>(2r-1)^2\geq0$.

The zero-gap, collinear, and coplanar sets have product-sphere measure zero. Thus configurations outside the regular domain do not contribute to the invariant projection considered here.

## An analytic physical monodromy

Let

\[
a_\pm=\frac{h\pm\sqrt{h^2-4E}}2,
\qquad
k^2=1-a_-/a_+,
\qquad
T=2\sqrt{\frac{2E}{a_+}}K(k).
\tag{7}
\]

These are real analytic on $\mathcal D$, and $T$ is the full shape period. Start the physical spin flow at the analytic section (6), represented by the invertible three-column matrix $X_0=(n_0,m_0,p_0)$. Let $X_T$ contain the evolved spins at time $T$ and set

\[
\mathcal R(r,\sigma)=X_TX_0^{-1}.
\tag{8}
\]

The shape and the sign of its velocity return after the full period, so the final triple has the same Gram matrix and the same orientation as the initial triple. Hence $\mathcal R\in\mathrm{SO}(3)$ and $\mathcal R S=S$.

For fixed invariants in $\mathcal D$, the reduced curve consists of the two signs of $\tau$ over $a_-\leq a\leq a_+$, joined at the two turning points. It is one periodic shape orbit and crosses the section (6). Any regular physical triple with these invariants is a global rotation of a time translate of this orbit: its Gram matrix and the sign of its nonzero determinant specify its proper-rotation class. Thus its period monodromy is conjugate to (8); no second regular component with a different identity-resonance condition is being omitted.

The matrix in (8) is real analytic on the entire connected domain. To justify this across azimuth-chart degeneracies, use the original spin ODE: on every compact neighborhood in $\mathcal D$, its two bond gaps stay bounded below by $E/2>0$ along each orbit. The analytic vector field therefore has analytic initial-data and time dependence along the finite interval of length $T$. Composition with the analytic section, period, and inverse $X_0^{-1}$ proves analyticity of (8). No division by a transverse spin component occurs.

The monodromy is not identically the identity. In the regular small-gap path $\sigma=\kappa\sqrt E$ with, for example, fixed $\kappa=1$, the [physical Floquet calculation](three-spin-floquet-resolvent.md) supplies a continuous unreduced azimuth angle

\[
\Delta\phi
=-\kappa\sqrt{\frac2{a_+}}\log\frac{4a_+}{\sqrt E}+O(1),
\qquad a_+\longrightarrow2-\kappa^2/2.
\tag{9}
\]

The chosen azimuth remains valid on this path for sufficiently small $E$. Its continuous angle diverges as $E\downarrow0$. If $\mathcal R$ were identically the identity, this angle would take values in $2\pi\mathbb Z$ along the connected path, and continuity would make it constant, contradicting (9).

Therefore the real analytic function

\[
d(r,\sigma)=\|\mathcal R(r,\sigma)-I\|_{\rm F}^2
\]

is not identically zero. The zero set of a nonzero real analytic function on a connected open set has Lebesgue measure zero. Applied here, this proves

\[
\boxed{\{(r,\sigma)\in\mathcal D:\mathcal R(r,\sigma)=I\}
\text{ has two-dimensional Lebesgue measure zero}.}
\tag{10}
\]

Only identity rotation is excluded. A nonidentity rotation of finite order still cancels transverse period averages and needs no exclusion.

## The equilibrium invariant law does not charge resonance

The iid product-sphere invariant law is absolutely continuous in the two shape invariants on $\mathcal D$. One direct argument fixes $m$ as the polar axis and writes the relative azimuth of $n,p$ as $\theta$. Their gap variables $a,b$ and $\theta$ have a constant density on $(0,2)^2\times(0,2\pi)$ after integrating the global orientation. Moreover

\[
c=1+(a-1)(b-1)
+\sqrt{a(2-a)b(2-b)}\cos\theta.
\tag{11}
\]

The Jacobian of $(a,b,\theta)\mapsto(E,\sigma,a)$ has absolute value

\[
a\sqrt{a(2-a)b(2-b)}\,|\sin\theta|
=a|\tau|.
\tag{12}
\]

It is nonzero outside a set of initial measure zero. Local changes of variables on a countable covering therefore give an absolutely continuous law for $(E,\sigma,a)$, and hence for $(E,\sigma)$ and $(r,\sigma)$. Combining this with (10) proves that almost every iid initial configuration has a nonidentity physical monodromy.

This step is necessary: zero Lebesgue measure in an invariant chart alone would not exclude a singular equilibrium measure supported on resonance.

## Longitudinal and transverse Cesàro mean

At a regular nonresonant initial configuration, the physical solution satisfies

\[
Y(t+T)=\mathcal R Y(t),\qquad \mathcal R S=S.
\tag{13}
\]

The component parallel to $S$ has zero period integral. In fact the exact vector product and (4) give

\[
\boxed{S\cdot Y=\tau=E\frac{d}{dt}\log a.}
\tag{14}
\]

The positive gap $a(t)$ is periodic, so integrating (14) over any full shape period gives zero.

On the transverse plane, let $I_\perp=\int_0^T Y_\perp(t)\,dt$. Integrating (13) through $m$ periods gives

\[
\int_0^{mT}Y_\perp(t)\,dt
=\sum_{j=0}^{m-1}\mathcal R^jI_\perp.
\tag{15}
\]

Because the planar rotation is not the identity, $I-\mathcal R$ is invertible there and these geometric sums are bounded independently of $m$, with an orbit-dependent bound. The unfinished last period contributes a bounded remainder as well. Dividing by the observation time and using the zero longitudinal mean proves

\[
\frac1t\int_0^tY(u)\,du\longrightarrow0
\quad\text{for almost every initial configuration.}
\tag{16}
\]

No uniform bound near resonance is required for this qualitative conclusion. The observable $Y$ is uniformly bounded on the compact spin configuration space, so dominated convergence upgrades (16) to $L^2$. The unitary mean ergodic theorem identifies its limit with $PY$. Together with (2),

\[
\boxed{PY=PV=0.}
\tag{17}
\]

This is a theorem for these two area observables, not triviality of the full invariant algebra. For example the conserved total spin remains nonconstant.

## Exact residual coefficient

In the notation of [the residual-feedback calculation](three-spin-residual-feedback.md),

\[
r_{m res}=-AV,\qquad q_z=z^2(z^2-A^2)^{-1},
\qquad b(z)=\langle q_zr_{m res},s\rangle.
\]

The prior exact identities are

\[
b(z)=-z^2\left[\frac29-\langle V,q_zY\rangle\right],
\qquad
\mathcal M_{r_{m res}}(z)
=z\left[\frac29-\langle V,q_zV\rangle\right].
\tag{18}
\]

Strong spectral convergence $q_z\to P$ and (17) now give

\[
\boxed{b(z)=-\frac29z^2+o(z^2),\qquad
\mathcal M_{r_{m res}}(z)=\frac29z+o(z).}
\tag{19}
\]

The corrected source $H_z=Y-q_zV$ also converges to $Y$ in the actual $A$ graph norm: its source difference tends to zero by $PV=0$, and $\|Aq_zV\|_2\leq z\|V\|_2/2$. Thus its retained spin contact is

\[
\langle AH_z,s\rangle=\frac23-\frac29z^2+o(z^2).
\tag{20}
\]

The proof does not give a uniform resonance-avoidance rate, a quantitative remainder in (19), or an infinite-chain critical response. It completes the invariant contribution and the small-frequency coefficient for this actual finite interacting model.
