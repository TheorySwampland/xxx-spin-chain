# Three-spin Floquet phase and the time-odd Abel response

Date: 2026-11-15. Status: exact phase reconstruction and retained-impulse upper estimate, not independently reviewed. No numerical computation was performed.

The open three-spin flow has a logarithmically winding rotation about its conserved total spin during one shrinking shape period. Its transverse Abel response therefore contains a genuine Floquet denominator. Keeping the complete one-period vector impulse gives an upper bound of order $z\sqrt E$ away from phase resonance; the time-odd longitudinal response has that bound without a resonance restriction. The bound leaves possible cancellation of the vector impulse at resonance unresolved. It supplies no Sobolev classification of the vector resolvent or its current projection.

## Phase reconstruction

Use the variables and dynamics of [the elliptic orbit calculation](three-spin-elliptic-orbit.md):

\[
E=ab,\quad S=n+m+p,\quad R=|S|=\sqrt{1+2\sigma},
\quad s=2+\sigma,
\]

\[
h=s-\frac{\sigma^2}{2E},\qquad
A+B=h,\qquad AB=E,
\qquad 0<A<B.
\tag{1}
\]

The shape variable $b$ oscillates between $A$ and $B$ with period

\[
T=2\sqrt{\frac{2E}{B}}K(k),\qquad
k^2=1-A/B.
\tag{2}
\]

Assume $R>0$ and choose a fixed oriented orthonormal basis in the plane perpendicular to $S$. Since

\[
S\cdot n=1+\sigma-b,
\]

write the transverse component of $n$ in that basis with azimuth $\phi$. Its squared transverse magnitude is

\[
|n_\perp|^2=\frac{V(b)}{R^2},
\qquad
V(b)=R^2-(1+\sigma-b)^2.
\tag{3}
\]

Where $V(b)>0$, the exact azimuth equation is

\[
\boxed{
\dot\phi
=\frac{R[\sigma-b(1+\sigma/E)]}{V(b)}.
}
\tag{4}
\]

Indeed $\dot\phi=\widehat S\cdot(n\times\dot n)/|n_\perp|^2$, while $\dot n=n\times m/a$ and $S\cdot m=a+b-1$. The numerator before simplification is $(a-1)(1+\sigma-b)-(a+b-1)=\sigma(a-1)-E$. Division by $a=E/b$ gives (4).

Put

\[
\lambda_\pm=1+\sigma\pm R,
\qquad
c_\pm=\frac{\sigma-(1+\sigma/E)\lambda_\pm}{2}.
\]

Then

\[
\boxed{
V(b)=(\lambda_+-b)(b-\lambda_-),
\qquad
\dot\phi=\frac{c_+}{\lambda_+-b}
+\frac{c_-}{b-\lambda_-}.
}
\tag{5}
\]

The azimuth is a coordinate and fails when a spin lies on the total-spin axis. In the regular regime $\lambda_-<A<B<\lambda_+$, neither denominator in (5) vanishes on the orbit.

## Exact Floquet angle

Let $\Pi(\nu,k)=\int_0^{\pi/2}(1-\nu\sin^2\theta)^{-1}(1-k^2\sin^2\theta)^{-1/2}\,d\theta$. The same substitution $b=B(1-k^2\sin^2\theta)$ used for the period gives

\[
\boxed{
\begin{aligned}
\Delta\phi
=2\sqrt{\frac{2E}{B}}\bigg[&
\frac{c_+}{\lambda_+-B}\,
\Pi\!\left(-\frac{B-A}{\lambda_+-B},k\right)\\
&+\frac{c_-}{B-\lambda_-}\,
\Pi\!\left(\frac{B-A}{B-\lambda_-},k\right)
\bigg].
\end{aligned}
}
\tag{6}
\]

This is a real winding angle, before reduction modulo $2\pi$. After one shape period, the full triple is related to its starting triple by the rotation $\mathcal R_S(\Delta\phi)$ about $S$. The shape invariants and orientation sign return, and the azimuth of $n$ fixes this rotation. In particular

\[
n(t+T)=\mathcal R_S(\Delta\phi)n(t).
\tag{7}
\]

## Uniform logarithmic winding away from coordinate degeneracy

Take $\sigma=\kappa\sqrt E$, with $\kappa$ in a fixed compact subset of

\[
(-2,2)\setminus\{0,-\sqrt2,\sqrt2\}.
\tag{8}
\]

As $E\downarrow0$, set $h_0=2-\kappa^2/2$. Uniformly on this set,

\[
B=h_0+O(\sqrt E),\qquad
\lambda_+-B=\frac{\kappa^2}{2}+O(\sqrt E),
\]

\[
A-\lambda_-
=E\frac{(1-\kappa^2/2)^2}{h_0}+O(E^{3/2}).
\tag{9}
\]

Thus (5) has uniform positive gaps after the lower gap is measured in units of $E$. The excluded values in (8) concern this chosen azimuth chart; no dynamical singularity is inferred solely from their exclusion.

Write $L=\log(4B/\sqrt E)$. The phase can be estimated directly, without asymptotic expansions of $\Pi$. Decompose

\[
\dot\phi
=\frac{c_+}{\lambda_+}
+\frac{c_+b}{\lambda_+(\lambda_+-b)}
+\frac{c_-}{b-\lambda_-}.
\tag{10}
\]

Here $c_+/\lambda_+=-\sigma/(2E)-1/2+O(\sqrt E)$, $|c_+|\leq CE^{-1/2}$, and $|c_-|\leq C\sqrt E$. The exact mean formula gives

\[
\int_0^Tb(t)\,dt
=2\sqrt{2EB}\,\mathrm E(k)\leq C\sqrt E,
\qquad
\int_0^T\frac{dt}{b(t)}
=E^{-1}\int_0^Ta(t)\,dt\leq CE^{-1/2}.
\tag{11}
\]

Equations (9)–(11) bound the last two integrated terms in (10) by an absolute constant depending only on the compact set in (8). Using the period asymptotic therefore proves

\[
\boxed{
\Delta\phi
=-\kappa\sqrt{\frac2B}\,
\log\frac{4B}{\sqrt E}+O(1).
}
\tag{12}
\]

The scalar shape period tends to zero, while this unreduced rotation angle winds logarithmically. A bound on the shape period alone therefore does not control the transverse vector averaging.

## Exact one-period resolvent

For $z>0$, retain the actual vector impulse

\[
I_z=\int_0^T e^{-zt}n(t)\,dt.
\]

Splitting the infinite Laplace integral into periods and using (7) gives the exact formula

\[
\boxed{
Q_zn=z\bigl[I-e^{-zT}\mathcal R_S(\Delta\phi)\bigr]^{-1}I_z.
}
\tag{13}
\]

The inverse exists for every $z>0$. On the transverse plane its singular values equal

\[
d_z=\left|1-e^{-zT+i\Delta\phi}\right|
=\sqrt{(1-e^{-zT})^2+4e^{-zT}\sin^2(\Delta\phi/2)}.
\tag{14}
\]

Equation (13) retains the phase-sensitive impulse. Replacing it by an unrelated scalar mean or renewed random phase would change the resolvent.

There is a useful actual upper bound on its size. From (3), $V(b)\leq2(1+\sigma)b$, so $|n_\perp|\leq C\sqrt b$ in the small-$E$ regime above. The reduced measure gives the exact integral

\[
\boxed{
\int_0^T\sqrt{b(t)}\,dt=\pi\sqrt{2E}.
}
\tag{15}
\]

Indeed in the full-period integral from (5) of the elliptic-orbit note, the factor $\sqrt b$ cancels its $\sqrt b$ denominator, leaving twice $\sqrt{E/2}\int_A^B[(B-b)(b-A)]^{-1/2}\,db$.

Consequently (13) proves

\[
\boxed{
|(Q_zn)_\perp|\leq\frac{Cz\sqrt E}{d_z}.
}
\tag{16}
\]

For $zT\leq1$, this implies

\[
|(Q_zn)_\perp|
\leq C\min\left\{\frac1L,
\frac{z\sqrt E}{|\sin(\Delta\phi/2)|}\right\},
\tag{17}
\]

where the second bound is omitted at a zero sine. This is an upper estimate; it neither asserts a nonzero impulse at resonance nor rules out its cancellation there.

## Time-odd response

Let $Q_z^\pm n=z\int_0^\infty e^{-zt}n(\pm t)\,dt$, and define $Q_z^{\mathrm{odd}}=(Q_z^+-Q_z^-)/2$. The backward period has rotation angle $-\Delta\phi$ and the same bound (15). Hence

\[
\boxed{
|(Q_z^{\mathrm{odd}}n)_\perp|
\leq\frac{Cz\sqrt E}{d_z}.
}
\tag{18}
\]

The longitudinal component has a stronger bound without a phase restriction. Since $b\geq0$, a primitive of $b-\overline b$ has size at most $2T\overline b$, rather than the coarser $2T\|b\|_\infty$. Equation (11) and Laplace integration by parts give

\[
|Q_z^\pm b-\overline b|\leq2zT\overline b\leq Cz\sqrt E.
\]

The orbit mean cancels in the odd part, and $S\cdot n=1+\sigma-b$ therefore yields

\[
\boxed{
|(Q_z^{\mathrm{odd}}n)_\parallel|\leq Cz\sqrt E.
}
\tag{19}
\]

This also sharpens the scalar remainder in the earlier orbit note to $O(E+z\sqrt E)$. If $|\sin(\Delta\phi/2)|\geq\delta>0$ and $zT\leq1$, equations (18)–(19) prove the actual vector bound $|Q_z^{\mathrm{odd}}n|\leq C_\delta z\sqrt E$.

The remaining current-sector issue is concentrated in the full phase-sensitive transverse impulse and its resonance region. Formula (12) displays winding but does not estimate a phase-conditioned source, a conditional average over the third spin, or cancellation of the impulse at resonant parameters. Those estimates are still required before inferring angular regularity or a current-packet response bound.
