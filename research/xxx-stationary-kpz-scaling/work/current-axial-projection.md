# Axial current projection and a two coefficient source defect

Date: 2026-11-15. Status: exact symmetry reduction, harmonic tail identity, and model coefficient calculation; not independently reviewed. No numerical computation was performed.

After conditioning on a current bond, an even rotation-covariant vector detector has only an axial component. The exact quantum current cutoff error pairs with that component through two neighboring Legendre coefficients. Thus an initial quantum–classical source comparison can be tested without a norm bound on every angular sector of the resolvent. This is a source-specific reduction, not an estimate of the required dynamical coefficients.

## Conditional axial form

Let $n,m$ be independent uniform spins and let $\omega$ denote all other spins with their independent product law. Suppose $Y(n,m,\omega)$ is an integrable vector observable satisfying

\[
Y(Rn,Rm,R\omega)=RY(n,m,\omega),
\qquad Y(-n,-m,-\omega)=Y(n,m,\omega)
\tag{1}
\]

for rotations $R\in SO(3)$. The second identity is even spin inversion parity. Conditional expectation preserves both symmetries. For $-1<w=n\cdot m<1$, the pair invariants consist only of $w$, so its conditional mean initially has the form

\[
\overline Y(n,m)=\alpha(w)n+\beta(w)m+\gamma(w)(n\times m).
\]

Under simultaneous inversion, the first two basis vectors reverse sign and the last does not. Consequently

\[
\boxed{
\mathbb E[Y\mid n,m]=\gamma(w)(n\times m).
}
\tag{2}
\]

This holds almost everywhere; no value is required on the null sets $w=\pm1$. The same result follows from averaging over the stabilizer and then using the unique orbit of an ordered noncollinear pair at fixed $w$.

For the actual selected chain, $K_zZ_N(f)$ from [the parity-current resolvent](parity-current-resolvent.md) satisfies (1). So do the corresponding finite-chain vectors, including $K_zn$ for the open three-spin model. A cutoff depending only on rotation- and inversion-invariant scalar data retains (1), which permits the same reduction for masked resolvents.

For a fixed bond, (2) is the entire even, globally spin-one conditional sector. Its harmonic expansion has local ranks $(\ell,\ell)$, exactly the current sectors identified in [the harmonic current identity](harmonic-current-projection.md). It is not necessary to control other conditional or multi-site sectors of $Y$ in a pairing with a current on that bond.

## Exact tail of the finite spin current

Write $c=n\times m$, $M=2a-1$, and

\[
g=\frac c{1+w},
\qquad
g_M=c\sum_{\ell=1}^{M}
\frac{(-1)^{\ell+1}(2\ell+1)}{\ell(\ell+1)}P_\ell'(w).
\tag{3}
\]

The quantum calibrated current has exactly the classical symbol $g_M$. The elementary Legendre identity

\[
\frac{2\ell+1}{\ell(\ell+1)}(1-w^2)P_\ell'(w)
=P_{\ell-1}(w)-P_{\ell+1}(w)
\tag{4}
\]

makes the whole sum telescope:

\[
(1-w^2)\frac{g_M}{c}
=1-w+(-1)^{M+1}[P_M(w)-P_{M+1}(w)].
\tag{5}
\]

The quotient notation in (5) denotes the scalar coefficient of $c$, not division of vectors. Since $(1-w^2)/(1+w)=1-w$, this proves the exact uncut tail formula

\[
\boxed{
g-g_M
=(-1)^M\frac{n\times m}{1-w^2}
[P_M(w)-P_{M+1}(w)].
}
\tag{6}
\]

Equation (6) holds pointwise away from $w=\pm1$ and as the integrable current difference. At $w=1$ the apparent denominator singularity is canceled by the polynomial numerator. At $w=-1$ it represents the original integrable antipodal current singularity.

## Two Legendre coefficients

Use either a single Cartesian component or the rotation-normalized vector inner product $\langle F,G\rangle=\mathbb E[F\cdot G]/3$; covariance makes their values equal. The pair scalar $w$ is uniform on $[-1,1]$, and the orientation average of $(n\times m)_\alpha^2$ is $(1-w^2)/3$.

For an even covariant detector with conditional mean (2), equation (6) therefore gives

\[
\boxed{
\langle g-g_M,Y\rangle
=\frac{(-1)^M}{6}
\int_{-1}^{1}[P_M(w)-P_{M+1}(w)]\gamma(w)\,dw.
}
\tag{7}
\]

For bounded $Y$ the integral is well defined: $|\gamma(w)|\leq\|Y\|_\infty/\sqrt{1-w^2}$ is integrable. More generally one can first impose radial cutoffs and pass whenever the pairing is integrable or is defined by the dual angular norm from the previous note.

Define the unnormalized Legendre moment $b_\ell(Y)=\int_{-1}^1P_\ell(w)\gamma(w)\,dw$. Then the source defect is exactly $(-1)^M[b_M(Y)-b_{M+1}(Y)]/6$. No absolute sum over the infinite discarded harmonic tail appears.

For a spin packet and any bounded even covariant vector detector $Y$, condition separately on each bond and write its coefficient as $\gamma_j(w)$. If $E_{a,N}$ is the quantum-minus-classical generator error in [the negative Sobolev source comparison](negative-sobolev-source-comparison.md), then

\[
\boxed{
\langle E_{a,N}(f),Y\rangle
=-\sqrt{\frac3N}\frac{(-1)^M}{6}
\sum_j d_{N,j}
\int_{-1}^1[P_M-P_{M+1}](w)\gamma_j(w)\,dw.
}
\tag{8}
\]

For a single normalized Cartesian packet the same formula uses the matching component convention. Finite spatial packets make every term in (8) ordinary. Summable Schwartz tails pass under their integrable majorants, or through the previously established dual source norm. A bound for this *signed spatial sum* would be sufficient for its particular source pairing; a bound for every individual summand is stronger and may lose cancellation.

## The exact one dimensional angular operator

The axial reduction also identifies the detector norm geometrically. Put $\varpi(w)=1-w^2$. For $Y=c\gamma(w)$,

\[
\|Y\|_2^2=\frac16\int_{-1}^{1}\varpi(w)|\gamma(w)|^2\,dw.
\tag{9}
\]

On this sector the product angular Laplacian is

\[
\boxed{
(-\Delta_n-\Delta_m)(c\gamma)
=2c\,\mathcal L\gamma,
\qquad
\mathcal L\gamma
=-\frac1\varpi\frac d{dw}\left(\varpi^2\gamma'\right)+2\gamma.
}
\tag{10}
\]

Indeed differentiating the Legendre equation gives $\mathcal LP_\ell'=\ell(\ell+1)P_\ell'$, consistent with the exact rank-$(\ell,\ell)$ eigenvalue $2\ell(\ell+1)$. Completeness of the derivative Legendre basis in $L^2(\varpi\,dw)$ identifies the self-adjoint realization by spectral closure.

For finite harmonic sums, integration by parts yields

\[
\boxed{
\|(1-\Delta_n-\Delta_m)^{1/2}Y\|_2^2
=\frac13\int_{-1}^{1}\varpi^2|\gamma'|^2\,dw
+\frac56\int_{-1}^{1}\varpi|\gamma|^2\,dw.
}
\tag{11}
\]

The closed quadratic form extends (11) to its domain. Logarithmic refinements are functions of the same one-dimensional operator $2\mathcal L$. Thus even the stronger seminorm condition of [the parity-current note](parity-current-resolvent.md) is a weighted radial problem after conditioning, rather than a generic Sobolev estimate on the full spin configuration.

## An exactly evaluated logarithmic model

The reduction distinguishes a logarithm in the axial coefficient from a generic inverse-logarithmic vector cusp. For the explicit model $Y=c\log(1+w)$, the Legendre moments for $\ell\geq1$ are

\[
\int_{-1}^1P_\ell(w)\log(1+w)\,dw
=\frac{2(-1)^{\ell+1}}{\ell(\ell+1)}.
\tag{12}
\]

This follows by integrating the Legendre differential equation against the logarithm, including its integrable endpoint boundary term. Equations (7) and (12) give the exact pairing

\[
\boxed{
\langle g-g_M,c\log(1+w)\rangle
=-\frac13\left[
\frac1{M(M+1)}+\frac1{(M+1)(M+2)}
\right].
}
\tag{13}
\]

Its magnitude is asymptotic to $2/(3M^2)$. A polynomial axial coefficient gives zero error once both tested degrees exceed that polynomial's degree. Smooth endpoint-compatible coefficients can be treated by repeated Legendre integration by parts, with the boundary terms and derivative norms kept explicit.

Equation (13) is a diagnostic model, not an asserted expansion of the actual resolvent coefficient. A pointwise estimate $|\gamma(w)|\leq C\log(e/(1+w))$ alone does not imply its $M^{-2}$ Legendre rate: unresolved oscillations in $\gamma$ can alter the coefficients. The dynamical problem is now to estimate the two moments in (7), or their signed packet sum (8), for the actual even resolvent with its phase-conditioned impulse retained. The conditional averaging and parity reduction remove irrelevant sectors but do not supply that estimate.
