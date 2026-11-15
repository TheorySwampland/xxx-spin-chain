# Nonstationary vector mark in the simultaneous small-gap region

Date: 2026-11-15. Status: uniform local Abel estimate and conditional endpoint contribution, not independently reviewed. No numerical computation was performed.

Both small-gap relative-equilibrium branches have a rapidly rotating spin component even when their shape oscillation is slow. Repeated integration by parts first controls the actual mark on a bounded scaled-shape region, and then on the entire simultaneous small-gap region $h=A+B\leq h_0$. The stronger bound is $|K_zn|\leq C_k[z\sqrt{Eh}+h^{(k+1)/2}]$, uniformly through all Floquet resonances. Its conditional integral controls the complete shrinking simultaneous-gap corner of the axial coefficient. It does not estimate the remaining part of the two Legendre moments.

## Bounded scaled shape

Use the open three-spin flow and its invariants from [the elliptic-orbit note](three-spin-elliptic-orbit.md). Set

\[
e=\sqrt E,\qquad \kappa=\sigma/e,\qquad
H=h/e,\qquad 2\leq H\leq H_0,
\tag{1}
\]

where $H_0>2$ is fixed. The variable $e$ here is an invariant square root, not the first bond gap. The relations $h=2+\kappa e-\kappa^2/2=eH$ give the two branches

\[
\boxed{\kappa=e\pm\sqrt{4+e^2-2eH}=\pm2+O_{H_0}(e).}
\tag{2}
\]

Put $q=\tfrac12\log(a/b)$, so $a=e e^q$ and $b=e e^{-q}$. In the scaled time $u=t/\sqrt e$, the exact shape equations are

\[
\boxed{
q_{uu}=-2\sinh q,
\qquad
q_u^2=2(H-2\cosh q).
}
\tag{3}
\]

Consequently $q,q_u$, and every fixed number of their $u$ derivatives remain uniformly bounded for all real times, all $2\leq H\leq H_0$, and both branches in (2). In particular $a/e$ and $b/e$ lie in a fixed compact subset of $(0,\infty)$. The shape period is at most $C_{H_0}\sqrt e$; at $H=2$ this means the limiting small-oscillation period, while the shape itself is constant.

## A uniformly nonzero vector phase speed

Let $S=n+m+p$, $R=|S|=\sqrt{1+2\kappa e}$, and use a fixed complex coordinate on the plane perpendicular to $S$. From the exact phase equation, with $Y=e^{-q}=b/e$,

\[
n_\perp(u)=\sqrt e\,A(u)e^{i\phi(u)},
\qquad
A(u)=\frac{\sqrt{2Y+e(2\kappa Y-Y^2-\kappa^2)}}{R},
\tag{4}
\]

\[
\phi_u=e^{-1/2}\Omega(u),
\qquad
\Omega(u)=R\frac{-\kappa Y+e(\kappa-Y)}
{2Y+e(2\kappa Y-Y^2-\kappa^2)}.
\tag{5}
\]

For small $e$, uniformly over the region (1), the amplitude is bounded above and below by positive constants, and

\[
\boxed{\Omega=\mp1+O_{H_0}(e),\qquad |\Omega|\geq\frac12.}
\tag{6}
\]

Every fixed number of $u$ derivatives of $A$, $\Omega$, and $\Omega^{-1}$ is uniformly bounded. This follows directly from (3) and the positive denominator in (4)–(5). Thus the vector phase has no stationary point in this entire bounded-shape neighborhood. This fact is stronger than a bound on the Floquet denominator alone.

## Repeated Laplace integration by parts

For $0<z\leq1$, the forward transverse Abel response is

\[
(Q_z^+n)_\perp
=ze\int_0^\infty e^{-z\sqrt e\,u}A(u)e^{i\phi(u)}\,du.
\tag{7}
\]

Write $\lambda=e^{-1/2}$ and $\eta=z\sqrt e$. In one integration by parts, use $\partial_u e^{i\phi}=i\lambda\Omega e^{i\phi}$. Each boundary contribution gains a factor $\lambda^{-1}$; each remaining amplitude is obtained by differentiating its predecessor divided by $i\Omega$, with an additional term proportional to $\eta$. Since $0<\eta\leq1$ and the coefficient bounds from (6) hold for all times, after $k$ integrations the integral in (7) has absolute value at most

\[
C_k\sum_{j=1}^k\lambda^{-j}
+\frac{C_k\lambda^{-k}}\eta.
\]

The terminal integral is estimated in absolute value only after these integrations. Multiplication by $ze$ therefore gives, for every fixed integer $k\geq1$,

\[
\boxed{
|(Q_z^+n)_\perp|
\leq C_{k,H_0}\left[ze^{3/2}+e^{(k+1)/2}\right].
}
\tag{8}
\]

The backward orbit has the same uniform derivative bounds and the opposite nonzero phase speed, so (8) holds for $Q_z^-$. It therefore holds for their time-odd half-difference $K_z=(Q_z^+-Q_z^-)/2$.

For the longitudinal part, $S\cdot n=1+\sigma-b$. Its shape mean cancels from $K_z$. Since $b\leq C e$ and its period is at most $C\sqrt e$, the centered periodic primitive has norm at most $C e^{3/2}$. Laplace integration by parts gives

\[
|(K_zn)_\parallel|\leq C_{H_0}ze^{3/2}.
\]

Combining the two parts proves the actual full-vector estimate

\[
\boxed{
|K_zn|\leq C_{k,H_0}
\left[ze^{3/2}+e^{(k+1)/2}\right],
\quad 0<z\leq1,\quad 2\leq H\leq H_0.
}
\tag{9}
\]

The constants are uniform in the initial shape phase and include every Floquet resonance. The remainder in (9) has no factor $z$; this is the explicit cost of bounding the final infinite-time integral. No cancellation of an unspecified resonant numerator is assumed.

## Exact limiting orbit

At $H=2$, the first branch is $p=n$ and $a=b=e$. Here $S=2n+m$, $R^2=1+4a$, and every spin rotates rigidly about $S$. The exact response is

\[
\boxed{
K_zn=\frac{za}{1+4a+z^2a^2}(n\times m).
}
\tag{10}
\]

The second branch is $p=2(n\cdot m)m-n$, again with $a=b=e$. Then $m$ is the fixed rotation axis, the angular frequency has magnitude $1/a$, and

\[
\boxed{
K_zn=\frac{za}{1+z^2a^2}(n\times m).
}
\tag{11}
\]

Both formulas exhibit the $za^{3/2}$ vector scale in (9). The uniform argument above also treats the nonconstant shape orbits surrounding these two limiting configurations.

## Conditional volume and the axial coefficient

Now fix the first pair $n,m$, with first gap $a$ small, and condition over uniform $p$. The exact conditional coordinates from the resonance-average note give

\[
\boxed{
h=a+b+\frac{(2-a)(2-b)}2\sin^2\theta,
\qquad d\omega(p)=\frac{db\,d\theta}{4\pi}.
}
\tag{12}
\]

On $H=h/\sqrt{ab}\leq H_0$, the inequality $a+b\leq H_0\sqrt{ab}$ implies $c_{H_0}a\leq b\leq C_{H_0}a$. Equation (12) then gives $|\sin\theta|\leq C_{H_0}\sqrt a$. Thus

\[
\boxed{\mathbb P_p(H\leq H_0\mid n,m)\leq C_{H_0}a^{3/2}.}
\tag{13}
\]

Both azimuth neighborhoods, near $\theta=0$ and $\theta=\pi$, are retained. In this region $e=\sqrt{ab}\asymp a$.

For any invariant cutoff $0\leq w\leq1$ supported in $H\leq H_0$, covariance and spin parity imply

\[
\mathbb E_p[wK_zn]
=\gamma_{\mathrm{eq},z}(a)(n\times m).
\]

Equations (9), (13), and $|n\times m|=\sqrt{a(2-a)}$ prove

\[
\boxed{
|\gamma_{\mathrm{eq},z}(a)|
\leq C_{k,H_0}
\left[za^{5/2}+a^{(k+3)/2}\right].
}
\tag{14}
\]

This is an actual conditional source coefficient, not a bound on a separately averaged phase.

For completeness, the portion of the two Legendre moments in [the axial source identity](current-axial-projection.md#two-legendre-coefficients) lying in $0<a\leq M^{-2}$ obeys

\[
\boxed{
\left|\int_0^{M^{-2}}
[P_M(a-1)-P_{M+1}(a-1)]\gamma_{\mathrm{eq},z}(a)\,da\right|
\leq C_{k,H_0}\left[zM^{-7}+M^{-(k+5)}\right].
}
\tag{15}
\]

This follows from (14) and $|P_\ell|\leq1$; no signed cancellation is needed in this concentrated corner. The estimate does not cover the remaining $a$ interval or the unbounded-shape region $H>H_0$. In particular it does not by itself imply a rate for the complete two Legendre moments, nor a harmonic regularity theorem for the full axial coefficient.

## Extension to the entire simultaneous small-gap region

The bounded-$H$ restriction can be removed while $h$ itself remains small. Assume

\[
0<2e\leq h\leq h_0,
\qquad e=\sqrt E,
\tag{16}
\]

where the absolute $h_0>0$ is chosen sufficiently small. The exact invariant relation is

\[
\sigma=e^2\pm e\sqrt{4+e^2-2h},
\qquad \kappa=\sigma/e=\pm2+O(h).
\tag{17}
\]

Use a new scaled time $v=t\sqrt h/e$ and write $y=\sqrt{b/h}$. Put $\alpha=A/h$ and $\beta=B/h$, so $\alpha+\beta=1$, $\alpha\beta=e^2/h^2$. The cubic shape equation gives

\[
\boxed{
y_v^2=\frac12(\beta-y^2)(y^2-\alpha),
\qquad
y_{vv}=\frac y2-y^3,
\qquad |y_v|\leq Cy.
}
\tag{18}
\]

Here $0<y\leq1$. The smooth oscillator equation makes (18) valid through each turning point. It also implies $|\partial_v^j y|\leq C_jy$ for every fixed $j$: differentiate the polynomial equation inductively, using $|y_v|\leq Cy$. Thus every fixed number of logarithmic derivatives of $y$, and of any fixed power of $y$, is uniformly bounded. No lower bound on $\alpha$ is required.

The transverse norm has the form $|n_\perp|=\sqrt h\,F(v)$, where

\[
F(v)=\frac yR\sqrt{2(1+\sigma)-b-\sigma^2/b}.
\tag{19}
\]

Since $b\geq A=e^2/B$, one has $e^2/b\leq B\leq h$ and $\sigma^2/b\leq Ch$. Equations (17)–(18) show that the square-root argument in (19) is bounded below by a positive constant and has uniformly bounded derivatives. In fact $|\partial_v^jF|\leq C_jy\leq C_j$.

The same exact azimuth equation gives

\[
\phi_v=h^{-1/2}\Omega(v),
\qquad
\Omega(v)=R\frac{\kappa e^2/b-e-\kappa}
{2(1+\sigma)-b-\sigma^2/b}.
\tag{20}
\]

Hence $\Omega=\mp1+O(h)$, $|\Omega|\geq1/2$, and every fixed number of $v$ derivatives of $\Omega$ and $\Omega^{-1}$ is uniformly bounded. The potentially large reciprocal powers of $b$ always occur multiplied by $e^2$ or $\sigma^2$; (18) preserves their small $O(h)$ bound after time differentiation.

The forward transverse resolvent now reads

\[
(Q_z^+n)_\perp
=ze\int_0^\infty e^{-ze v/\sqrt h}
F(v)e^{i\phi(v)}\,dv.
\]

Repeat the argument for (8), with oscillation parameter $h^{-1/2}$ and damping $ze/\sqrt h\leq\sqrt h/2$. It proves

\[
|(Q_z^\pm n)_\perp|
\leq C_k\left[ze\sqrt h+h^{(k+1)/2}\right].
\]

For the longitudinal part, the exact positive-period mass remains bounded even when the shape period diverges relative to $\sqrt e$:

\[
T\overline b=2\sqrt2\,e\sqrt B\,\mathrm E(k)\leq Ce\sqrt h.
\]

Its centered primitive therefore gives $|(K_zn)_\parallel|\leq Cze\sqrt h$. The actual full-vector bound is

\[
\boxed{
|K_zn|\leq C_k\left[z\sqrt{Eh}+h^{(k+1)/2}\right],
\qquad 0<z\leq1,\quad 2\sqrt E\leq h\leq h_0.
}
\tag{21}
\]

The constants are independent of $h/e$, including its divergence, and of the initial phase. Thus (21) controls the actual mark in all simultaneous small-gap configurations, not only a neighborhood with bounded scaled shape.

## Full shrinking endpoint contribution

For fixed first gap $0<a\leq d\leq h_0$, equation (12) implies

\[
h\leq d\quad\Longrightarrow\quad
b\leq d,\qquad |\sin\theta|\leq C\sqrt d.
\]

Consequently the conditional volume is at most $Cd^{3/2}$. On this region $e\sqrt h=\sqrt{abh}\leq\sqrt a\,d$. Combining this fact with (21), covariance, and parity gives, for any invariant cutoff $0\leq w_d\leq1$ supported in $h\leq d$,

\[
\mathbb E_p[w_dK_zn]
=\gamma_{d,z}(a)(n\times m),
\]

\[
\boxed{
|\gamma_{d,z}(a)|
\leq C_k\left[zd^{5/2}+a^{-1/2}d^{(k+4)/2}\right].
}
\tag{22}
\]

Let $d=a^\nu$ with any fixed $0<\nu\leq1$. This includes the entire corresponding shrinking simultaneous-gap region. Its contribution to the Legendre corner $0<a\leq M^{-2}$ satisfies

\[
\boxed{
\left|\int_0^{M^{-2}}[P_M(a-1)-P_{M+1}(a-1)]
\gamma_{a^\nu,z}(a)\,da\right|
\leq C_{k,\nu}
\left[zM^{-(5\nu+2)}+M^{-(\nu(k+4)+1)}\right].
}
\tag{23}
\]

For every fixed $\nu>0$, the first exponent is strictly greater than two, and the second can be made greater than two by choosing a fixed sufficiently large $k$. Thus this corner is smaller than the target $M^{-2}$ source scale. This conclusion concerns the displayed shrinking corner and retained invariant cutoff. It does not control the complementary $h>a^\nu$ region, the remaining first-gap interval, or differentiated dependence of the full conditional coefficient.
