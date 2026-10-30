# A scale-separated mixed current cancellation

Date: 2026-10-29. Status: exact microscopic current pairing and uniform auxiliary-size estimate, not independently reviewed. No numerical computation was performed.

Let

\[
Q_a=aX_{a-1/2}(0),\qquad
\gamma_a=\frac{4a^2-1}{3a^2},\qquad
K_a=\frac{Q_a}{2a^3\gamma_a},\qquad
D_a=H-K_a.
\]

The spin current of $D_a$ has a signed spatial Fourier overlap of order $(a/b)^2$ with a normalized carrier of size $b\gg a$. This is an exact operator-trace estimate, rather than a dressed thermodynamic approximation. It uses a common spatial transformation on the test carrier and retains all current sectors.

More precisely, for $b\geq2a$, every finite $P$, and all real bath rapidities $v$,

\[
\boxed{
\sup_{|p|\leq P,\ v\in\mathbb R}
\left|\frac1b\sum_xe^{-ipx/b^2}
\tau\!\left(j_{D_a,x}^\alpha\,
\theta_{a,0}^{-1}(B_{b,v;0}^\beta)\right)\right|
\leq C_P\delta_{\alpha\beta}\frac{a^2-1}{b^2}.
}
\tag{1}
\]

For distinct components the expression is zero by rotational invariance. The factor $a^2-1$ records the exact identity $K_1=H$. The currents here are for physical spins $S=\sigma/2$; Pauli currents multiply the left side by two.

The result controls one-carrier current pairings after the signed spatial sum. It does not bound the current norm, the full carrier-force norm, or the time-dependent memory. Those distinctions are essential to its use in [the common-filter resolvent comparison](commuting-current-resolvent.md).

## Exact current and Ward identity

Write $\theta_a=\theta_{a,0}$ and introduce the centered rapidity tangent

\[
T_{a,x}=\theta_a^{-1}
\left(\left.\partial_\lambda B_{a,\lambda;x}\right|_{\lambda=0}\right).
\]

Differentiating the spin exchange law
$\theta_{a,\lambda}(S_x)-S_x=B_{a,\lambda;x+1}-B_{a,\lambda;x}$ and using the exact charge derivative gives

\[
\boxed{
j_{K_a,x}=\frac{T_{a,x+1}}{2a^2\gamma_a},
\qquad
\delta_{K_a}S_x=j_{K_a,x-1}-j_{K_a,x}.
}
\tag{2}
\]

At $a=1$, the transformation is a one-site shift and the boundary derivative is $2j_H$, so (2) is exactly the physical Hamiltonian current.

The physical boundary-height identity is

\[
\delta_H B_{a,\lambda;x}
=j_{H,x-1}-\theta_{a,\lambda}(j_{H,x-1}).
\]

Differentiate this identity, apply $\theta_a^{-1}$, and use commutation of the two flows. The result is the anchored compatibility relation

\[
\boxed{\delta_Hj_{K_a,x}=\delta_{K_a}j_{H,x}.}
\tag{3}
\]

All these statements hold at each fixed finite auxiliary size in the established quasilocal generator domain. They use neither a large-spin limit nor a time-dependent closure.

## Transformed bath carrier

Define

\[
C_{a;b,v;x}=\theta_a^{-1}(B_{b,v;x}),
\qquad
\mathcal C_{X;a,b}(k,v)
=\sum_xe^{-ikx}\tau(j_{X,x}^\alpha C_{a;b,v;0}^\alpha),
\]

with $X=H,K_a,D_a$. All spatial sums converge at fixed finite labels. Put

\[
c_b=b^2-\frac14,\quad
\mathcal D=b^2+v^2,\quad
r_a=1-a^{-2},\quad r_b=1-\mathcal D^{-1},
\]

\[
F_a(k)=\frac1{1-r_ae^{ik}},\qquad
F_b(k,v)=\frac1{1-r_be^{-ik}},\qquad
\kappa(v)=\kappa_{ab}(v).
\]

The transformation commutes with both time evolutions, so $C_{a;b,v}$ and $B_{b,v}$ have exactly the same diagonal stationary covariance and resolvent under $H$, $K_a$, or $D_a$. It is therefore a legitimate carrier test for each of these dynamics. The mixed current pairing remains the transformed one explicitly displayed above.

There is also a precise static comparison at the same cut:

\[
\left\|\frac{C_{a;b,v}^\alpha-B_{b,v}^\alpha}{b}\right\|_2^2
=\frac{2\kappa_{ab}(v)}{3b^2}
\leq C\frac{a^2}{b^2}\qquad(b\geq2a).
\tag{3a}
\]

In the sequential finite $R_{ab}$ representation, total-spin conservation gives
$\operatorname{tr}(S_b\cdot R_{ab}S_bR_{ab}^\dagger)=c_b-\kappa_{ab}(v)$, which proves the equality. The inequality follows from the positive representation (6). This norm comparison alone gives only an $a/b$ error on arbitrary bounded tests; it is not the source of the stronger signed-current cancellation (1).

## Exact two-current overlap

The mixed boundary covariance from [the streaming matrix](boundary-streaming-matrix.md) is

\[
\sum_xe^{-ikx}\tau(B_{a,\lambda;x}^\alpha B_{b,v;0}^\alpha)
=\frac{\kappa_{ab}(\lambda-v)}3
\left[\frac1{1-r_{a,\lambda}e^{ik}}+F_b-1\right].
\]

At $\lambda=0$, the derivative of $r_{a,\lambda}$ vanishes. Applying (2) and the trace isometry of $\theta_a$ gives

\[
\boxed{
\mathcal C_{K_a;a,b}(k,v)
=-\frac{e^{ik}\kappa'(v)}{6a^2\gamma_a}
[F_a+F_b-1].
}
\tag{4}
\]

For the physical current use
$\theta_a j_{H,x}=j_{H,x}-\delta_HB_{a,0;x+1}$.
The exact original current-carrier kernel is

\[
\sum_xe^{-ikx}\tau(j_{H,x}^\alpha B_{b,v;0}^\alpha)
=\frac{c_bv}{3\mathcal D^2}F_b.
\]

The first-frequency boundary covariance supplies the second term. Keeping its contact as well as its spatial tail gives

\[
\boxed{
\mathcal C_{H;a,b}(k,v)
=\frac{v(c_b-\kappa(v))}{3\mathcal D^2}F_b
+\frac{v\kappa(v)e^{ik}}{3a^2\mathcal D}.
}
\tag{5}
\]

In particular the contact cannot be omitted when checking the fundamental identity. At $a=1$, $\kappa_{1b}(v)=c_b/\mathcal D$, $F_a=1$, and both (4) and (5) equal $e^{ik}c_bvF_b/(3\mathcal D^2)$.

## A positive spectral expansion with a canceled first moment

The exact [Racah kernel](mixed-spin-kernel.md) has the probability-measure representation

\[
\kappa(v)=\frac43c_ac_b\,
\mathbb E\frac1{\mathcal D+\Delta},
\qquad
\Delta=\rho^2-b^2,
\quad b-a+1\leq\rho\leq b+a-1,
\]

\[
\kappa'(v)=-\frac83c_ac_bv\,
\mathbb E\frac1{(\mathcal D+\Delta)^2}.
\tag{6}
\]

Here $c_a=a^2-1/4$. The first two moments follow from the first row of the finite Jacobi matrix, without an asymptotic summation:

\[
\boxed{
\mathbb E\Delta=a^2-1=:\mu_a,
\qquad
\mathbb E\Delta^2
=\mu_a^2+\frac45\mu_a(b^2-1).
}
\tag{7}
\]

Indeed its diagonal entry is $a^2+b^2-1$, and the square of its first off-diagonal entry is $4(a^2-1)(b^2-1)/5$. The first expression in (7) is of order $a^2$, although individual spectral displacements can be of order $ab$. This cancellation is what improves the uniform relative error from $a/b$ to $(a/b)^2$.

Write $E_1=\mathbb E(\mathcal D+\Delta)^{-1}$ and $E_2=\mathbb E(\mathcal D+\Delta)^{-2}$. When $b\geq2a$, one has $\mathcal D+\Delta\geq\mathcal D/4$. Taylor expansion with an exact second-order remainder, followed by (7), yields

\[
\boxed{
|\mathcal D E_1-1|+|\mathcal D^2E_2-1|
\leq C\frac{\mu_a}{\mathcal D},
\qquad v\in\mathbb R.
}
\tag{8}
\]

For example,
$E_1=\mathcal D^{-1}-\mu_a\mathcal D^{-2}
+\mathbb E[\Delta^2/(\mathcal D^2(\mathcal D+\Delta))]$.
The second remainder is bounded by $C\mathbb E\Delta^2/\mathcal D^4$.
Since $\mathbb E\Delta^2\leq C\mu_ab^2$ and $b^2\leq\mathcal D$, both estimates are uniform in the bath rapidity.

## Clock cancellation after the spatial sum

Factor out the original physical-current overlap

\[
\mathcal J_b(k,v)=\frac{c_bv}{3\mathcal D^2}F_b.
\]

Using $\gamma_a=4c_a/(3a^2)$, equations (4)–(6) become

\[
\mathcal C_{H;a,b}=\mathcal J_b\,h,
\qquad
h=1+\gamma_aE_1
[\mathcal D(e^{ik}-1)-\mu_a],
\]

\[
\mathcal C_{K_a;a,b}=\mathcal J_b\,\ell,
\qquad
\ell=e^{ik}\mathcal D^2E_2
\frac{1-r_ar_b}{1-r_ae^{ik}}.
\tag{9}
\]

These identities also hold at $v=0$, where both sides vanish, without dividing by $v$. The clock correction has canceled the entire leading Casimir coefficient in $\ell$.

For $k=p/b^2$ and $|p|\leq P$,

\[
\left|\frac{1-r_ar_b}{1-r_ae^{ik}}-1\right|
=|(F_a-1)/F_b|
\leq\mu_a(\mathcal D^{-1}+|k|)
\leq C_P\frac{\mu_a}{b^2}.
\]

Combining this with (8) gives
$|\ell-e^{ik}|\leq C_P\mu_a/b^2$.
For the other factor use

\[
h-e^{ik}
=(e^{ik}-1)(\gamma_a\mathcal DE_1-1)
-\gamma_a\mu_aE_1,
\qquad
\gamma_a-1=\frac{\mu_a}{3a^2}.
\]

The same estimate follows:

\[
\boxed{|h-\ell|\leq C_P\frac{a^2-1}{b^2}.}
\tag{10}
\]

Finally, $|F_b|\leq\mathcal D$ implies the uniform bound

\[
\frac{|\mathcal J_b(k,v)|}{b}
\leq\frac{c_b|v|}{3b(b^2+v^2)}\leq\frac16.
\]

Equations (9)–(10) prove (1). The bound is uniform along every scale-separated path $a/b\to0$, including fixed $a$ and diverging $a$.

## Critical spatial scaling

Take $\xi_\delta=\delta a$, $\eta_\delta=\delta b$, $v=y/\delta$, and define the critically normalized Pauli current difference and bath orientation by

\[
\mathcal J_{D,\delta,x}=\frac{2j_{D_a,x}}{\delta^2},
\qquad
N_{b,v;x}=B_{b,v;x}/b.
\]

The spatial Fourier pairing of their covariance is exactly

\[
\delta^2\sum_xe^{-i\delta^2px}
\tau\!\left(\mathcal J_{D,\delta,x}^\alpha
\theta_a^{-1}(N_{b,v;0}^\beta)\right)
=\frac2b\mathcal C_{D_a;a,b}(\delta^2p,v)\delta_{\alpha\beta}.
\]

For $\eta_\delta$ in a fixed positive compact interval and $p$ in a compact set, (1) therefore proves

\[
\boxed{
\left|\delta^2\sum_xe^{-i\delta^2px}
\tau\!\left(\mathcal J_{D,\delta,x}^\alpha
\theta_a^{-1}(N_{b,v;0}^\beta)\right)\right|
\leq C\frac{\xi_\delta^2-\delta^2}{\eta_\delta^2}
\longrightarrow0
\quad\text{if }\xi_\delta\to0.
}
\tag{11}
\]

The estimate is uniform in $y\in\mathbb R$ and does not require taking a giant-$a$ limit first. Thus the corrected microscopic current agrees with the physical current on this one-carrier Fourier test family along the actual two-parameter boundary approach. This statement is about an initial static current pairing; no physical-time derivative is exchanged with a limiting finite-time process.

## What remains for the dynamical comparison

The difference current is small on this spatially summed one-carrier test family. Its pointwise physical Hilbert-space norm need not be small, and neither does the norm of $(I-\theta_b)j_{D_a}$. Positivity does not turn the signed overlap (1) into either of those norms.

To close the physical/charge-flow comparison, one must transfer this cancellation to the common filtered current response, for example to the positive Schur remainder in [the commuting-current criterion](commuting-current-resolvent.md). A sufficient next result would show that the relevant low-frequency current sector is approximated by these carrier tests with a controlled remainder, or establish a source-specific Dirichlet estimate that retains the signed cancellation. Equation (1) supplies the microscopic cancellation and its uniform size dependence; it does not assert that missing approximation or dynamical estimate.
