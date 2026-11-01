# The radial-step current Gram and its Euler corrector cost

Date: 2026-11-01. Status: analytic finite-displacement covariance and exact corrector reduction, not independently reviewed. No numerical computation was performed.

The normalized current of a centered radial step has a logarithmically divergent susceptibility norm as the displacement tends to zero. Its exact Gram can nevertheless be evaluated, and the rectangle identity gives an iterative corrector with a useful cancellation of the displacement in its Euler-scale cost. The corrected density costs $N^{-1}\sum R_j^2$, rather than $\epsilon^{-1}N^{-1}\sum R_j^2$.

The missing estimate is a uniform contraction of the transformed residual on the shrinking momentum window. The fixed-displacement range-closure theorem alone does not supply it. A local ordinary-$L^2$ large-carrier expansion, proved below with its displacement dependence retained, is input to that question but is not itself a susceptibility estimate.

## Gaussian physical-coordinate current

Use the continuum carrier transformations from [the Euler theorem](continuum-carrier-drift.md), with physical white-noise density $q=\dot W$ and

\[
b_\xi=2\xi N_{\xi,0},\qquad
v_\xi=\frac{4\xi^2}{3},\qquad
T_\xi q-q=-\partial_u b_\xi.
\tag{1}
\]

The component susceptibility norm has $\|q^\alpha\|_0^2=1$. Let $\eta=1+\epsilon$, $0<\epsilon\leq1/2$, and define

\[
U_\epsilon=T_\eta T_1^{-1},\qquad
J_\epsilon=T_1^{-1}(b_\eta-b_1),
\]

\[
j_\epsilon=J_\epsilon/\epsilon,\qquad
v_\epsilon=\frac{v_\eta-v_1}{\epsilon}=\frac43(\eta+1),
\qquad
D_\epsilon=j_\epsilon-v_\epsilon q.
\tag{2}
\]

Thus $U_\epsilon q-q=-\epsilon\partial_u j_\epsilon$. The index-chain velocity is $v_\epsilon/v_1=2+\epsilon$; the factor $v_1=4/3$ is the physical-to-index length conversion already proved in [the chiral Euler source note](chiral-euler-source.md).

## Exact mixed carrier covariance

For two radii $\xi,\zeta$, put

\[
m_{\xi\zeta}=\mathbb E[N_\xi\cdot N_\zeta].
\]

The stationary relative-angle law in [the joint-carrier construction](joint-boundary-spin-law.md) gives, for distinct radii,

\[
\boxed{
m_{\xi\zeta}
=\frac{\xi^2+\zeta^2}{2\xi\zeta}
-\frac{(\xi^2-\zeta^2)^2}{8\xi^2\zeta^2}
\log\frac{(\xi+\zeta)^2}{(\xi-\zeta)^2}.
}
\tag{3}
\]

The continuous diagonal value is one. The one-carrier drift equation gives conditional rank-one decay. Hence for $u\geq0$,

\[
\mathbb E[N_\xi^\alpha(u)N_\zeta^\beta(0)]
=\frac{\delta_{\alpha\beta}}3m_{\xi\zeta}e^{-u/\xi^2},
\]

with $e^{u/\zeta^2}$ for $u\leq0$. Integration proves the full susceptibility kernel

\[
\boxed{
(b_\xi^\alpha,b_\zeta^\beta)_0
=\delta_{\alpha\beta}\frac{4\xi\zeta(\xi^2+\zeta^2)}3m_{\xi\zeta}.
}
\tag{4}
\]

In particular $\|b_\xi^\alpha\|_0^2=8\xi^4/3$. The physical spin contact is $(q^\alpha,b_\xi^\beta)_0=\delta_{\alpha\beta}v_\xi$. These are integrated spatial covariances, not merely same-cut moments.

Set

\[
L_\eta=\log\frac{(\eta+1)^2}{(\eta-1)^2}.
\]

Since $T_1$ is unitary and fixes $q$ in susceptibility, equations (2)–(4) give

\[
\boxed{
\|J_\epsilon^\alpha\|_0^2
=\frac{(\eta^2-1)^2}{3}
\left[4+\frac{\eta^2+1}{\eta}L_\eta\right],
\qquad
(q^\alpha,J_\epsilon^\alpha)_0=\frac43(\eta^2-1).
}
\tag{5}
\]

The conserved-spin subtraction therefore has the exact norm

\[
\boxed{
\|D_\epsilon^\alpha\|_0^2
=(\eta+1)^2
\left[\frac{\eta^2+1}{3\eta}L_\eta-\frac49\right]
=\frac{16}{3}\log(2/\epsilon)+O(1).
}
\tag{6}
\]

Thus spatial susceptibility does not cancel the instantaneous radial tangent's logarithm.

The untransformed cut vector $a_\epsilon=(b_\eta-b_1)/\epsilon$ has the simpler ordinary moment

\[
\boxed{
\mathbb E|a_\epsilon^\alpha|^2
=\frac{(\eta+1)^2}{3\eta}L_\eta.
}
\tag{7}
\]

Ordinary and susceptibility norms are different; their leading coefficients in (6) and (7) must not be interchanged.

## Momentum dependence before spin subtraction

With Fourier convention $\int e^{-iku}\mathbb E[b_\xi(u)b_\zeta(0)]\,du$, the mixed kernel is

\[
K_{\xi\zeta}(k)
=\frac{4\xi\zeta m_{\xi\zeta}}3
\left[\frac{\xi^2}{1+ik\xi^2}
+\frac{\zeta^2}{1-ik\zeta^2}\right].
\tag{8}
\]

The unitary $T_1^{-1}$ preserves every physical momentum fiber. Consequently

\[
\begin{aligned}
\|J_\epsilon^\alpha(k)\|^2
={}&\frac43(\eta^2-1)
\left[\frac{\eta^2}{1+k^2\eta^4}-\frac1{1+k^2}\right]\\
&+\frac{(\eta^2-1)^2L_\eta}{3\eta}
\left[\frac{\eta^2}{1+k^2\eta^4}+\frac1{1+k^2}\right].
\end{aligned}
\tag{9}
\]

For fixed bounded momentum sets, the normalized leading logarithm is

\[
\frac{\|J_\epsilon^\alpha(k)\|^2}{\epsilon^2\log(2/\epsilon)}
\longrightarrow\frac{16}{3(1+k^2)}.
\tag{10}
\]

In particular the divergence is present throughout the small momentum region, rather than being a removable contact at a single momentum. Formula (9) also gives the uniform bound $\|J_\epsilon(k)/\epsilon\|\leq C\sqrt{\log(e/\epsilon)}$ for all real $k$.

## A large-carrier expansion retaining the displacement

At a single physical cut, write $m=N_R$ and $O_m=2mm^{\mathsf T}-I$. The exact same-input companion relation is

\[
T_RN_\xi=O_{\xi N_\xi-Rm}N_\xi,
\qquad
O_d=2dd^{\mathsf T}/|d|^2-I.
\tag{11}
\]

For $R\geq4$ and $1\leq\xi\leq3/2$, define

\[
E_R(\xi,n,m)=O_{\xi n-Rm}n-O_mn.
\]

The denominator in (11) is at least $(R-3/2)^2$. Differentiating this rational expression in $\xi$ and in its unit-vector argument $n$ gives the uniform bounds

\[
|E_R|+|\partial_\xi E_R|+\|\nabla_n E_R\|\leq C/R.
\tag{12}
\]

Subtract the two carrier labels before estimating. Equations (11)–(12) imply pointwise

\[
|T_Ra_\epsilon-O_ma_\epsilon|
\leq\frac C R\left(1+\frac{|N_\eta-N_1|}{\epsilon}\right).
\]

The exact coalescing angle law gives $\mathbb E|N_\eta-N_1|^2\leq C\epsilon^2\log(e/\epsilon)$. Hence

\[
\boxed{
\|T_Ra_\epsilon-O_{N_R}a_\epsilon\|_{L^2}
\leq\frac{C\sqrt{\log(e/\epsilon)}}R.
}
\tag{13}
\]

The bound is uniform in the small displacement and avoids the incorrect separate-label loss $1/(\epsilon R)$. It is an ordinary same-cut estimate. The slow carrier is correlated with $a_\epsilon$, and its spatial dependence extends over length $R^2$. Equation (13) therefore does not justify replacing it by an independent uniform rotation inside a susceptibility pairing. The remote source and detector terms remain essential.

## Exact iterated rectangle corrector

The commuting transformations obey the density rectangle relation

\[
(I-T_R)b_\xi=(I-T_\xi)b_R.
\]

Subtract $\xi=1$ from $\xi=\eta$ and conjugate by $T_1^{-1}$. In susceptibility, where every $T_R$ fixes $q$, this gives

\[
\boxed{(I-T_R)D_\epsilon=(I-U_\epsilon)b_R/\epsilon.}
\tag{14}
\]

For arbitrary positive probe radii $R_0,\ldots,R_{k-1}$, put

\[
M_R=\frac{I+3T_R}{4},\qquad
P_0=I,\qquad P_j=M_{R_{j-1}}\cdots M_{R_0},
\qquad D_{\epsilon,k}=P_kD_\epsilon.
\]

Every $M_R$ is a contraction and commutes with $U_\epsilon$. Telescoping (14) yields

\[
\boxed{
D_\epsilon-D_{\epsilon,k}=(I-U_\epsilon)C_{\epsilon,k},
\qquad
C_{\epsilon,k}=rac3{4\epsilon}\sum_{j=0}^{k-1}P_jb_{R_j}.
}
\tag{15}
\]

The same construction holds at nonzero momentum if the spin subtraction is retained in (14) together with its exact continuity correction. An especially simple fiber formulation is to first apply (15) to the uncentered current and absorb the spin part into the scalar comparison phase; the zero-momentum identity alone should not be substituted without that correction. The following cost estimate concerns the displayed carrier primitive itself, independently of how that correction is organized.

Equation (8) gives $\|b_R^\alpha(k)\|^2=8R^4/[3(1+k^2R^4)]$. Thus

\[
\boxed{
\epsilon\|C_{\epsilon,k}(p/N)\|
\leq C\sum_{j<k}R_j^2
}
\tag{16}
\]

uniformly in physical momentum. Here the subscript $k$ on $C$ counts iterations, while $p/N$ is its momentum argument.

At the Euler momentum $p/N$, the density continuity equation contains the factor $\epsilon p/N$. A primitive in (15) therefore enters the corrected spin density multiplied by $\epsilon/N$. Its cost is bounded by

\[
\boxed{\frac C N\sum_{j<k}R_j^2.}
\tag{17}
\]

There is no additional factor $\epsilon^{-1}$ in (17). The number of steps $m\asymp N/\epsilon$ cancels the displacement only in the residual term, while the coboundary term telescopes to its endpoint primitive. Phase corrections add the same order because $m|1-e^{-i\epsilon v_\epsilon p/N}|$ stays bounded on compact $p$ and scaled time sets. The usual scalar phase Taylor error is $O(\epsilon/N)$.

This cost observation does not bound the nonzero-momentum residual or the spin-subtraction correction mentioned after (15). A complete uniform Euler argument must control both on the chosen diagonal.

## What a quantitative contraction must add

The existing weak limit $T_R\rightharpoonup-I/3+(4/3)P_q$ implies, for each fixed susceptibility vector $D\perp q$,

\[
\|M_RD\|_0^2
=\frac58\|D\|_0^2+\frac38\operatorname{Re}(D,T_RD)_0
\longrightarrow\frac12\|D\|_0^2.
\tag{18}
\]

For each fixed displacement this can be iterated with sufficiently large, successively chosen radii. Since (6) is only logarithmic, a uniform contraction factor below one would need only $O(\log\log(1/\epsilon))$ iterations to remove that initial size. To make this useful at the simultaneous Euler limit, however, the radii must satisfy a compatible bound such as $\sum_jR_j^2=o(N)$, and the contraction must persist after the preceding transformations and on physical momenta of order $N^{-1}$.

Neither (18) nor the same-cut estimate (13) supplies those uniform requirements. In particular, discarding the remote susceptibility tail would turn the physical spin into a false contracting vector, contradicting its exact conservation. The exact Gram, displacement-uniform local expansion and primitive cost above isolate the quantities needed for a quantitative extension; they do not establish the continuous chiral Euler limit or the KPZ profile.
