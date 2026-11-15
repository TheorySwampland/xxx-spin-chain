# Isolated bond Sobolev loss and exact Abel smoothing

Date: 2026-11-15. Status: exact two-spin calculation, not independently reviewed. No numerical computation was performed.

For a single classical Ishimori bond, a bare spin leaves angular $H^1$ at every nonzero time. Its normalized Abel resolvent is nevertheless a smooth rational function of the initial spins, with uniformly bounded fixed Sobolev norms as the Abel frequency decreases to zero. Thus the negative-Sobolev source comparison should not be paired with an assumed unweighted Sobolev bound for the time propagator. Resolvent regularity remains a distinct possible mechanism; the calculation below does not prove it for the interacting chain.

## Exact pair orbit

Let $n,m\in S^2$ have independent uniform distribution. Consider

\[
\dot n=\frac{n\times m}{1+n\cdot m},
\qquad
\dot m=-\dot n.
\tag{1}
\]

Put

\[
U=\frac{n+m}2,\qquad v=\frac{n-m}2,
\qquad u=|U|^2=\frac{1+n\cdot m}2.
\]

Then $U\cdot v=0$, $|v|^2=1-u$, and

\[
\dot U=0,\qquad \dot v=-\frac{U\times v}{u}.
\tag{2}
\]

The variable $u$ is uniform on $[0,1]$. For $0<u<1$, choose the oriented body frame

\[
e_0=U/\sqrt u,\qquad e_1=v/\sqrt{1-u},
\qquad e_2=e_0\times e_1.
\]

The pair product measure is $du$ times normalized Haar measure on that frame. The solution is

\[
\boxed{
n(t)=\sqrt u\,e_0+\sqrt{1-u}
\left[\cos(t/\sqrt u)e_1-\sin(t/\sqrt u)e_2\right].
}
\tag{3}
\]

The antipodal set has measure zero and does not affect this stationary formula.

## Immediate angular Sobolev loss

Let $\Lambda=-\Delta_n-\Delta_m$. In the coordinates above, the radial part of its Dirichlet form is

\[
\int_0^1\int_{SO(3)}2u(1-u)|\partial_uF|^2\,dR\,du.
\tag{4}
\]

For completeness, $|\nabla_nu|^2=|\nabla_mu|^2=u(1-u)$, which gives the coefficient. Varying $u$ at fixed body frame is orthogonal in the product-sphere metric to changing that frame, so this radial contribution is nonnegative and bounded above by the full Dirichlet form. Equivalently, the radial differential part is $-2u(1-u)\partial_u^2+(4u-2)\partial_u$.

At fixed body frame, the radial derivative of (3) has squared vector length

\[
|\partial_un(t)|^2
=\frac1{4u}+\frac1{4(1-u)}
+\frac{t^2(1-u)}{4u^3}.
\tag{5}
\]

The last term is the derivative of the rapidly varying rotation angle. For every $t\ne0$, its contribution to (4) is

\[
\frac{t^2}{2}\int_0^1\frac{(1-u)^2}{u^2}\,du=\infty.
\tag{6}
\]

Haar averaging assigns one third of this divergence to each Cartesian component. Thus

\[
\boxed{n^\alpha(t)\notin H^1(S^2\times S^2)
\quad\text{for every }t\ne0\text{ and each }\alpha.}
\tag{7}
\]

The claim concerns the genuine Sobolev space, not merely a divergent formal derivative: on every compact regular region the function is smooth and the expression above is its ordinary weak derivative. Any global $H^1$ representative would have the same local derivative and a finite increasing limit of these Dirichlet integrals, contradicting (6).

In particular the $r>1$ detector norm appearing in [the critical negative-Sobolev source bound](negative-sobolev-source-comparison.md) cannot be propagated by a general unweighted angular Sobolev estimate even for this isolated bond. This two-spin example is not a theorem about the regularity of the full-chain evolved detector.

## Exact normalized resolvent

For $z>0$, define $Q_z=z\int_0^\infty e^{-zt}V(t)\,dt$ for the pair Koopman group. Applying the elementary Laplace transforms of sine and cosine to (3) gives

\[
\boxed{
Q_zn
=U+\frac{z^2u}{1+z^2u}v
-\frac{z}{1+z^2u}U\times v.
}
\tag{8}
\]

The sign follows directly from (2). Reversing the Hamiltonian sign reverses only the last term. Every quantity on the right is polynomial in $n,m$, apart from the denominator $1+z^2u$, which never vanishes on the real product sphere. Hence (8) extends smoothly across both $u=0$ and $u=1$.

For every fixed Sobolev order $r\geq0$,

\[
\boxed{
\sup_{0<z\leq1}\|Q_zn\|_{H^r}<\infty,
\qquad
\|Q_zn-U\|_{H^r}\leq C_rz.
}
\tag{9}
\]

For integer $r$, these follow by differentiating the rational expression on the compact product sphere; the denominator is uniformly bounded below by one, and the numerator of $Q_zn-U$ has a factor $z$. Fractional orders follow by interpolation. The normalized resolvent tends to the conserved pair-spin component $U$ in every fixed Sobolev norm.

Equations (7) and (9) coexist because the Laplace integral cancels the singular rapid oscillations before angular differentiation. Estimating the integral by the individual propagated $H^r$ norms would miss this effect completely. A full-chain analogue must retain its interacting current and cannot be obtained by summing independent pair resolvents, since neighboring bond generators do not commute.

The subsequent [open three-spin calculation](three-spin-resolvent-cusp.md) shows that a general interacting extension of (9) is false: its full spin resolvent has an inverse-logarithmic cusp and fails every $H^{1+\epsilon}$ bound. The current parity sector has a distinct [phase-sensitive response](three-spin-floquet-resolvent.md), so this obstruction does not exclude the source-specific projected route.
