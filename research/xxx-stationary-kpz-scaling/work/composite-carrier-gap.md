# A polynomial inverse bound for the composite carrier channel

Date: 2026-10-29. Status: analytic finite-channel and operator-absorption proof, not independently reviewed. No numerical computation was performed.

The spatial channel of $n$ equal zero-rapidity carriers has no nontrivial fixed auxiliary algebra. More quantitatively, its resolvent on centered auxiliary matrices obeys

\[
\boxed{
\sup_{k\in\mathbb R}
\left\|(I-e^{ik}\mathcal E_n)^{-1}\right\|_{\mathbf1^\perp,\,2\to2}
\leq C a^2n^2\log(2an).
}
\tag{1}
\]

The proof uses finite-spin auxiliary absorption and contractivity, rather than assuming a primitive channel or a one-step Hermitian gap. Although the raw absorption prefactor is exponential in $n$, summing the powers costs its logarithm. This yields the polynomial bound in (1).

For the vector-current source identified in [the iterated-current calculation](iterated-current-gauge.md), direct absorption of its matrix-product formula sharpens the entire absolute offsite correlation tail to

\[
\boxed{
\sum_{x\geq2}|C_n(x)|
\leq C\frac{n^3\log(2an)}{a^2},
\qquad 2\leq n\leq a.
}
\tag{2}
\]

This estimate is uniform in the spatial Fourier phase and removes the unresolved growing-iteration tail bound in that construction. A weaker $Cn^4\log(2an)/a^2$ estimate holds without the restriction $n\leq a$. The resulting physical transport estimates are developed in the linked note; no physical-time Markov approximation is used here.

## Channel and common train

Let $s=a-1/2$, $a\geq1$, and take $n$ independent spin-$s$ auxiliary factors. Their Hilbert-space dimension is $d^n$, with $d=2a$, and their reference state is normalized product trace. At a physical qubit $x$, put

\[
U_{i,x}=\frac{\frac12+\boldsymbol\sigma_x\cdot\boldsymbol S_i}{a},
\qquad i=1,\ldots,n.
\]

Every $U_{i,x}$ is a Hermitian unitary. Define one composite physical-site interaction and its auxiliary channel by

\[
V_n=U_n\cdots U_1,
\qquad
\boxed{
\mathcal E_n(X)
=\operatorname{tr}_{1/2}\bigl[V_n^\dagger(I\otimes X)V_n\bigr].
}
\tag{3}
\]

It is unital, trace preserving, and completely positive. Schwarz's inequality therefore makes it an $L^2$ contraction; it preserves the centered subspace $\mathbf1^\perp$.

For $R$ physical sites, define

\[
W_{i,R}=U_{i,1}\cdots U_{i,R},
\qquad
Z_{n,R}(X)
=(W_{n,R}\cdots W_{1,R})^\dagger
X(W_{n,R}\cdots W_{1,R}).
\tag{4}
\]

Factors with different physical sites and different auxiliary labels commute. Rearranging the rows into columns therefore identifies physical partial trace of (4) with the channel power:

\[
\boxed{
\operatorname{tr}_{[1,R]} Z_{n,R}(X)=\mathcal E_n^R(X).
}
\tag{5}
\]

The [half-chain tensor decomposition](boundary-spin-transform.md) gives a trace-preserving physical embedding of the entire auxiliary product algebra,

\[
\iota_n:M_d^{\otimes n}\longrightarrow\mathcal M_{[1,\infty)},
\qquad
\boxed{\iota_n(S_i^\alpha)=\theta_a^{,i-1}(B_a^\alpha).}
\tag{6}
\]

The factors on the right commute and have product normalized trace. This is an embedding of every auxiliary matrix, not merely a statement about the total auxiliary spin. We next quantify convergence of the finite common train to this embedding.

## Complete one-carrier absorption

The one-carrier boundary construction gives, at zero rapidity,

\[
\sum_\alpha\|Z_{1,R}(S^\alpha)-B_a^\alpha\|_2
\leq Ca e^{-\gamma_aR/2},
\qquad \gamma_a=\frac1{4a^2}.
\tag{7}
\]

The inverse length follows from the absolute spectral bound on the relevant density transfer, including its possible negative eigenvalues; see [the joint boundary law](joint-boundary-spin-law.md#uniform-removal-of-the-auxiliary-endpoint).

It is important to extend (7) to arbitrary auxiliary matrices without expanding them as high-degree polynomials in spin generators. For the irreducible SU(2) representation $D_s(g)$, Schur orthogonality gives

\[
X=d^2\int_{SU(2)}\operatorname{tr}_d(D_s(g)^\dagger X)D_s(g)\,dg,
\]

\[
\int\left|\operatorname{tr}_d(D_s(g)^\dagger X)\right|^2dg
=d^{-2}\|X\|_2^2.
\tag{8}
\]

Every representation matrix can be written as a spin rotation with a uniformly bounded angle. Duhamel's formula for exponentials, or a fixed Euler-angle factorization, transfers (7) to these rotations with a constant independent of $a$. Applying (8) and Cauchy–Schwarz then proves

\[
\boxed{
\|Z_{1,R}(X)-\iota_1(X)\|_2
\leq Ca^2e^{-\gamma_aR/2}\|X\|_2.
}
\tag{9}
\]

The same bound holds with any spectator algebra on sites preceding the fresh train, and with external spectator auxiliary factors. In (8) the coefficients become spectator-valued. Their integrated squared $L^2$ norm obeys the same orthogonality identity, and they commute with the fresh tail. No spectator-dimension factor appears.

A useful equivalent formulation concerns a physical input $A$ supported on the first $m$ sites. After the finite unitary prefix, it is a spectator-valued matrix of the remaining auxiliary spin with the same $L^2$ norm. Applying (9) to the remaining tail gives

\[
\boxed{
\|W_{1,R}^\dagger A W_{1,R}-\theta_a(A)\otimes I\|_2
\leq Ca^2e^{-\gamma_a(R-m)/2}\|A\|_2,
\quad R\geq m.
}
\tag{10}
\]

The constant is independent of the length $m$. Conditional expectation gives a physical finite-range approximation with no larger $L^2$ norm and with the same tail bound.

## Composite generator absorption

Fix one initial generator $S_i^\alpha$. Rows with labels greater than $i$ commute with this input and cancel in (4). Its remaining finite transformation is the sequential action of at most $i\leq n$ rows.

For $R\geq2n$, choose $L=\lfloor R/n\rfloor$. Approximate the innermost carrier by its physical conditional expectation on the first $L$ sites. Next apply the preceding row and truncate after one additional $L$-site buffer. Continue until all relevant rows have been applied. Each intermediate physical approximation has $L^2$ norm at most $\|S_i^\alpha\|_2\leq a$: the unitary train and its limiting automorphism are isometries, and the truncations are conditional expectations.

At each stage, (10) compares the finite row with its infinite limit, and its conditional-expectation version compares that limit with the next physical truncation. The available fresh buffer is at least $L$. Every error is bounded by $Ca^3e^{-\gamma_aL/2}$ and is propagated by an isometry or contraction through the remaining stages. Therefore the errors add; no factor $C^n$ is produced. Comparing both the finite composite train and its limiting sequential embedding with the same physical approximant proves

\[
\boxed{
\|Z_{n,R}(S_i^\alpha)-\iota_n(S_i^\alpha)\|_2
\leq Cna^3e^{-\gamma_aR/(4n)}.
}
\tag{11}
\]

The floor is absorbed because $L\geq R/(2n)$ for $R\geq2n$. For $R<2n$, the trivial bound $2a$ proves the same statement after enlarging the absolute constant. Thus (11) holds for every $R\geq0$.

## Entire auxiliary algebra

Let

\[
V(\boldsymbol g)=\bigotimes_{i=1}^n D_s(g_i),
\qquad \boldsymbol g\in SU(2)^n.
\]

Product-group orthogonality gives the exact analogue of (8):

\[
X=d^{2n}\int\operatorname{tr}_{d^n}(V(\boldsymbol g)^\dagger X)
V(\boldsymbol g)\,d\boldsymbol g,
\]

\[
\int\left|\operatorname{tr}_{d^n}(V(\boldsymbol g)^\dagger X)\right|^2
d\boldsymbol g=d^{-2n}\|X\|_2^2.
\tag{12}
\]

Apply the rotation Duhamel bound to (11), then telescope the $n$ unitary representation factors. Their operator norms are one, so the rotation-product error is bounded by $Cn^2a^3e^{-\gamma_aR/(4n)}$. Equation (12) supplies one factor $d^n$. Consequently, for every auxiliary matrix $X$,

\[
\boxed{
\|Z_{n,R}(X)-\iota_n(X)\otimes I\|_2
\leq K_{a,n}e^{-\beta_{a,n}R}\|X\|_2,
}
\tag{13}
\]

\[
K_{a,n}=C_{\rm abs}n^2a^3(2a)^n\geq1,
\qquad
\beta_{a,n}=\frac1{16a^2n}.
\tag{14}
\]

The universal constant $C_{\rm abs}$ can be increased once to cover all small parameters. The exponential auxiliary dimension appears only in this prefactor, not in the decay length.

## Fixed algebra and contraction envelope

Take conditional expectation of (13) onto the external auxiliary algebra by tracing all physical sites. Equation (5) gives $\mathcal E_n^R(X)$ from the finite train. Trace preservation of $\iota_n$ gives $\operatorname{tr}_{d^n}(X)I$ from its limit. Conditional expectation is an $L^2$ contraction, so

\[
\|\mathcal E_n^R-P\|_{2\to2}
\leq K_{a,n}e^{-\beta_{a,n}R},
\qquad P(X)=\operatorname{tr}_{d^n}(X)I.
\]

Both $\mathcal E_n$ and its restriction to centered matrices are contractions. Therefore

\[
\boxed{
\|\mathcal E_n^R-P\|_{2\to2}
\leq\min\{1,K_{a,n}e^{-\beta_{a,n}R}\}.
}
\tag{15}
\]

It follows immediately that the fixed algebra is exactly the scalars and there are no other peripheral eigenvalues. In particular,

\[
\rho(\mathcal E_n|_{\mathbf1^\perp})
\leq e^{-1/(16a^2n)}.
\tag{16}
\]

This proves the required irreducibility consequence on the complete auxiliary algebra, including the actual current-source sector. It does not rely on a conjectured Yangian irreducibility or on diagonalizing the exponentially large channel.

## Summing the powers

Put $T=\mathcal E_n|_{\mathbf1^\perp}$. The decreasing function $f(t)=\min(1,K e^{-\beta t})$ satisfies

\[
\sum_{R=0}^\infty f(R)
\leq1+\int_0^\infty f(t)\,dt
=1+\frac{1+\log K}{\beta}.
\]

Hence, uniformly for every real Fourier phase $k$,

\[
\boxed{
\left\|(I-e^{ik}T)^{-1}\right\|
\leq\sum_{R\geq0}\|T^R\|
\leq S_{a,n}:=1+16a^2n[1+\log K_{a,n}].
}
\tag{17}
\]

Since

\[
\log K_{a,n}
=\log C_{\rm abs}+2\log n+3\log a+n\log(2a),
\]

equation (17) is precisely the polynomial bound (1). Using $K$ itself instead of the contractive envelope would give an unnecessary exponential loss.

Weighted sums of the powers are also polynomially bounded: for each fixed nonnegative integer $m$, integrating $t^mf(t)$ gives a bound of order
$\beta^{-m-1}(1+\log K)^{m+1}$, up to a constant depending on $m$. This can control a finite number of spatial moments of the channel tail if needed.

## Application to the actual current source

Let $C^z=\sum_{i=1}^nS_i^z$, let all probe rapidities vary together, and define the centered vector source

\[
Q_n=\left.\frac12\partial_\lambda\mathcal E_n(C^z)\right|_{\lambda=0}.
\tag{18}
\]

The [iterated-current marker calculation](iterated-current-gauge.md) gives, for the offsite physical-current overlap,

\[
C_n(x)=-\langle\Pi Q_n\Pi,\mathcal E_n^{x-2}Q_n\rangle,
\qquad x\geq2,
\tag{19}
\]

where $\Pi$ reverses probe order. Both source and detector are centered, and $\Pi$ preserves the product trace and the $L^2$ norm.

The exact source norm is

\[
\|Q_n\|_2^2
=\frac{2c_a^2}{9a^8}
\sum_{r=0}^{n-2}(r+1)t_a^r,
\qquad
c_a=a^2-\frac14,
\quad
t_a=1-\frac4{3a^2}+\frac1{3a^4}.
\tag{20}
\]

The sum is empty when $n=1$. Since $0\leq t_a<1$ and $1-t_a=4c_a/(3a^4)$,

\[
\boxed{
\|Q_n\|_2^2
\leq\min\left\{\frac{c_a^2n(n-1)}{9a^8},\frac18\right\}
\leq\frac{n^2}{9a^4}.
}
\tag{21}
\]

Combining (15), (17), and (19), without using any sign cancellation in the tail, proves

\[
\boxed{
\sum_{x\geq2}|C_n(x)|
\leq\|Q_n\|_2^2S_{a,n}
\leq C\frac{n^4\log(2an)}{a^2}.
}
\tag{22}
\]

The same absolute bound controls its spatial Fourier sum for every momentum. Thus the finite-iteration approximation may be used uniformly in momentum once its finitely many contact terms are included. The estimate concerns the exact source and detector; it is not a claim that arbitrary auxiliary operators have small norm.

## Sharper absorption of the actual source

The factor $(2a)^n$ in (13) is needed for arbitrary auxiliary matrices, but not for the particular current source. Its exact matrix-product formula is

\[
\boxed{
Q_n^\alpha
=-\frac14\sum_{1\leq\ell<j\leq n}
\left(A_1\cdots A_{\ell-1}A'_\ell
A_{\ell+1}\cdots A_{j-1}v_j\right)^\alpha,
}
\tag{22a}
\]

with empty products equal to the identity and

\[
(A_i)^{\alpha\beta}
=\left(1-\frac{2c_a}{a^2}\right)\delta_{\alpha\beta}
+\frac{\{S_i^\alpha,S_i^\beta\}}{a^2},
\]

\[
(A'_i)^{\alpha\beta}
=-\frac2{a^2}\epsilon_{\alpha\beta\gamma}S_i^\gamma,
\qquad v_i^\alpha=\frac{2S_i^\alpha}{a^2}.
\tag{22b}
\]

These are matrices and columns in a three-dimensional vector index. Their operator norms, including that index, have simple exact bounds. If $J_{(1)}$ is the Cartesian spin-one generator and $K=J_{(1)}\cdot S_i$, then

\[
A_i=I-\frac{2K^2+K}{a^2}.
\]

The eigenvalues of $K$ on total spin $s+1,s,s-1$ are $s,-1,-s-1$. Thus the corresponding eigenvalues of $A_i$ are

\[
-1+\frac1a,\qquad 1-\frac1{a^2},\qquad -1-\frac1a.
\]

The last sector is absent at $s=1/2$. Consequently

\[
\boxed{
\|A_i\|\leq1+\frac1a,
\qquad \|A'_i\|\leq\frac3a,
\qquad \|v_i\|\leq\frac2a.
}
\tag{22c}
\]

Apply the two embeddings $Z_{n,R}$ and $\iota_n$ entrywise to these matrices. The generator error (11) and the polynomial definitions give

\[
\|Z_{n,R}(A_i)-\iota_n(A_i)\|_2
\leq Cna^2e^{-\beta R},
\]

\[
\|Z_{n,R}(A'_i)-\iota_n(A'_i)\|_2
+\|Z_{n,R}(v_i)-\iota_n(v_i)\|_2
\leq Cna e^{-\beta R},
\tag{22d}
\]

where $\beta=1/(16a^2n)$, and finite-dimensional vector-index factors are absorbed into $C$. Both embeddings are $*$-homomorphisms, so the other factors retain the operator bounds (22c).

Telescope one product in (22a). Replacing an ordinary $A$ factor costs at most
$Cna^2e^{-\beta R}\cdot(3/a)(2/a)e^{n/a}$; there are at most $n$ such replacements. Replacing $A'$ or $v$ costs no more. Each pair $(\ell,j)$ therefore contributes at most $Cn^2e^{n/a}e^{-\beta R}$, and there are at most $n^2/2$ pairs. This proves the source-specific absorption estimate

\[
\boxed{
\|Z_{n,R}(Q_n)-\iota_n(Q_n)\|_2
\leq Cn^4e^{n/a}e^{-\beta R}.
}
\tag{22e}
\]

No basis expansion of the full auxiliary matrix algebra occurs in this step.

For $2\leq n\leq a$, the exact norm in (20) has the lower bound

\[
\boxed{\frac{n}{5a^2}\leq\|Q_n\|_2\leq\frac{n}{3a^2}.}
\tag{22f}
\]

To check the lower bound, use $c_a/a^2\geq15/16$ for $a\geq2$, Bernoulli's inequality
$t_a^{n-2}\geq1-4(a-2)/(3a^2)\geq5/6$, and
$\sum_{r=0}^{n-2}(r+1)=n(n-1)/2\geq n^2/4$.

Taking physical trace in (22e), dividing by (22f), and combining with channel contractivity now gives

\[
\boxed{
\|\mathcal E_n^RQ_n\|_2
\leq\|Q_n\|_2
\min\{1,K^Q_{a,n}e^{-\beta R}\},
\qquad K^Q_{a,n}\leq Ca^2n^3,
\quad 2\leq n\leq a.
}
\tag{22g}
\]

The factor $e^{n/a}$ is bounded by $e$ in this regime. Summing the envelope costs only $\log K^Q=O(\log(2an))$, rather than $O(n\log a)$. Hence, uniformly in $k$,

\[
\|(I-e^{ik}\mathcal E_n)^{-1}Q_n\|_2
\leq Ca^2n\log(2an)\|Q_n\|_2,
\]

\[
\boxed{
\sum_{x\geq2}|C_n(x)|
\leq Ca^2n\log(2an)\|Q_n\|_2^2
\leq C\frac{n^3\log(2an)}{a^2}.
}
\tag{22h}
\]

This is a bound for the actual source orbit. It is not asserted as an improved operator-norm inverse bound on the entire centered auxiliary algebra, or on every vector in the source's cyclic span.

## Distinction from a Hermitian one-step gap

The channel need not be normal. Equations (16)–(17) therefore should not be replaced by the unsupported statement $\operatorname{Re}(I-T)\geq\beta I$.

A genuine but weaker coercive estimate follows if desired. Let

\[
R_0=\left\lceil\beta^{-1}\log(2K)\right\rceil.
\]

Then $\|T^{R_0}\|\leq1/2$. Telescoping and contractivity give

\[
\frac12\|X\|\leq\|X-T^{R_0}X\|
\leq R_0\|(I-T)X\|,
\]

while $\|(I-T)X\|^2\leq2\operatorname{Re}\langle X,(I-T)X\rangle$. Hence

\[
\operatorname{Re}\langle X,(I-T)X\rangle
\geq\frac{\|X\|^2}{8R_0^2}.
\tag{23}
\]

This loses an extra power of the relaxation length and is unnecessary for (22). The direct sum of channel powers is the sharper tool for the current-tail pairing.

## Scope

The channel is a spatial transfer channel of independent sequential auxiliary carriers. Its contractivity and its mixing estimate are exact equilibrium statements. They do not replace the Hamiltonian dynamics by a classical Markov process.

The proof supplies the growing-$n$ control missing from the iterated-current construction, excludes a hidden conserved auxiliary obstruction, and retains polynomial dependence on both $n$ and $a$. Combining it with the exact current contacts and primitive norm gives the power-law transport upper bounds in the linked iterated-current note. The stationary KPZ exponent and profile remain a separate unresolved dynamical question.
