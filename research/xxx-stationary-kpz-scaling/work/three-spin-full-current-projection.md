# Full conditional control of the three-spin time-odd response

Date: 2026-11-15. Status: analytic unmasked conditional estimate for the actual three-spin resolvent, not independently reviewed. No numerical computation was performed.

The regular resonance estimate extends to a qualitative statement for the complete conditional third-spin average, with no omitted invariant region. If the initial pair gap is $a=1+n\cdot m\downarrow0$, then the actual time-odd resolvent satisfies

\[
\boxed{
\lim_{a\downarrow0}\log^2(1/a)
\sup_{0<z\leq1}\mathbb E_p|K_zn|^2=0,
\qquad
K_z=\frac{z(z-\mathcal A)^{-1}-z(z+\mathcal A)^{-1}}2.
}
\tag{1}
\]

Here $p$ is the actual third initial spin, averaged with its uniform sphere law, and $n,m$ are fixed. Global rotation invariance makes the left side depend only on $a$. All Floquet resonances and all coordinate-degenerate invariant regions are retained. This proves that the inverse-logarithmic scale of the generic resolvent cusp disappears in this conditional time-odd sector. The result has no quantified rate beyond little-$o$ and supplies no derivative estimate for the radial current coefficient.

## Uniform bound before averaging

Use the exact three-spin invariants and turning points from [the elliptic orbit calculation](three-spin-elliptic-orbit.md):

\[
b=1+m\cdot p,\qquad E=ab,\qquad
A\leq a,b\leq B,\qquad AB=E,
\]

\[
T=2\sqrt{2A}\,\mathbf K(k),\qquad
k'^2=A/B.
\tag{2}
\]

The bold $\mathbf K$ denotes the complete elliptic integral and is distinct from the resolvent $K_z$. The limiting turning-point cases are interpreted by continuity; they form a null set in the conditional measure and do not change any estimate below.

For sufficiently small initial $a$, total spin stays uniformly away from zero for every $p$. In the antipodal chart of [the resolvent cusp calculation](three-spin-resolvent-cusp.md),

\[
\sigma=ab+x\cdot p_\top,
\qquad |x|^2=2a-a^2,
\]

so $|\sigma|\leq C\sqrt a$ and $|S|^2=1+2\sigma\geq1/2$. Since $A\leq a$ and $B\leq2$, the elementary elliptic bound

\[
\mathbf K(k)\leq C[1+\log(B/A)]
\]

gives

\[
\boxed{T\leq C\sqrt a\,[1+\log(1/a)].}
\tag{3}
\]

Indeed $\sqrt A[1+\log(2/A)]$ is increasing for all sufficiently small $A$, and $A\leq a$. Thus $zT\leq1$ eventually, uniformly in $p$ and $0<z\leq1$.

The retained-impulse proof of [the Floquet response bound](three-spin-floquet-resolvent.md) uses the exact identities

\[
\int_0^T\sqrt{b(t)}\,dt=\pi\sqrt{2E},
\qquad
T\overline b=2\sqrt{2EB}\,\mathbf E(k),
\tag{4}
\]

where $\mathbf E$ is the complete elliptic integral of the second kind. The geometry $|n_\perp|\leq C\sqrt b$ is uniform here because $|S|$ is bounded below. The Floquet denominator obeys $d_z\geq1-e^{-zT}\geq czT$. Consequently

\[
|(K_zn)_\perp|\leq C\frac{\sqrt E}{T}
\leq C\frac{\sqrt B}{\mathbf K(k)},
\qquad
|(K_zn)_\parallel|\leq Cz\sqrt{EB}\leq C\sqrt a.
\tag{5}
\]

These estimates depend only on the full-period rotation and impulse magnitude; they do not require a nonsingular azimuth coordinate or a nonresonant Floquet phase. The longitudinal estimate follows from positivity of $b$ and the centered periodic primitive, as in the cited note.

Now restrict only to $b\geq\sqrt a$. Since $B\geq b$ and $A=ab/B$,

\[
\frac BA=\frac{B^2}{ab}\geq\frac ba\geq a^{-1/2}.
\]

The corresponding lower elliptic bound gives $\mathbf K(k)\geq c\log(1/a)$. Thus

\[
\boxed{
|K_zn|\leq\frac{C}{\log(1/a)}
\quad\text{whenever }b\geq\sqrt a,
\quad0<z\leq1.
}
\tag{6}
\]

On the remaining region, $|K_zn|\leq1$ because both normalized Abel averages of a unit spin have magnitude at most one. The conditional variable $b$ is uniform on $[0,2]$, so

\[
\mathbb P_p\{b<\sqrt a\}=\frac{\sqrt a}{2}.
\tag{7}
\]

This is the only region where the uniform inverse-logarithmic bound is not used.

## Exhaust the neighboring gap

Use the conditional coordinates from [the resonance-average theorem](three-spin-resonance-average.md): $b$ is uniform on $[0,2]$, its azimuth $\theta$ is uniform and independent, and

\[
\kappa=\frac{\sigma}{\sqrt{ab}}
=\sqrt{ab}+\sqrt{(2-a)(2-b)}\cos\theta.
\tag{8}
\]

The [exact phase-pole cancellation](three-spin-phase-pole-cancellation.md) removes all azimuth and phase-coordinate exclusions. Choose $0\leq w_\delta(b)\leq1$ supported on $[\delta,2-\delta]$ and equal to one on $[2\delta,2-2\delta]$. Uniformity of $b$ gives

\[
\mathbb E_p(1-w_\delta)\leq2\delta.
\tag{9}
\]

The cutoff is used only in the proof and is removed from the conclusion. In particular there is no omitted Floquet resonance or coordinate-pole neighborhood inside its support.

For every fixed $\delta$, the actual squared-response bound after phase-pole cancellation is uniform for $0<z\leq1$:

\[
\boxed{
\mathbb E_p\left[w_\delta|K_zn|^2\right]
\leq C_\delta\frac{z\sqrt a}{\log(1/a)}.
}
\tag{10}
\]

In particular the right side multiplied by $\log^2(1/a)$ tends to zero uniformly in that frequency interval. It integrates the full phase-sensitive impulse upper bound through the actual resonance denominator and assumes no independent or renewed phase.

Split the full expectation into the masked part, the unmasked part with $b\geq\sqrt a$, and $b<\sqrt a$. Equations (6)–(10) give

\[
\begin{aligned}
\log^2(1/a)\sup_{0<z\leq1}\mathbb E_p|K_zn|^2
\leq{}&C_\delta\sqrt a\log(1/a)\\
&+C\mathbb E_p(1-w_\delta)
+\tfrac12\sqrt a\log^2(1/a).
\end{aligned}
\tag{11}
\]

The expectation in (11) is at most $2\delta$. First send $a\downarrow0$ at fixed $\delta$, then send $\delta\downarrow0$. This proves (1). No power law for how $C_\delta$ grows is needed or asserted.

## Consequence for the exact current projection

Rotational equivariance and even spin parity imply the exact conditional form

\[
\mathbb E_p[K_zn\mid n,m]
=\gamma_z(n\cdot m)(n\times m),
\tag{12}
\]

as detailed in [the axial current projection](current-axial-projection.md). Jensen's inequality and $|n\times m|^2=a(2-a)$ now imply

\[
\boxed{
\lim_{a\downarrow0}\sqrt a\log(1/a)
\sup_{0<z\leq1}|\gamma_z(-1+a)|=0.
}
\tag{13}
\]

This concerns the complete radial coefficient, with the third spin and all invariant regions integrated. It is weaker than the regular-mask bound $|\gamma_{z,w}|\leq C_wz\log[2/(z\sqrt a\log(1/a))]$. The constants controlling removal of the masks have not been quantified, so the sharper masked rate is not substituted for (13).

The exact quantum source defect pairs with two consecutive Legendre coefficients of $\gamma_z$. Neither an amplitude bound nor (13) determines those coefficients at a useful quantitative rate. The remaining problem is therefore a sharper treatment of the omitted invariant regions, or a direct estimate of the signed Legendre pairing that retains their phase-sensitive marks.

## A global conditional coordinate

There is an exact coordinate in which the conditional phase variable is an ordinary sphere height. Rotate the fixed pair so that $m=e_z$ and the transverse part of $n$ points along $e_x$. Write the third spin as

\[
p=(\sin\chi\cos\theta,\sin\chi\sin\theta,\cos\chi),
\qquad
u=(\cos(\chi/2),\sin(\chi/2)\cos\theta,\sin(\chi/2)\sin\theta).
\tag{14}
\]

The variable $u$ lies on the hemisphere $S^2\cap\{u_0\geq0\}$. Its boundary maps to the single excluded antipodal point $p=-m$; the map is a smooth bijection on the interior. The conditional measure and invariants become

\[
\boxed{
d\omega(p)=\frac{u_0}{\pi}\,d\Omega(u),\qquad
b=2u_0^2,\qquad
\kappa=2v_a\cdot u,\qquad
v_a=(\sqrt{a/2},\sqrt{1-a/2},0).
}
\tag{15}
\]

Here $d\Omega$ is the unnormalized area measure on the unit sphere. The measure identity follows from $\sin\chi\,d\chi=4\sin(\chi/2)\cos(\chi/2)d(\chi/2)$; its integral over the hemisphere is one. Equation (8) gives the height identity directly.

With azimuth $\psi$ about $v_a$ and a perpendicular axis chosen in the $(u_0,u_1)$ plane,

\[
\boxed{
u_0=\frac\kappa2\sqrt{\frac a2}
+\sqrt{1-\frac{\kappa^2}4}\sqrt{1-\frac a2}\cos\psi,
\qquad
d\omega(p)=\frac{u_0}{2\pi}\,d\kappa\,d\psi,
}
\tag{16}
\]

on the domain where $u_0>0$. In particular the conditional measure itself vanishes at $b=0$, and $b=2$ is an ordinary interior point of the hemisphere coordinates rather than a physical degeneracy.

The height $\kappa$ has only one critical point in the open hemisphere, namely $u=v_a$, where $\kappa=2$. In the original variables this is $p=n$, $b=a$, $E=a^2$, $\sigma=2a$, and $A=B=a$: the reduced shape is a relative equilibrium. Thus the endpoint excluded from a compact-$|\kappa|<2$ twist estimate has a concrete dynamical interpretation. Equations (15)–(16) provide a full conditional integral for any future retained-mark estimate; they do not by themselves control the phase derivative near that relative equilibrium.
