# Residual feedback in the actual open three-spin chain

Date: 2026-11-15. Status: exact finite-chain identity, positive response bound, and small-frequency feedback asymptotic; not independently reviewed. No numerical computation was performed.

For the actual logarithmic Hamiltonian on three iid spins, the sum of the two neighboring bilocal areas has a nonzero singular residual. The residual is the derivative of the omitted outer-spin area. Completing that pair gives an explicit generator-domain correction whose spin contact survives low-frequency averaging. The residual feedback is $-(2/9)z^2+o(z^2)$, and its positive full-flow response is $(2/9)z+o(z)$, after [evaluation of the invariant area](three-spin-invariant-area.md). This is a finite-chain dynamical calculation retaining both interacting bonds, rather than an abstract spectral countermodel.

The completion uses the open ends of the three-spin chain. It does not establish the corresponding critical feedback estimate for a spatial packet in the infinite chain.

## Hamiltonian and source geometry

Let $a,b,c$ be independent uniform unit vectors. Use the open Hamiltonian

\[
H=-\log\frac{1+a\cdot b}{2}-\log\frac{1+b\cdot c}{2}.
\tag{1}
\]

With the unit-clock convention of the selected Ishimori chain, its actual generator is

\[
Aa=g,\qquad Ab=h-g,\qquad Ac=-h,
\qquad
g=\frac{a\times b}{1+a\cdot b},\quad
h=\frac{b\times c}{1+b\cdot c}.
\tag{2}
\]

The product sphere measure is invariant by Hamiltonian Liouville invariance. Both terms of (1) are nonnegative and their sum is conserved, so neither denominator reaches zero on any orbit with finite initial energy. Thus almost every finite-chain trajectory is globally smooth. The associated Koopman group is unitary. Write $A$ also for its skew-adjoint $L^2$ generator and use $\langle X,Y\rangle=\mathbb E[X\cdot Y]/3$.

Define the neighboring-pair source, the omitted outer pair, the completed area, and the spin difference by

\[
F=a\times b+b\times c,\qquad
V=a\times c,\qquad
Y=F+V,\qquad s=c-a.
\tag{3}
\]

The exact pair identity $g\times(a+b)=b-a$, and its counterpart for $h$, give

\[
A(a\times b)=b-a+a\times h,
\qquad
A(b\times c)=c-b-g\times c,
\]

\[
AV=g\times c-a\times h.
\]

Consequently

\[
\boxed{AY=s,\qquad AF=s+r,\qquad r=-AV=a\times h-g\times c.}
\tag{4}
\]

The residual is generally nonzero. It belongs to every $L^p$ for $p<2$, while its second moment diverges. For example, localize $b,c$ to a region where their bond denominator stays bounded below and $c$ is transverse to the nearly antiparallel $a,b$ pair. The $g\times c$ term then has its logarithmically divergent second moment, while $a\times h$ stays bounded. Thus $F,V$ are not being placed in $D_{L^2}(A)$ separately. Their sum $Y$ is in that domain because its actual derivative $s$ is bounded.

Fresh-spin centering proves

\[
\langle r,s\rangle=0,
\qquad
\langle AF,s\rangle=\|s\|_2^2=\frac23.
\tag{5}
\]

The first pairing is well defined in dual $L^p$ spaces. Pair orthogonality also gives

\[
\|F\|_2^2=\frac49,\qquad
\|V\|_2^2=\frac29,\qquad
\|Y\|_2^2=\frac23,\qquad
\langle V,Y\rangle=\frac29.
\tag{6}
\]

## Actual averaged residual and positive response

Put

\[
q_z=z^2(z^2-A^2)^{-1}
=\frac z2\int_{\mathbb R}e^{-z|t|}G_A(t)\,dt,
\qquad z>0.
\tag{7}
\]

The symmetric Abel average of the actual $L^p$ residual agrees with

\[
\boxed{q_zr=-Aq_zV\in L^2.}
\tag{8}
\]

This follows by integrating the actual $L^p$ derivative of $G_A(t)V$ against the exponential weight; alternatively it follows by first smoothing $V$ spectrally and then taking the consistent $L^p$ and $L^2$ limits. No uncut $L^2$ norm of $r$ is used.

The one-sided average $Q_z=z(z-A)^{-1}$ likewise satisfies $Q_zr=-Q_zAV\in L^2$. Its positive full-flow response, defined by this regularization, is

\[
\boxed{
\mathcal M_r(z):=z^{-1}\|Q_zr\|_2^2
=z\bigl[\|V\|_2^2-\langle V,q_zV\rangle\bigr]
\leq\frac29z.}
\tag{9}
\]

Equation (9) is an exact finite-chain spectral identity. For the bounded spectral truncations of $r$ it is the ordinary real resolvent quadratic form, and their positive limits give the displayed definition for the singular residual.

The mixed feedback into the actual spin difference is

\[
b(z)=\langle q_zr,s\rangle=-\langle Aq_zV,AY\rangle.
\tag{10}
\]

Since $\|Aq_z\|\leq z/2$, (6) gives the explicit all-frequency bound

\[
\boxed{|b(z)|\leq\frac{z}{3\sqrt3}.}
\tag{11}
\]

Using $(-A^2)q_z=z^2(I-q_z)$ supplies a sharper identity:

\[
\boxed{
b(z)=-z^2\left[\frac29-\langle V,q_zY\rangle\right].}
\tag{12}
\]

In particular $|b(z)|\leq z^2[2/9+2/(3\sqrt3)]$. This second bound retains the derivative relation for both the residual and the spin detector; it is stronger than (11) at sufficiently small $z$.

## The sign and coefficient at small frequency

Let $J=a+b+c$, which is conserved, and let $P$ be the orthogonal projection onto the actual temporal invariant subspace. The vector identity

\[
J\times s=Y+V
\]

and (4) give the exact bounded-domain relation

\[
\boxed{A(J\times Y)=Y+V.}
\tag{13}
\]

All quantities on the right are bounded. Therefore $P(Y+V)=0$, so

\[
PV=-PY,\qquad
\langle V,PY\rangle=-\|PY\|_2^2,
\qquad 0\leq\|PY\|_2^2\leq\|V\|_2^2=\frac29.
\tag{14}
\]

Strong spectral convergence $q_z\to P$ as $z\downarrow0$ now evaluates (12):

\[
\boxed{
\lim_{z\downarrow0}\frac{b(z)}{z^2}
=-\left(\frac29+\|PY\|_2^2\right),
\qquad
\frac29\leq\frac29+\|PY\|_2^2\leq\frac49.}
\tag{15}
\]

Thus the interacting three-spin residual does feed back negatively at low frequency. The coefficient is bounded away from zero, and the feedback is too small to cancel the fixed contact $2/3$. These identities alone do not evaluate the invariant norm in (15).

The same projection gives

\[
\lim_{z\downarrow0}\frac{\mathcal M_r(z)}z
=\frac29-\|PY\|_2^2.
\tag{16}
\]

The signs and coefficients in (15)–(16) arise from the actual source geometry and conserved total spin.

The subsequent [invariant-area theorem](three-spin-invariant-area.md) proves $PY=PV=0$. Its physical monodromy is analytic and nonconstant on the connected regular invariant domain, so identity resonance has iid measure zero. The longitudinal area is a derivative of a periodic bond-gap logarithm; transverse period impulses cancel geometrically on every nonresonant orbit. Bounded convergence then identifies the full invariant projections. Consequently (15)–(16) sharpen to

\[
\boxed{b(z)=-\frac29z^2+o(z^2),\qquad
\mathcal M_r(z)=\frac29z+o(z).}
\tag{16a}
\]

No claim that the entire invariant algebra is trivial is used.

## A domain correction that retains contact

The finite-chain version of the residual correction has a particularly simple exact form:

\[
\boxed{H_z=F+(I-q_z)V=Y-q_zV.}
\tag{17}
\]

It is in $D_{L^2}(A)$ because $Y$ and $q_zV$ are. It remains even under spin inversion. Its derivative and contact are

\[
AH_z=s-Aq_zV=s+q_zr,
\]

\[
\boxed{
\langle AH_z,s\rangle=\frac23+b(z)
\longrightarrow\frac23.}
\tag{18}
\]

In particular, (11) makes this contact strictly positive for every $0<z<2\sqrt3$. The source and force obey

\[
\|H_z\|_2\leq\sqrt{\frac23}+\sqrt{\frac29},
\qquad
\|AH_z\|_2\leq\sqrt{\frac23}+\frac z2\sqrt{\frac29}.
\tag{19}
\]

The correction fills in the outer-spin pair at low temporal frequencies while removing only its symmetric average. Its cancellation of the singular force is exact, and its retained contact follows from the actual feedback estimate, rather than from static orthogonality alone.

This calculation identifies a controlled finite-chain mechanism. It does not have a growing spatial wavelength or a thermodynamic limit. On a long open interval the corresponding complete Yangian area contains quadratically many pairs, and normalizing it to bounded norm changes the relative endpoint contact. For the infinite-chain smooth packet, the [bilocal capacity bound](bilocal-force-capacity.md) prevents simply transplanting a static completion with bounded norm and nonzero cubic contact. Establishing a uniformly bounded residual primitive, or controlling the mixed critical feedback without such a primitive, remains the full-chain question.
