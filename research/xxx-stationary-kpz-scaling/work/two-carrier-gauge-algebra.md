# Exact two-carrier density gauge

Date: 2026-10-29. Status: analytic finite-RLL and operator-algebra derivation, not independently reviewed. No numerical computation was performed.

Applying one commuting boundary-spin transformation to another transfer-charge density changes that density by an explicit spatial difference. The primitive is the spectral-phase derivative of the fused auxiliary $R$ matrix, embedded into the two independent sequential carrier algebras at a cut. This gives an exact current gauge without physical-time averaging.

## Label and sequential cut

Use labels $(a,\lambda)$ and $(b,\mu)$, with auxiliary spins $s=a-1/2$, $t=b-1/2$, and put

\[
D_a=a^2+\lambda^2,\qquad D_b=b^2+\mu^2,
\qquad \zeta=\lambda-\mu.
\]

Write $\theta_a=\theta_{s,\lambda}$ and $\theta_b=\theta_{t,\mu}$. The canonical charge density is

\[
q_{a,x}=\frac a{D_a}\boldsymbol\sigma_x\cdot\boldsymbol B_{a,x+1}.
\tag{1}
\]

At a cut $x$, define the sequential embedding

\[
\boxed{
\iota_{ab,x}:M_{2a}\otimes M_{2b}\longrightarrow\mathcal M_{[x,\infty)},
\quad
\boldsymbol S_a\mapsto\boldsymbol B_{a,x},
\quad
\boldsymbol S_b\mapsto\theta_a(\boldsymbol B_{b,x}).
}
\tag{2}
\]

Its two image factors commute and have the product normalized trace, by the exact half-chain tensor decomposition in [the boundary-spin transform](boundary-spin-transform.md). Their order is important: the second carrier sees the output of the first transformation. It is not the pair of original carriers driven by the same input.

The opposite embedding has

\[
\iota_{ba,x}(\boldsymbol S_a)=\theta_b(\boldsymbol B_{a,x}),
\qquad
\iota_{ba,x}(\boldsymbol S_b)=\boldsymbol B_{b,x}.
\tag{3}
\]

The labels on the auxiliary factors are kept fixed in (2)–(3); the subscript records the sequential order rather than a permutation of matrix slots.

## Fused phase derivative

Let $P_J$ project onto total auxiliary spin $J$ in $V_s\otimes V_t$. The finite rational intertwiner from the transform note is

\[
R_{ab}(\zeta)
=\sum_{J=|s-t|}^{s+t}
\left[\prod_{u=J+1}^{s+t}\frac{\zeta+iu}{\zeta-iu}\right]P_J.
\tag{4}
\]

All products and sums advance in unit steps. The top-spin product is empty. For real $\zeta$, $R$ is unitary and commutes with its spectral derivative. Define the Hermitian phase derivative with the following sign:

\[
\boxed{
\mathsf P_{ab}(\zeta)
:=iR_{ab}(\zeta)^\dagger\partial_\zeta R_{ab}(\zeta)
=2\sum_J\left[\sum_{u=J+1}^{s+t}
\frac{u}{u^2+\zeta^2}\right]P_J.
}
\tag{5}
\]

It is nonnegative and vanishes on the top-spin sector. A scalar rephasing of $R$ adds only a scalar to (5); this will have no effect on the spatial difference or current correction.

The operator norm has the explicit bound

\[
\|\mathsf P_{ab}(\zeta)\|
=2\sum_{u=|a-b|+1}^{a+b-1}\frac{u}{u^2+\zeta^2}
\leq2[1+\log(a+b)].
\tag{6}
\]

If $\zeta\ne0$, the elementary inequality $u/(u^2+\zeta^2)\leq1/(2|\zeta|)$ also gives

\[
\|\mathsf P_{ab}(\zeta)\|
\leq\frac{2\min(a,b)-1}{|\zeta|}.
\tag{7}
\]

In particular, on $\lambda=a$, $\mu=0$, one has $\|\mathsf P_{ab}\|\leq2$ for every $b$, without an equal-size singularity. At coincident complete labels, (5) is still a well-defined finite matrix; it is the same-input classical companion parametrization that becomes singular there, not this sequential quantum construction.

## Exact exchange of the two cut algebras

The local unitary matrices obey

\[
R_{ab}U_{a,x}U_{b,x}=U_{b,x}U_{a,x}R_{ab}.
\tag{8}
\]

Multiplying along a finite interval gives the same identity for the two unitary trains. The sequential embeddings (2) and (3) are limits of conjugation by $W_bW_a$ and $W_aW_b$, respectively. Their external auxiliary factors are absorbed in the infinite-tail limit. Hence

\[
\boxed{
\iota_{ba,x}(X)=\iota_{ab,x}(R_{ab}XR_{ab}^\dagger).
}
\tag{9}
\]

For example,

\[
\theta_b(\boldsymbol B_{a,x})
=\iota_{ab,x}(R\boldsymbol S_aR^\dagger),
\qquad
\boldsymbol B_{b,x}
=\iota_{ab,x}(R\boldsymbol S_bR^\dagger).
\tag{10}
\]

Conversely, in the commuting sequential pair $(B_b,\theta_bB_a)$, the original $B_a$ is the image of $R^\dagger S_aR$. These formulas retain the precise order needed to calculate mixed current correlations.

Since $R$ commutes with $\mathsf P$, equation (9) also shows

\[
\iota_{ba,x}(\mathsf P)=\iota_{ab,x}(\mathsf P).
\tag{11}
\]

Thus the phase observable is the same physical cut operator in either sequential coordinate system.

## Differentiated local RLL identity

Hold $(b,\mu)$ fixed and differentiate with respect to $\lambda$. For one physical site write $U_a,U_b$ and define

\[
H_a:=-iU_a^\dagger\partial_\lambda U_a
=\frac{\frac12+\boldsymbol\sigma\cdot\boldsymbol S_a}{D_a}.
\tag{12}
\]

Set $V=U_aU_b$ and $W=U_bU_a$, so $RV=WR$. Their right logarithmic derivatives are $U_b^\dagger H_aU_b$ and $H_a$. Differentiating $V=R^\dagger WR$, using $R^\dagger R'=-i\mathsf P$, gives the exact finite-dimensional identity

\[
\boxed{
R U_b^\dagger H_aU_bR^\dagger-H_a
=W^\dagger\mathsf P W-\mathsf P.
}
\tag{13}
\]

This equation fixes both the sign and the normalization of the gauge.

The sequential cut recursion is

\[
\iota_{ab,x}(X)
=\iota_{ab,x+1}\!\left[(U_bU_a)^\dagger X(U_bU_a)\right],
\tag{14}
\]

where the physical spin at $x$ is retained outside the tail embedding. In the same coordinates, (9) makes the left side of (13), after multiplication by $a$ and removal of the cancelling scalar, exactly $\theta_b(q_{a,x})-q_{a,x}$.

Define

\[
\boxed{\chi_{ab,x}=a\,\iota_{ab,x}(\mathsf P_{ab}(\lambda-\mu)).}
\tag{15}
\]

Equations (13)–(14) prove the requested density identity:

\[
\boxed{
\theta_b(q_{a,x})-q_{a,x}
=\chi_{ab,x}-\chi_{ab,x+1}.
}
\tag{16}
\]

Subtracting the constant trace of $\chi$ leaves (16) unchanged. The centered primitive is Hermitian, SU(2) scalar, and bounded. Since (5) has spectrum in $[0,\|\mathsf P\|]$, centering does not worsen the bound

\[
\|\chi_{ab,x}-\tau(\chi_{ab,x})I\|
\leq a\|\mathsf P_{ab}\|.
\tag{17}
\]

On the ray in (7), this is at most $2a$.

## Current difference and unchanged charge

Use the current convention

\[
\delta q_{a,x}=j_{a,x-1}-j_{a,x},
\qquad\delta=i[H,\cdot].
\]

The transformations commute with the Hamiltonian evolution. Apply $\delta$ to (16) and compare the two continuity equations. Their current difference is

\[
\boxed{
\theta_b(j_{a,x})-j_{a,x}
=\delta\chi_{ab,x+1}.
}
\tag{18}
\]

The possible spatially constant density in this inference vanishes: it is translation invariant in the tracial $L^2$ algebra and has zero trace. The Bernoulli-shift argument from [the transform dynamics note](boundary-transform-dynamics.md) therefore makes it zero.

In the zero-momentum susceptibility quotient, the extensive charge is unchanged by (16), and the current changes by an actual generator-range vector. In particular its conserved projection is unchanged. For a finite convex average of transformed densities, the corresponding full current is the same average of transformed currents and is again an exact density gauge.

As a normalization check, take $b=1$, $t=1/2$, and $\mu=0$. Then $\theta_b$ is one-site translation. The phase derivative is $\mathsf P=(s-\boldsymbol\sigma_b\cdot\boldsymbol S_a)/D_a$, and preservation of the pair scalar product under the local exchange gives

\[
\chi_{a,1;x}=\frac{as}{D_a}I-q_{a,x}.
\]

Equation (16) becomes $q_{a,x+1}-q_{a,x}$, and (18) becomes $j_{a,x+1}-j_{a,x}$, as required.

## Polynomial control of the auxiliary matrix insertion

The phase matrix in (5) can have degree proportional to the auxiliary spin if expressed as a polynomial in total Casimir. Estimating that polynomial term by term would introduce unnecessary large coefficients. A group-Fourier argument gives polynomial bounds directly in its operator norm.

For the irreducible spin-$s$ representation $V(g)$, normalized Haar measure and Schur orthogonality give, for any $X\in M_d$ with $d=2s+1$,

\[
X=d^2\int_{SU(2)}\operatorname{tr}_d(V(g)^\dagger X)V(g)\,dg,
\]

\[
\int\left|\operatorname{tr}_d(V(g)^\dagger X)\right|^2dg
=\frac{\|X\|_{2,\operatorname{tr}_d}^2}{d^2}.
\tag{19}
\]

Let $Z_R$ be finite-train conjugation and $\iota$ its boundary embedding. Euler-angle factorization and Duhamel's formula imply

\[
\sup_g\|Z_R(V(g))-\iota(V(g))\|_2
\leq C\sum_{\alpha}\|Z_R(S^\alpha)-B^\alpha\|_2.
\]

Combining this with (19) yields

\[
\boxed{
\|Z_R(X)-\iota(X)\|_2
\leq C d\|X\|_2
\sum_\alpha\|Z_R(S^\alpha)-B^\alpha\|_2.
}
\tag{20}
\]

The estimate also holds with an arbitrary spectator algebra on physical sites preceding the train. Indeed the Fourier coefficients in (19) then lie in that spectator algebra, and their squared $L^2$ norm obeys the same orthogonality identity. They commute with the fresh tail, so Cauchy–Schwarz supplies the identical bound. No spectator-dimension factor is needed.

The boundary-spin estimate has the form

\[
\sum_\alpha\|Z_R(S^\alpha)-B^\alpha\|_2
\leq C a e^{-\gamma_aR/2},
\qquad
\gamma_a=\frac{a^2}{4(a^2+\lambda^2)^2},
\tag{21}
\]

with the analogous expression for $(b,\mu)$. Thus the complete auxiliary-matrix error in (20) has only a polynomial factor in $a$.

For the sequential two-carrier embedding, split a buffer of $R$ sites into two halves. First replace the $b$-carrier by its physical approximation on the first half, incurring $O(b e^{-\gamma_bR/4})$. Apply the spectator version of (20) to absorb the $a$ auxiliary factor in the remaining half. The error is $O(a^2b e^{-\gamma_aR/4})$. The $a$ generator itself has its one-carrier bound. Applying the product-group version of (19) to a general matrix on $M_{2a}\otimes M_{2b}$ therefore gives the convenient coarse estimate

\[
\boxed{
\|Z_{ab,R}(X)-\iota_{ab}(X)\|_2
\leq C(1+a+b)^6\|X\|_{\rm op}
e^{-\min(\gamma_a,\gamma_b)R/4}.
}
\tag{22}
\]

The exponent six is not optimized. Its usefulness is polynomial dependence with a controlled range scale; no polynomial expansion of $\mathsf P$ is needed.

Taking the external auxiliary trace gives a physical finite-range approximant with the same norm bound. Conditional expectation onto that interval can only improve the $L^2$ approximation. For the centered primitive (15), (22) supplies

\[
\|\chi_{ab}-\mathbb E_{[x,x+R]}\chi_{ab}\|_2
\leq C a(1+a+b)^6\|\mathsf P_{ab}\|_{m op}
e^{-\min(\gamma_a,\gamma_b)R/4}.
\tag{23}
\]

At fixed labels this is exponential HS quasilocality. When $\lambda=O(a)$ and $\mu=O(b)$, the inverse decay rates grow polynomially in the auxiliary sizes. Weighted range sums inherit polynomial bounds in $a,b$ and the inverse rates.

## Generator domain and contact control

Decompose the centered primitive into increments of its finite-interval conditional expectations. Equation (23) bounds each increment exponentially in physical $L^2$. Converting a range-$R$ increment to susceptibility norm costs at most a factor of order $R^{1/2}$; commuting it with the nearest-neighbor Hamiltonian costs at most one additional factor of order $R$. These weighted sums converge. Hence $\chi_{ab}$ lies in the susceptibility generator domain, and (18) is an equality of full current vectors there.

The bounded primitive also controls physical $L^2$ contact multiplication:

\[
\left\|\frac12\{A,\chi_{ab}\}\right\|_2
\leq a\|\mathsf P_{ab}\|\,\|A\|_2.
\tag{24}
\]

As in [the bounded-density note](operator-density-bound.md), this estimate alone does not control arbitrary label-annihilation multiplicities after quotienting translations. Finite contact calculations or explicit susceptibility Gram contractions must still retain their spatial structure.

## What this identity does and does not optimize

One transformed current has the same norm as the original current, because $\theta_b$ is a translation-covariant tracial isometry. Coherent averaging is different. For a single pair,

\[
\left\|\frac{j_a+\theta_b(j_a)}2\right\|_0^2
=\|j_a\|_0^2-\frac14\|\delta\chi_{ab}\|_0^2.
\tag{25}
\]

For several transformations the complete cross-current Gram is required. Equations (15)–(23) make the candidate gauge exact and quantitatively admissible; they do not prove that any average has $O(a^{-2})$ full-current norm. That question is addressed separately in the two-carrier current calculation. The present two-carrier primitive is not the one-cut Casimir insertion excluded by the earlier parity argument: it lives in the product of two independent sequential boundary algebras and uses the fused spectral-phase derivative.
