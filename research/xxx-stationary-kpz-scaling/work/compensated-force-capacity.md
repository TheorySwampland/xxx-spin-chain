# Exact capacity of the anchored complementary force

Date: 2026-11-01. Status: analytic positive force kernel and sharp continuum optimization, not independently reviewed. No numerical computation was performed.

The neighboring-anchor cancellation of the compensated source leaves an explicitly evaluable positive force in every fresh-spin spherical harmonic of degree at least three. Its continuum kernel can be optimized over the entire transported-source label span. At nonzero momentum, a source retaining unit physical-spin contact still has complementary-force energy at least a fixed positive multiple of \(p^2\). Label mixing can change this coefficient but cannot remove the order-\(\delta^2\) force on the critical length scale.

This is an instantaneous-force statement. A large or infinite second temporal moment does not exclude a tight low-frequency scaling limit. The result identifies a force that a temporal corrector or memory estimate must retain; it does not disprove the KPZ profile.

## Force after the spatial cancellation

Use \(W_j(\lambda,\zeta)\), \(\ell_{j+1,\lambda}\), and the anchored generator formula of [the compensated-current calculation](compensated-source-current.md). Put

\[
\rho_\lambda=1-\frac4{3(1+\lambda^2)},
\qquad
A_\lambda(k)=e^{ik}-\zeta\rho_\lambda,
\qquad B=1-\zeta.
\tag{1}
\]

At anchor \(j\), the full Fourier generator is

\[
A_\lambda(k)\ell_{j+1,\lambda}
+\kappa(1-\zeta)g_j
+\text{terms of degree at most two in }n_j.
\tag{2}
\]

Indeed the other terms in the exact anchor formula contain \(n_j\times V_{j+1}\), \(M_\lambda(n_j)K_{j+1}\), or \(\tau_j\). Their dependence on the fresh spin \(n_j\) has degree at most two. Thus (2) identifies the complete fresh-spin harmonic of every degree \(l\geq3\), rather than only the force from one neighboring source.

Let

\[
w_l=\frac{2l+1}{l(l+1)}.
\]

The [positive force calculation](compensated-source-force.md) gives

\[
\langle \ell_{\lambda}^{[l]},\ell_{\mu}^{[l']}\rangle
=\delta_{ll'}\kappa^2 w_l\mathcal K^-_{\lambda\mu},
\qquad
\langle g^{[l]},g^{[l']}\rangle=\delta_{ll'}w_l.
\tag{3}
\]

The cross term is also exact:

\[
\langle \ell_{\lambda}^{[l]},g^{[l']}\rangle
=-\delta_{ll'}\kappa w_l.
\tag{4}
\]

To see (4), use
\[
\ell_{j+1,\lambda}
=-\kappa\left[g_j+
\zeta\,D R_\lambda(n_{j+1})[g_j]V_{j+2}(\lambda)\right].
\]
The tail \(V_{j+2}\) is centered and independent of the two current spins. Its term therefore has zero pairing with \(g_j\), before and after taking a finite fresh-spin harmonic.

The inner products in (3)–(4) are vector inner products \(\mathbb E[X\cdot Y]\). Equivalently they are the inner products of axial observables multiplied by \(\sqrt3\).

## Complete positive Fourier kernel

It follows that the degree-\(l\) complementary-force Gram is \(\kappa^2w_l\) times

\[
\boxed{
\mathcal Q_{\lambda\mu}^{(\zeta)}(k)
=\overline{A_\lambda(k)-B}\,[A_\mu(k)-B]
+\overline{A_\lambda(k)}A_\mu(k)
[\mathcal K^-_{\lambda\mu}-1].
}
\tag{5}
\]

This is a positive kernel. The first term is rank one, and \(\mathcal K^--1\) is the Gram of the centered future-dependent part of \(\ell/\kappa\).

For an actual square-summable packet \(f_j\), replace \(A_\lambda(k)f_j\) in (2) by
\[
A_{\lambda,j}=f_{j+1}-\zeta\rho_\lambda f_j,
\qquad
B_j=(1-\zeta)f_j.
\]
Different anchors and different degrees are orthogonal. Hence the packet's degree-\(l\) energy is exactly the sum over \(j\) of the quadratic form in (5) with these replacements. Discrete Fourier transformation yields (5) integrated against \(|\widehat f(k)|^2dk/(2\pi)\). The Fourier expression is therefore a consequence of a genuine packet norm, not the norm of an unnormalized plane wave.

All these high-degree forces lie outside the closed span of every translated \(W(\mu)\). At its own fresh site each \(W\) has degree at most two; at other sites the reverse martingale conditioning gives orthogonality.

## Critical continuum force kernel

Set

\[
\lambda=\frac1{\delta u},\qquad
\mu=\frac1{\delta v},\qquad
\zeta=e^{-\nu\delta^2},\qquad
k=\delta^2p,\qquad
c_u=\frac43u^2.
\tag{6}
\]

The physical-spin source is included by continuity at \(u=0\). For fixed finite labels,

\[
\delta^{-2}A_\lambda(\delta^2p)\longrightarrow ip+\nu+c_u,
\qquad
\delta^{-2}[A_\lambda(\delta^2p)-B]\longrightarrow ip+c_u,
\]

\[
\mathcal K^-_{\lambda\mu}\longrightarrow
\Gamma_\nu(u,v)
=1+\frac{2uv}{a^2+(u-v)^2},
\qquad a^2=\frac{3\nu}{2}.
\]

Consequently

\[
\boxed{
\delta^{-4}\mathcal Q_{\lambda\mu}^{(\zeta)}(\delta^2p)
\longrightarrow
\mathcal Q_\nu(u,v;p)
=(c_u-ip)(c_v+ip)
+(\nu+c_u-ip)(\nu+c_v+ip)
[\Gamma_\nu(u,v)-1].
}
\tag{7}
\]

This is the positive complement kernel after the neighboring-site cancellation. It is distinct from the signed temporal kernel, which has order \(\delta^3\).

For a fixed Schwartz packet \(f_{\delta,j}=\delta f(\delta^2j)\) and a finite fixed label mixture, the rescaled degree-\(l\) norm converges to

\[
\kappa^2w_l\int_{\mathbb R}
|\widehat f(p)|^2
\sum_{r,s}\overline{b_r}\,
\mathcal Q_\nu(u_r,u_s;p)b_s\,
\frac{dp}{2\pi}.
\tag{8}
\]

This follows directly from the packet differences above and their Riemann-sum limits. The sum of the first-spin coefficients is \(\sum_r b_r\), because \(P_1W_j(\lambda)=n_j\).

## Force operator on the Gram space

Use the exact representation from [the closed-form resolvent calculation](transported-form-resolvent.md):

\[
\mathcal H_a=\mathbb C\oplus L^2(\mathbb R,w_a(x)\,dx),
\qquad
w_a(x)=\frac{e^{-a|x|}}a,
\qquad
e_u=(1,u e^{-iux}),
\]

\[
\langle e_u,e_v\rangle=\Gamma_\nu(u,v).
\tag{9}
\]

The scalar coordinate is the physical-spin projection. Define, on a scalar coordinate and a weighted \(H^2\) tail,

\[
\boxed{
\mathcal D_{\nu,p}(c,f)
=\left(
ip\,c+\frac{4i}{3}f'(0),\
\left(\nu+ip-\frac43\partial_x^2\right)f
\right).
}
\tag{10}
\]

For the feature \(f_u(x)=u e^{-iux}\),
\[
\frac{4i}{3}f_u'(0)=\frac43u^2=c_u,
\qquad
-\frac43f_u''=c_u f_u.
\]
Thus

\[
\boxed{
\langle\mathcal D_{\nu,p}e_u,\mathcal D_{\nu,p}e_v\rangle
=\mathcal Q_\nu(u,v;p).
}
\tag{11}
\]

This is a positive operator representation of an actual complementary-force limit. The auxiliary coordinate \(x\) represents the spectral-label Gram; it is not physical position or time.

## Exact minimization at fixed physical-spin contact

Consider all source vectors \((c,f)\) with \(c=1\) and \(f,f',f''\in L^2(w_a dx)\). Let

\[
L_p=\nu+ip-\frac43\partial_x^2,
\qquad
r_p=\sqrt{\frac34(\nu+ip)},
\qquad \operatorname{Re}r_p>0.
\tag{12}
\]

Since
\[
\operatorname{Re}r_p\geq\sqrt{3\nu/4}>a/2,
\]
the operator \(L_p\) is invertible on the weighted space, with

\[
\boxed{
(L_p^{-1}h)(x)=
\frac3{8r_p}\int_{\mathbb R}e^{-r_p|x-y|}h(y)\,dy.
}
\tag{13}
\]

The kernel and its first derivative are bounded operators on \(L^2(w_a dx)\): after conjugating by \(\sqrt{w_a}\), their absolute kernels are bounded by a constant times
\(\exp[-(\operatorname{Re}r_p-a/2)|x-y|]\). The equation then controls the second derivative. Conversely a homogeneous global solution in this weighted space must vanish, since each of the exponentials \(e^{\pm r_px}\) grows too fast at one end. This proves the claimed inverse and its weighted \(H^2\) range.

Taking the derivative at zero gives

\[
\frac{4i}{3}(L_p^{-1}h)'(0)
=\frac i2\int_{\mathbb R}
\operatorname{sgn}(x)e^{-r_p|x|}h(x)\,dx
=:\ell_p(h).
\tag{14}
\]

The squared norm of this bounded functional on \(L^2(w_a dx)\) is

\[
\boxed{
\eta_p=\|\ell_p\|^2
=\frac14\int_{\mathbb R}
\frac{e^{-2\operatorname{Re}r_p|x|}}{w_a(x)}\,dx
=\frac{a}{2(2\operatorname{Re}r_p-a)}.
}
\tag{15}
\]

Set \(h=L_pf\). The minimization of the force norm is now the elementary Hilbert-space problem

\[
\inf_h\left\{|ip+\ell_p(h)|^2+\|h\|^2\right\}
=\frac{p^2}{1+\eta_p}.
\tag{16}
\]

For example, if \(\ell_p(h)=\langle r,h\rangle\), the minimizer is
\(h=-ip\,r/(1+\|r\|^2)\). This also gives an explicit optimal tail through (13).

Write

\[
S_{\nu,p}=
\sqrt{\sqrt{1+(p/\nu)^2}+1}
=\frac{2\operatorname{Re}r_p}{a}.
\]

Equations (15)–(16) yield the sharp result

\[
\boxed{
\inf_{\substack{(c,f)\in D(\mathcal D_{\nu,p})\\c=1}}
\|\mathcal D_{\nu,p}(c,f)\|^2
=p^2\,\frac{2(S_{\nu,p}-1)}{2S_{\nu,p}-1}.
}
\tag{17}
\]

The domain closure of finite label combinations gives the same infimum. Smooth compactly supported tails are dense in the weighted \(H^2\) norm; their Fourier superpositions, and then finite sums of the exponential features in (9), approximate them together with their first two derivatives and their trace \(f'(0)\). The scalar coordinate can be adjusted independently using \(e_0\), or its limit from nonzero labels.

Because \(S_{\nu,p}\geq\sqrt2\), every finite label combination obeys

\[
\boxed{
\sum_{r,s}\overline{b_r}\,
\mathcal Q_\nu(u_r,u_s;p)b_s
\geq
c_*p^2\left|\sum_r b_r\right|^2,
\qquad
c_*=\frac{2\sqrt2-2}{2\sqrt2-1}>0.
}
\tag{18}
\]

The physical source by itself has force energy \(p^2\). Complete continuum label optimization can reduce its coefficient to a value between \(c_*\) and one, but cannot change the momentum power. At \(p=0\), the infimum is zero, consistently with the conserved physical total-spin mode.

## Packet and harmonic consequence

For a continuum mixture with unit physical-spin projection at every momentum, (18) gives

\[
\boxed{
\liminf_{\delta\downarrow0}\delta^{-4}
\|\Pi_l\mathsf A X_\delta\|_2^2
\geq
\kappa^2 w_l c_*
\int_{\mathbb R}|f'(x)|^2\,dx,
\qquad l\geq3,
}
\tag{19}
\]

whenever the indicated source and force limit is realized by the microscopic family. Here \(\Pi_l\) denotes the sum of the fresh degree-\(l\) projections over all reverse martingale anchors. For a finite fixed label family, this passage follows directly from (8). The formula uses vector normalization, or equivalently the axial source multiplied by \(\sqrt3\); an unnormalized axial component has an extra factor \(1/3\).

Summing the orthogonal degrees \(3\leq l\leq L\) multiplies the lower bound by

\[
\sum_{l=3}^{L}w_l
=H_L+H_{L+1}-1-\frac73
=2\log L+O(1).
\tag{20}
\]

Thus the positive harmonic force remains outside the complete transported-source span after the known spatial cancellation and after optimal continuum label mixing. A source retaining the physical packet cannot acquire an \(L^2\) generator of order \(\delta^3\) through that static optimization alone.

Equation (18) is an exact statement about the complete continuum kernel. It does not supply a uniform microscopic estimate for parameter families escaping to \(u=\infty\), or for \(\delta\)-dependent coefficient families without a controlled continuum source and force limit. Those cases would require additional estimates rather than an exchange of limits in (7).

## Consequence for memory

The force bound does not identify its temporal frequency. In particular it does not imply that an order-one fraction of the source measure lies above the cubic frequency scale. A small mass at large frequency can carry the positive force in (19), and the logarithmic sum in (20) is an ultraviolet energy statement.

It does identify the limitation of another static cancellation attempt: even the full continuum label span cannot eliminate this evaluated complementary force while retaining physical-spin contact. The next improvement must use its response under time evolution, or a corrector outside the source span whose weak generator cancels it. The [singular-source memory formulation](singular-source-memory.md) expresses that task as an actual positive resolvent and domain-lifting problem, without replacing the harmonic sector by an assumed bath law.
