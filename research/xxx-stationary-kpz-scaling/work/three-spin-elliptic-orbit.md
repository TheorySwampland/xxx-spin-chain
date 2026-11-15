# Exact three-spin orbit and its logarithmic Abel contact

Date: 2026-11-15. Status: exact open-chain reduction and uniform singular-orbit estimate, not independently reviewed. No numerical computation was performed.

The open three-spin Ishimori chain has an explicit elliptic equation for either bond gap. When one bond approaches the antipodal set while the reduced shape parameter stays nondegenerate, the shape period tends to zero as $\sqrt E\log(1/E)$, but its mean gap decays only as $1/\log(1/E)$. The normalized Abel response of the spin component parallel to the conserved total spin retains that logarithmic mean, with a uniformly smaller error. This is a genuinely interacting two-bond calculation; it does not evaluate the full infinite-chain resolvent.

## Conserved quantity and reduced equation

Let $n,m,p\in S^2$, and put

\[
a=1+n\cdot m,\qquad b=1+m\cdot p,
\qquad c=1+n\cdot p.
\]

Consider the open-chain equations with the same sign as [the pair calculation](pair-resolvent-smoothing.md):

\[
\dot n=\frac{n\times m}{a},\qquad
\dot m=\frac{m\times n}{a}+\frac{m\times p}{b},\qquad
\dot p=\frac{p\times m}{b}.
\tag{1}
\]

The total spin $S=n+m+p$ and the gap product $E=ab$ are conserved. Define

\[
s=a+b+c=\frac{|S|^2+3}{2},\qquad
\sigma=s-2,\qquad
\tau=n\cdot(m\times p).
\]

Direct differentiation gives

\[
\dot a=\frac\tau b,\qquad
\dot b=-\frac\tau a,
\qquad
\dot c=\tau\left(\frac1a-\frac1b\right).
\tag{2}
\]

The Gram determinant of the three unit vectors gives

\[
\boxed{
\tau^2=2abc-(a+b+c)^2+4(a+b+c)-4
=2Ec-\sigma^2.
}
\tag{3}
\]

For $E>0$, both gaps remain at least $E/2$, because each is at most two. Thus each such trajectory exists for all times under a smooth vector field. The zero-gap set has product-sphere measure zero. The Hamiltonian vector field preserves product-sphere measure on this full-measure region.

Set

\[
h=s-\frac{\sigma^2}{2E},\qquad
A=\frac{h-\sqrt{h^2-4E}}2,\qquad
B=\frac{h+\sqrt{h^2-4E}}2.
\tag{4}
\]

On a nonconstant shape orbit, $h>2\sqrt E$, $0<A<B$, and $AB=E$. Equations (2)–(3) imply

\[
\boxed{
\dot a^2=\frac2E\,a(B-a)(a-A),\qquad
A\leq a\leq B,\qquad b=E/a.
}
\tag{5}
\]

The turning points correspond to $\tau=0$; traversing from $A$ to $B$ and back gives one complete scalar shape period. An equivalent coordinate is $r=\tfrac12\log(a/b)$, for which

\[
\ddot r=-2E^{-1/2}\sinh r.
\tag{6}
\]

The full spin configuration may additionally precess about $S$. This does not affect $a,b,c$ or the scalar response used below.

## Exact period and mean

Define the elliptic modulus by

\[
k^2=1-\frac AB,
\qquad
k'=\sqrt{1-k^2}=\frac{\sqrt E}{B},
\]

and use the integral definitions

\[
K(k)=\int_0^{\pi/2}\frac{d\theta}{\sqrt{1-k^2\sin^2\theta}},
\qquad
\mathrm E(k)=\int_0^{\pi/2}\sqrt{1-k^2\sin^2\theta}\,d\theta.
\]

The substitution $a=B(1-k^2\sin^2\theta)$ in (5) gives the shape period

\[
\boxed{T(E,s)=2\sqrt{\frac{2E}{B}}\,K(k).}
\tag{7}
\]

The same substitution gives its mean gap:

\[
\boxed{
\overline a=\overline b
=B\frac{\mathrm E(k)}{K(k)}.
}
\tag{8}
\]

To see the equality of the two means, either substitute $a\mapsto E/a$ in the time integral or use the reflection $r\mapsto-r$ of (6). The period and the mean are independent of the starting phase.

## Uniform small-gap asymptotic

Fix $0<h_0<h_1<\infty$, and restrict to actual three-spin configurations with $h\in[h_0,h_1]$. For sufficiently small $E$, the roots in (4) obey $B=h+O(E)$ and $A=E/B$, uniformly in this region. Let

\[
L=\log\frac{4B}{\sqrt E}.
\]

The convergent expansions of [DLMF 19.12.1–19.12.2](https://dlmf.nist.gov/19.12) give

\[
K(k)=L+O(E L),\qquad
\mathrm E(k)=1+O(E L),
\tag{9}
\]

because $k'^2=E/B^2$ and $B$ stays in a fixed compact subset of $(0,\infty)$. Inserting (9) in (7)–(8) yields

\[
\boxed{
T=2\sqrt{\frac{2E}{B}}\,[L+O(E L)],
\qquad
\overline b=\frac B L+O(E).
}
\tag{10}
\]

In particular the period tends to zero while the mean retains a logarithmic correction. The estimate excludes the separate degenerate shape regime $h\to0$; no uniformity there is asserted.

## Actual Abel response

For $z>0$, let $Q_zF=z\int_0^\infty e^{-zt}F(t)\,dt$ along the actual orbit. Any bounded $T$-periodic function $F$ satisfies

\[
\boxed{|Q_zF-\overline F|\leq 2zT\|F\|_\infty.}
\tag{11}
\]

Indeed the primitive $W(t)=\int_0^t[F(v)-\overline F]\,dv$ is periodic and bounded by $2T\|F\|_\infty$. Integration by parts gives $Q_z(F-\overline F)=z^2\int_0^\infty e^{-zt}W(t)\,dt$, proving (11). This estimate is uniform in the starting phase and needs no renewal or phase-mixing assumption.

Since $S$ is conserved and

\[
S\cdot n=a+c-1=1+\sigma-b,
\]

the relevant periodic observable is nonnegative. Its centered primitive has the sharper bound $2T\overline b$, because $\int_0^T|b-\overline b|\,dt\leq2T\overline b$. The exact period and mean give

\[
\boxed{
T\overline b=2\sqrt{2EB}\,\mathrm E(k),
\qquad
|Q_zb-\overline b|\leq2zT\overline b\leq Cz\sqrt E.
}
\tag{11a}
\]

This estimate is again uniform in the starting phase. Equations (8), (10), and (11a) now prove

\[
\boxed{
S\cdot Q_zn
=1+\sigma-B\frac{\mathrm E(k)}{K(k)}+O(z\sqrt E)
=1+\sigma-\frac B L+O(E+z\sqrt E).
}
\tag{12}
\]

The constants are uniform for $h\in[h_0,h_1]$, all starting phases, and bounded positive $z$. At every fixed $z>0$, the last error is smaller than every fixed inverse power of $\log(1/E)$ as $E\downarrow0$. Thus averaging in time does not remove the mean's logarithmic dependence on the singular initial gap.

Formula (12) is about the actual normalized resolvent, not only an infinite-time orbit projection. It supplies a direct local test for proposed angular regularity estimates of an interacting resolvent. Converting this logarithmic dependence into a Sobolev statement requires specifying transverse coordinates near the antipodal pair; the invariant coordinates alone are not a regular coordinate system there.
