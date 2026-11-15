# Conditional three-spin current response across Floquet resonance

Date: 2026-11-15. Status: analytic phase-derivative and conditional-response estimate on a fixed regular invariant region, not independently reviewed. No numerical computation was performed.

The actual time-odd three-spin resolvent can be averaged through its Floquet resonances without replacing its vector impulse by an independent mark. On a fixed regular invariant region, the conditional third-spin average lies exactly in the two-spin current direction and has coefficient at most $Cz\log[2/(z\sqrt a\log(1/\sqrt a))]$ as the first bond gap $a$ closes. A corresponding positive conditional second moment is $O(z\sqrt a/\log(1/\sqrt a))$. The omitted invariant regions and angular derivatives of the averaged coefficient remain uncontrolled.

## Phase derivative with a retained remainder

Use the variables and exact reconstruction from [the Floquet-resolvent calculation](three-spin-floquet-resolvent.md). In particular

\[
E=ab,\qquad \sigma=\kappa\sqrt E,\qquad
h=2+\kappa\sqrt E-\kappa^2/2,
\qquad A+B=h,\quad AB=E.
\]

Fix a compact interval $J$ contained in one component of

\[
(-2,2)\setminus\{0,-\sqrt2,\sqrt2\}.
\tag{1}
\]

All derivatives in the next estimate are taken in $\kappa$ at fixed $E$. Let $\ell_E=\log(1/\sqrt E)$ and

\[
F(\kappa)=\frac{2\kappa}{\sqrt{4-\kappa^2}}.
\]

Then the exact unreduced phase satisfies

\[
\boxed{
\Delta\phi(E,\kappa)=-F(\kappa)\ell_E+R(E,\kappa),
\qquad
\sup_{\kappa\in J}(|R|+|\partial_\kappa R|)\leq C_J.
}
\tag{2}
\]

Here is a proof of the derivative control, which does not follow from a scalar $O(1)$ remainder alone. In the notation of the earlier note, split the azimuth integral as

\[
\Delta\phi
=\frac{c_+}{\lambda_+}T
+\frac{c_+}{\lambda_+}
\int_0^T\frac{b(t)}{\lambda_+-b(t)}\,dt
+c_-\int_0^T\frac{dt}{b(t)-\lambda_-}.
\tag{3}
\]

Set $b(\theta)=B\cos^2\theta+A\sin^2\theta$. The two remaining integrals have the representations

\[
\int_0^T\frac{b(t)}{\lambda_+-b(t)}\,dt
=2\sqrt{2E}\int_0^{\pi/2}
\frac{\sqrt{b(\theta)}}{\lambda_+-b(\theta)}\,d\theta,
\tag{4}
\]

\[
\int_0^T\frac{dt}{b(t)-\lambda_-}
=\frac{2\sqrt2}{\sqrt E}\int_0^{\pi/2}
\frac{\sqrt{a(\theta)}}{1-(\lambda_-/E)a(\theta)}\,d\theta,
\tag{5}
\]

where $a(\theta)=B\cos^2\theta+A\sin^2\theta$ in the second formula. Equation (5) uses $a=E/b$ and the symmetry of the shape-period measure.

On $J$, $B$ and its first $\kappa$ derivative are bounded, $B$ is bounded below, $A=E/B$, and $|\partial_\kappa b(\theta)|\leq C_Jb(\theta)$. The denominators in (4) and (5) have fixed positive lower bounds. For (5), this follows from

\[
1-(\lambda_-/E)B
\longrightarrow (1-\kappa^2/2)^2,
\]

uniformly on $J$. The functions $\lambda_-/E$ and their first $\kappa$ derivatives are bounded. Consequently the integrals in (4) divided by $\sqrt E$, and those in (5) multiplied by $\sqrt E$, are uniformly $C^1$ in $\kappa$. The coefficients $c_+\sqrt E$ and $c_-/\sqrt E$ are also uniformly $C^1$. Thus both remainder terms in (3) are bounded in $C^1(J)$.

Finally

\[
\frac{c_+}{\lambda_+}
=-\frac\kappa{2\sqrt E}-\frac12+O_{C^1}(\sqrt E),
\qquad
T=2\sqrt{\frac{2E}{B}}
\left[\log\frac{4B}{\sqrt E}+O_{C^1}(E\ell_E)\right].
\]

The differentiated elliptic expansion is justified by the convergent series already used in the orbit note, with $k'=\sqrt E/B$ and $\partial_\kappa k'=O(k')$. Since $B=2-\kappa^2/2+O_{C^1}(\sqrt E)$, this proves (2).

In particular

\[
F'(\kappa)=\frac8{(4-\kappa^2)^{3/2}}>0,
\qquad
c_J\ell_E\leq|\partial_\kappa\Delta\phi|
\leq C_J\ell_E
\tag{6}
\]

for all sufficiently small $E$. The phase is strictly monotone on $J$ and traverses $O_J(\ell_E)$ periods there.

## Average the actual resonant bound

Let $K_zn=(Q_z^+n-Q_z^-n)/2$ denote the actual time-odd normalized Abel response. The retained one-period vector impulse gives

\[
|(K_zn)_\perp|
\leq\frac{C_Jz\sqrt E}
{\sqrt{(z\sqrt E\ell_E)^2+\sin^2(\Delta\phi/2)}},
\qquad
|(K_zn)_\parallel|\leq C_Jz\sqrt E,
\tag{7}
\]

for $0<z\leq1$ and small $E$. This is the bound for the actual impulse proved in the Floquet note. It does not discard its dependence on initial data or phase.

Put $\lambda=z\sqrt E\ell_E$. For $0<\lambda\leq1/2$, direct integration over one angle period gives

\[
\int_0^{2\pi}\frac{d\varphi}
{\sqrt{\lambda^2+\sin^2(\varphi/2)}}
\leq C\log\frac2\lambda,
\qquad
\int_0^{2\pi}\frac{d\varphi}
{\lambda^2+\sin^2(\varphi/2)}\leq\frac C\lambda.
\tag{8}
\]

Using (6) to change variables from $\kappa$ to the unreduced phase, the $O(\ell_E)$ traversed periods cancel the $\ell_E^{-1}$ Jacobian. Therefore (7) implies

\[
\boxed{
\int_J|K_zn|\,d\kappa
\leq C_Jz\sqrt E\log\frac2{z\sqrt E\ell_E},
\qquad
\int_J|K_zn|^2\,d\kappa
\leq C_J\frac{z\sqrt E}{\ell_E}.
}
\tag{9}
\]

The estimates hold uniformly in the remaining orientation and initial shape phase, because (7) does. A bounded measurable weight can be inserted on the left. No derivative bound or factorization of the vector impulse is used.

## Actual conditional third-spin measure

Fix $n,m$ with $a=1+n\cdot m>0$ small. In an orthonormal frame with polar axis $m$, write

\[
n=(a-1)m+\sqrt{a(2-a)}e_1,
\]

\[
p=(b-1)m+\sqrt{b(2-b)}
(\cos\theta\,e_1+\sin\theta\,e_2).
\]

Uniform sphere measure on $p$ is $db\,d\theta/(4\pi)$, with $0<b<2$. The invariant relation is exactly

\[
\boxed{
E=ab,
\qquad
\kappa=\sqrt E+\sqrt{(2-a)(2-b)}\cos\theta.
}
\tag{10}
\]

Let $0\leq w_a(b,\kappa)\leq1$ be an invariant cutoff supported where $b$ lies in a fixed compact interval in $(0,2)$, $\kappa\in J$, and

\[
(2-a)(2-b)-(\kappa-\sqrt{ab})^2\geq\delta^2
\tag{11}
\]

for some fixed $\delta>0$. The last condition excludes the two polar turning points of the conditional azimuth. On each branch, its Jacobian is

\[
\left|\frac{d\theta}{d\kappa}\right|
=\frac1{\sqrt{(2-a)(2-b)-(\kappa-\sqrt{ab})^2}}
\leq\delta^{-1}.
\]

The two branches need not have the same vector impulse; the uniform pointwise estimate (7) controls both separately. Since $E=ab$ is uniformly comparable to $a$ on this support, (9) gives the actual conditional bounds, with $\ell_a=\log(1/\sqrt a)$,

\[
\boxed{
\mathbb E_p[w_a|K_zn|]
\leq Cz\sqrt a\log\frac2{z\sqrt a\ell_a},
\qquad
\mathbb E_p[w_a|K_zn|^2]
\leq C\frac{z\sqrt a}{\ell_a}.
}
\tag{12}
\]

The constants depend on the fixed support margins, but not on $a,z$, the fixed pair orientation, or the initial phase.

## Current direction and remaining restriction

The vector

\[
F_{w,z}(n,m)=\mathbb E_p[w_a(b,\kappa)K_zn]
\]

is covariant under simultaneous rotations. It is even under simultaneous spin reversal: the spin reversal exchanges the forward and backward flows, while the bare spin is odd, so $K_zn$ is even. The cutoff depends only on spin-even scalar invariants. Every rotation-covariant vector function of two noncollinear unit spins is a linear combination of $n$, $m$, and $n\times m$, with coefficients depending on their dot product; even parity eliminates the first two terms. Hence

\[
\boxed{
F_{w,z}(n,m)=C_{w,z}(a)(n\times m),
\qquad
|C_{w,z}(a)|
\leq Cz\log\frac2{z\sqrt a\ell_a}.
}
\tag{13}
\]

The bound uses $|n\times m|=\sqrt{a(2-a)}$. Thus the retained conditional response on this invariant region is already in the current-harmonic direction. Resonance averaging bounds the actual source mark; it does not impose a renewed phase.

Equations (12)–(13) cover the fixed regular cutoff only. They do not yet control the conditional measure near $b=0,2$, the azimuth-pole coincidences, the conditional polar turning points, or the boundary $|\kappa|=2$. They also give no derivative estimate for $C_{w,z}(a)$. Removing these restrictions and estimating the resulting current harmonic tail remain necessary before applying the negative-Sobolev packet source comparison to a full detector.
