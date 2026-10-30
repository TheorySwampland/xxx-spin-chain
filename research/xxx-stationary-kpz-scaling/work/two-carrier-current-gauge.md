# A two-carrier gauge for the full scalar current

Date: 2026-10-29. Status: exact gauge and finite-channel construction, with a controlled one-step asymptotic; not independently reviewed. No numerical computation was performed.

Commuting boundary-spin automorphisms supply an admissible current gauge beyond the excluded single-cut Casimir insertions. Its primitive is an embedded derivative of the fused $R$-matrix phase. Coherent averages of transformed currents remain full microscopic continuity currents of the same extensive scalar charge. The completed [scalar-current tail calculation](scalar-current-tail.md) proves a uniform-in-momentum squared current norm $O((\log a/a)^{1/4})$ for an explicit growing average, including the odd-reflection charge.

For one transformation, the unprojected scalar current has a controlled zero-momentum cross Gram expressed through the exact mixed-spin kernel. Iterated transformations admit an exact finite quantum channel for observables at a fixed cut. The separate tail calculation supplements that local channel with a composite source/detector bound for the spatial sum. The stronger $O(a^{-2})$ current target is not established, but a positive decay power and polynomial locality now are.

## Exact fused-phase primitive

Use shifted auxiliary sizes $a=s+1/2$, $b=t+1/2$, target rapidity $\lambda$, outer-transform rapidity $\mu$, and $\zeta=\lambda-\mu$. The rational intertwiner is

\[
R_{ab}(\zeta)=\sum_{J=|s-t|}^{s+t}
\left[\prod_{u=J+1}^{s+t}\frac{\zeta+iu}{\zeta-iu}\right]P_J,
\]

with unit-spaced products. At a cut $x$, the sequential boundary factors

\[
B_{a,\lambda;x},\qquad
\theta_{a,\lambda}(B_{b,\mu;x})
\]

commute and have the product normalized auxiliary trace. Let $\iota_{ab,x}$ be their joint matrix-algebra embedding. The opposite ordering is related by conjugation with $R_{ab}$, as proved in [the gauge algebra note](two-carrier-gauge-algebra.md).

Define the nonnegative phase derivative

\[
P_{ab}(\zeta):=iR_{ab}(\zeta)^\dagger\partial_\zeta R_{ab}(\zeta),
\]

\[
P_{ab}(\zeta)|_{V_J}
=2\sum_{u=J+1}^{s+t}\frac{u}{\zeta^2+u^2}I,
\qquad
\boxed{\chi_{ab,x}=a\,\iota_{ab,x}(P_{ab}(\zeta)).}
\tag{1}
\]

An arbitrary scalar may be subtracted from $\chi$. Differentiating the finite local RLL identity and applying the common tail embedding gives

\[
\boxed{
\theta_{b,\mu}(q_{a,\lambda;x})-q_{a,\lambda;x}
=\chi_{ab,x}-\chi_{ab,x+1}.
}
\tag{2}
\]

For the continuity convention $\delta q_x=j_{x-1}-j_x$, time intertwining consequently gives

\[
\boxed{
\theta_{b,\mu}(j_{a,\lambda;x})-j_{a,\lambda;x}
=\delta\chi_{ab,x+1}.
}
\tag{3}
\]

The possible spatially constant current difference has zero trace and vanishes by shift ergodicity. Thus this is an exact density gauge with a specified full current, rather than a statement about its conserved projection.

The primitive is Hermitian and bounded. On the useful ray $\lambda=a$, $\mu=0$, its phase sum satisfies $\|P_{ab}\|\leq2$, hence

\[
\|\chi_{ab}-\tau(\chi_{ab})I\|\leq2a.
\tag{4}
\]

For $b\ll a$ the same elementary sum gives $\|\chi\|=O(b)$; for $b\gg a$ it gives $O(a^2/b)$.

The algebra note proves exponential HS tails with polynomial dependence on $a,b$ when the individual boundary decay lengths are polynomial. Its proof expands an arbitrary auxiliary matrix in SU(2) representation matrices and uses group orthogonality, avoiding an exponentially ill-conditioned high-degree interpolation in $J^2$. These tails and their polynomial range moments put $\chi$ in the susceptibility Liouvillian domain.

## Coherent averages are genuine gauges

Let $\Theta=\theta_{b,\mu}$ and write $j_a$ for one chosen target current. For any real coefficients $w_m$ with $\sum_mw_m=1$,

\[
j_a^{(w)}=\sum_mw_m\Theta^m(j_a)
\]

is the current of the similarly averaged density and represents the same extensive charge. For a uniform average over $0\leq m<N$,

\[
j_{a,N}=\frac1N\sum_{m=0}^{N-1}\Theta^m(j_a),
\]

\[
\boxed{
j_{a,N}-j_a=\delta\overline\chi_{ab,N},
\qquad
\overline\chi_{ab,N}
=\frac1N\sum_{\ell=0}^{N-2}(N-1-\ell)\Theta^\ell(\chi_{ab}),
}
\tag{5}
\]

up to the fixed one-site shift in (3). Every finite average is admissible. Automorphisms preserve the operator norm, so $\|\overline\chi\|\leq(N-1)\|\chi\|/2$.

At zero momentum, $\Theta$ is a unitary operator in the susceptibility Hilbert space and fixes the target charge vector. Put

\[
H_m=(j_a,\Theta^m j_a)_0,
\qquad D_a=H_0.
\]

Then the full averaged-current Gram is exactly

\[
\boxed{
\|j_{a,N}\|_0^2
=\frac1{N^2}\left[ND_a+
2\sum_{m=1}^{N-1}(N-m)\operatorname{Re}H_m\right].
}
\tag{6}
\]

This formula identifies the needed static orbit correlations. No time averaging of the physical Hamiltonian has been introduced.

There is polynomial locality control also for a growing finite number of compositions. The completely $L^2$-bounded auxiliary absorption estimate in the algebra note implies the following: if $A$ is supported before a cut $c$, then

\[
\|\theta_b(A)-\mathbb E_{(-\infty,c+R)}\theta_b(A)\|_2
\leq Cb^2e^{-\gamma_bR/2}\|A\|_2,
\tag{6a}
\]

with no factor depending on the size of the spectator interval to the left of $c$. The constants can be enlarged to cover small $b$. Approximate each of $N$ successive transformations with an additional buffer $R/N$ and telescope the errors. Both the automorphism and conditional expectation are $L^2$ contractions, so the total error is at most

\[
CNb^2e^{-\gamma_bR/(2N)}\|A\|_2.
\tag{6b}
\]

Applying the same argument after a finite-range approximation of $\chi_{ab}$ gives a polynomial prefactor in $N,a,b$ and an exponential tail with inverse length at least a constant times $\min(\gamma_a,\gamma_b)/(N+1)$. The weighted sum in (5) loses another polynomial factor only. Thus, on fixed spectral rays, the gauge has polynomial range moments when $N$ grows polynomially with the auxiliary sizes. This does not estimate the current cancellation in (6); it ensures that a future cancellation bound would not be undermined by an uncontrolled exponential locality cost.

## Exact canonical current in the boundary algebra

Write $D_a=\lambda^2+a^2$ only in the formulas of this subsection, and set $c=\lambda/D_a$. The canonical scalar density is

\[
q_{a,\lambda;0}=\frac a{D_a}\boldsymbol\sigma_0\cdot\boldsymbol B_{a,\lambda;1}.
\]

The endpoint identity $T^\dagger q=icq$ from [the slow-current note](slow-charge-current.md) gives the physical continuity current

\[
\boxed{
j_{a,\lambda;0}^{\rm can}
=\ell_{a,\lambda;0}+c\,q_{a,\lambda;1},
\qquad
\ell_{a,\lambda;0}
=\frac{2a}{D_a}\boldsymbol j_0\cdot\boldsymbol B_{a,\lambda;2}.
}
\tag{7}
\]

Here $\boldsymbol j_0$ is the physical vector spin current; $j_a^{\rm can}$ is its scalar charge-current counterpart. The boundary spin in (7) is independent of the two physical bond spins.

At zero momentum the one-site shift of $q$ is irrelevant. With

\[
C_a=\|q_{a,\lambda}\|_0^2
=\frac{a^2(a^2-1/4)}{D_a^2},
\]

one has

\[
\|\ell_a\|_0^2=\frac12C_a,
\qquad (\ell_a,q_a)_0=cC_a,
\qquad
\|j_a^{\rm can}\|_0^2=\left(\frac12+3c^2\right)C_a.
\tag{8}
\]

Because $\Theta q_a=q_a$ in the zero-momentum quotient, the current orbit overlap simplifies exactly to

\[
\boxed{
(j_a^{\rm can},\Theta^m j_a^{\rm can})_0
=(\ell_a,\Theta^m\ell_a)_0+3c^2C_a.
}
\tag{9}
\]

Thus the principal question is the orbit of the explicit bond-current–carrier coupling $\ell_a$.

## One zero-rapidity outer transformation

For $\Theta=\theta_{b,0}$, the spatial sum in $(\ell_a,\Theta\ell_a)_0$ reduces to two contacts. The transformed density is right supported. A physical partial trace over its first two sites vanishes exactly: after those traces, the transformed vector bond current would be an even-time-reversal vector in a single spin-$t$ auxiliary algebra, whereas its rank-one vector sector is time-reversal odd. The fused intertwiner commutes with the remaining scalar auxiliary contraction. Consequently

\[
\tau(\ell_{a,x}\Theta\ell_{a,0})=0
\qquad(x<0\ \text{or}\ x\geq2).
\tag{10}
\]

The nearest contact is $O(b^{-1})$ by the exact one-site spin exchange. The [overlap calculation](two-carrier-current-overlap.md) records the finite trace expressions and the uniform local bound; no growing spatial tail is discarded in this one-step statement.

There is an exact auxiliary trace that evaluates the remaining leading contact. Put $c_a^{\rm spin}=a^2-1/4$ and, on the independent auxiliary product cut, define

\[
O_b^{\alpha\beta}
=\left(-1+\frac1{2b^2}\right)\delta_{\alpha\beta}
+\frac{\{S_b^\alpha,S_b^\beta\}}{b^2}.
\]

Then

\[
\boxed{
\operatorname{tr}_{a,b}
\left[(R_{ab}(\lambda)^\dagger\boldsymbol S_aR_{ab}(\lambda))
\cdot(O_b\boldsymbol S_a)\right]
=c_a^{\rm spin}
-\frac{\lambda^2+a^2}{b^2}\kappa_{ab}(\lambda).
}
\tag{11}
\]

The proof uses the exact rank-one matrix elements between adjacent total auxiliary-spin sectors and the finite phase ratio of $R$; it is given in the overlap note. No semiclassical convergence of the full fused matrix is needed.

Replacing the exact two-physical-site current action by $O_b\boldsymbol j$ costs $O(b^{-1})$ in operator norm. This follows from $\|U_b^\dagger\boldsymbol S_bU_b-\boldsymbol S_b\|=O(1)$ and $[S_b^\alpha/b,S_b^\beta/b]=O(b^{-1})$. Combining (9)–(11), uniformly on a fixed comparable-size ray, gives the full zero-momentum asymptotic

\[
\boxed{
(j_a^{\rm can},\theta_{b,0}j_a^{\rm can})_0
=\|j_a^{\rm can}\|_0^2
-\frac{a^2\kappa_{ab}(\lambda)}{2(\lambda^2+a^2)b^2}
+O(b^{-1}).
}
\tag{12}
\]

## Explicit pair-average improvement

Take $\lambda=a$ and $b/a\to\rho>0$. Let

\[
\gamma(\rho)
=1-2\int_{-1}^1
\frac{1-u^2}{2+\rho^2+2\rho u}\,du.
\tag{13}
\]

The finite kernel in (12) gives

\[
\frac{(j_a^{\rm can},\theta_{b,0}j_a^{\rm can})_0}
{\|j_a^{\rm can}\|_0^2}
\longrightarrow\gamma(\rho),
\qquad \|j_a^{\rm can}\|_0^2\longrightarrow\frac18.
\]

At equal auxiliary sizes,

\[
\gamma(1)=-2+\frac54\log5.
\]

The pair average $j_a^{(2)}=(j_a^{\rm can}+\theta_{b,0}j_a^{\rm can})/2$ is an exact full-current gauge by (2)–(3). Its norm therefore obeys

\[
\boxed{
\frac{\|j_a^{(2)}\|_0^2}{\|j_a^{\rm can}\|_0^2}
\longrightarrow\frac{1+\gamma(\rho)}2.
}
\tag{14}
\]

For $\rho=1$ this is a strict constant-factor improvement. If both auxiliaries diverge while $b/a$ is subsequently made small, $\gamma(\rho)\to-1/3$, giving limiting ratio $1/3$. These conclusions concern the unprojected target charge. They do not supply an $a^{-2}$ rate and should not be transferred automatically to its odd-reflection part.

## An exact finite collision channel

There is a useful reduction for iterating the outer transformation, with a precise limit to its scope. Fix a physical interval $I=[l,c)$ and retain its full matrix algebra together with the target boundary spin at its right endpoint:

\[
\mathcal A_{I,a}=\mathcal M_I\bar\otimes\mathcal B_{a,c}.
\]

The remaining tail factor is $\theta_a(\mathcal M_{[c,\infty)})$. A fresh outer carrier is the independent factor $\theta_a(\mathcal B_{b,c})$. In the product-cut coordinates $S_a,S_b$, the exact exchange relation gives

\[
\theta_b(B_a)=\iota_{ab}(R S_aR^\dagger),
\qquad B_b=\iota_{ab}(R S_bR^\dagger).
\]

Let $W_{I,b}$ be the finite physical–$b$ unitary train. For $Z\in\mathcal A_{I,a}$, the transformed operator is therefore represented by

\[
R W_{I,b}^\dagger(Z\otimes I_b)W_{I,b}R^\dagger.
\]

Tracing the fresh factor defines the finite unital, trace-preserving completely positive channel

\[
\boxed{
\Psi_{I,a|b}(Z)
=\operatorname{tr}_b
\left[R W_{I,b}^\dagger(Z\otimes I_b)W_{I,b}R^\dagger\right].
}
\tag{15}
\]

Let $E_{I,a}$ be conditional expectation onto $\mathcal A_{I,a}$. Commutation of $\theta_a,\theta_b$ maps the complementary tail into its own transformed tail, independent of the fresh carrier and retained factor. Product-trace factorization then gives the exact conditional Markov property

\[
\boxed{
E_{I,a}\theta_b=\Psi_{I,a|b}E_{I,a},
\qquad
E_{I,a}\theta_b^n=\Psi_{I,a|b}^{\,n}E_{I,a}.
}
\tag{16}
\]

In particular, for $X,Y$ in this finite retained algebra,

\[
\tau(X^\dagger\theta_b^nY)
=\operatorname{tr}_{I,a}(X^\dagger\Psi_{I,a|b}^{,n}Y).
\tag{17}
\]

This is an exact finite-algebra channel, not a projection onto just physical spins. For a two-site interval, its SU(2)-scalar operator block has dimension six when $s\geq1$: the total-spin sectors $s-1,s,s+1$ have multiplicities $1,2,1$. At $s=1/2$ the absent $s-1$ sector reduces that dimension to five.

Equation (17) controls the same-site physical $L^2$ overlap of the current in (7), while $H_n$ in (6) also sums translated overlaps. For $n\geq2$, tracing an initial physical interval can leave chirality operators in several fresh auxiliary factors, so the one-step vanishing argument (10) does not extend automatically. The [composite-channel inverse](composite-carrier-gap.md) and [scalar source/detector construction](scalar-current-tail.md) retain this extra channel and bound its complete spatial tail. The local collision channel alone would not suffice.

## Reflection-odd target and the completed power bound

The transport bootstrap requires the odd target $q_-=(q_{a,a}-q_{a,-a})/2$. Put $q_+=(q_{a,a}+q_{a,-a})/2$ and $c=1/(2a)$. Its canonical current is

\[
j_-=\ell_-+c q_+.
\]

Every outer transformation fixes both charge vectors in the zero-momentum quotient, so

\[
\boxed{
(j_-,\theta_b^n j_-)_0
=(\ell_-,\theta_b^n\ell_-)_0
+2c^2\|q_-\|_0^2+c^2\|q_+\|_0^2.
}
\tag{18}
\]

The direct odd-sector overlap includes cross terms between target rapidities $+a$ and $-a$. Their static overlap remains of order one as $a\to\infty$; they cannot be discarded or obtained by halving the unprojected answer. Evaluating them is unnecessary for the established upper bound: first construct the small full-current gauge of the unprojected charge, then reflect the completed density and project onto its odd part. The corresponding current is its even-reflection projection, with the bond-origin shift, and its supremum fiber norm cannot increase.

Specifically, the scalar-current tail note proves

\[
\sup_k\|j_{a,N}(k)\|_k^2
\leq C\left[N^{-1}+\frac{N^3\log(2aN)}a\right],
\qquad 2\leq N\leq\sqrt a.
\]

Choosing $N\asymp(a/\log a)^{1/4}$ and projecting afterwards gives $D_{a,-}/C_{a,-}\leq C_\gamma a^{-\gamma}$ for every $\gamma<1/4$. The [gauge-locality note](scalar-gauge-locality.md) records the operator, fiber, primitive, and range-moment bounds needed to use this result in a transport trial. These are full-current estimates obtained without a conserved-current projection or physical-time averaging. Their implications for the original spin profile still require the separate transport argument.
