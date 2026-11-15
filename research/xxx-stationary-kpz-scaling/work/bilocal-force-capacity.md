# A three-spin force capacity for bilocal area sources

Date: 2026-11-15. Status: analytic projection and discrete trace bound, not independently reviewed. No numerical computation was performed.

Every bounded-norm bilocal Yangian source retaining a nonzero cubic spin contact has an instantaneous complementary force of order at least $N^{-1}$. The obstruction is already visible in bounded-degree multilinear three-spin observables; it does not rely on the logarithmic divergence of the full current. Optimizing the entire finite-support antisymmetric kernel cannot lower this force to $N^{-3/2}$ while preserving bounded source norm and nonzero cubic contact.

The statement concerns a static bilocal source and its weakly defined instantaneous derivative. It is not a lower bound on the force after the actual chiral filter. That filter mixes spin polynomial sectors and may suppress the sector evaluated here.

## Bilocal source and retained residual

Use the unit-clock selected Ishimori field, iid uniform unit spins, and the inner product $\langle F,H\rangle=\mathbb E[F\cdot H]/3$. For a real finite-support antisymmetric kernel $K_{ij}=-K_{ji}$, $K_{ii}=0$, define

\[
Y[K]=\sum_{i<j}K_{ij}n_i\times n_j,
\qquad \mathcal Y_N[K]=-{6\over N}Y[K],
\]

\[
c_k=K_{k-1,k},\qquad
\Delta K_{kl}=K_{k-1,l}-K_{k,l},
\qquad
G_k={n_{k-1}\times n_k\over1+n_{k-1}\cdot n_k}.
\tag{1}
\]

The exact [Yangian derivative identity](invariant-spin-projection.md) is

\[
AY[K]=\sum_k(c_k-c_{k+1})n_k+R[K],
\]

\[
R[K]=\sum_k\sum_{l\notin\{k-1,k\}}
\Delta K_{kl}G_k\times n_l.
\tag{2}
\]

Write $\mathcal R_N[K]=-6R[K]/N$ for the normalized residual. It belongs to every $L^p$, $p<2$, for each fixed finite kernel. Pair orthogonality gives the exact source norm

\[
\|\mathcal Y_N[K]\|_2^2={8\over N^2}M(K),
\qquad M(K)=\sum_{i<j}K_{ij}^2.
\tag{3}
\]

Let $\Pi_3$ denote the projection onto the finite-dimensional space spanned by functions that are linear in each of three distinct spin coordinates and independent of all other coordinates in the kernel support and its nearest-neighbor enlargement. For an $L^p$ force the projection is defined by its pairings with bounded basis functions. Thus $\Pi_3R[K]$ is meaningful even though $R[K]$ need not belong to $L^2$. Different unordered triples give orthogonal subspaces.

## The complete multilinear projection

For independent uniform spins $a,b$, rotational covariance and the elementary contact

\[
\mathbb E\left[{a\times b\over1+a\cdot b}\cdot(a\times b)\right]=1,
\qquad \mathbb E|a\times b|^2={2\over3},
\]

give the projection onto functions linear in both spins:

\[
\Pi_{1,1}{a\times b\over1+a\cdot b}={3\over2}a\times b.
\tag{4}
\]

Indeed the vector-valued spin-one intertwiner in $V_1\otimes V_1$ has multiplicity one and is the cross product. Equivalently, the coefficient follows by contracting the isotropic third-rank tensor against the alternating tensor. Therefore, for a third independent spin $c$,

\[
\Pi_{1,1,1}\left({a\times b\over1+a\cdot b}\times c\right)
={3\over2}(a\times b)\times c.
\tag{5}
\]

Every triple occurring in (2) has either one adjacent bond or two. In the one-bond case the Euclidean squared norm of the vector on the right of (5) is one:

\[
{9\over4}\mathbb E|(a\times b)\times c|^2
={9\over4}{2\over3}{2\over3}=1.
\tag{6}
\]

For a consecutive triple, write

\[
X={3\over2}(a\times b)\times c,
\qquad Y={3\over2}(b\times c)\times a.
\]

Their exact Euclidean Gram matrix is

\[
\boxed{
\begin{pmatrix}\mathbb E|X|^2&\mathbb E[X\cdot Y]\\
\mathbb E[X\cdot Y]&\mathbb E|Y|^2\end{pmatrix}
=\begin{pmatrix}1&-1/2\\-1/2&1\end{pmatrix}.}
\tag{7}
\]

For example, before the factor $9/4$, the mixed dot product is $(a\cdot c)(a\cdot b)(b\cdot c)-(a\cdot c)^2$, with expectation $1/9-1/3=-2/9$. The two eigenvalues of (7) are $1/2$ and $3/2$. All multiplicities within a consecutive triple have therefore been retained; there is no scalar cancellation capable of making this block degenerate.

Define the full off-diagonal difference energy

\[
E(K)=\sum_k\sum_{l\notin\{k-1,k\}}|\Delta K_{kl}|^2.
\tag{8}
\]

Summing the orthogonal triple blocks, using their least Euclidean eigenvalue $1/2$, and dividing by three for the chosen vector norm gives

\[
\boxed{
\|\Pi_3R[K]\|_2^2\geq{1\over6}E(K),
\qquad
\|\Pi_3\mathcal R_N[K]\|_2^2\geq{6\over N^2}E(K).}
\tag{9}
\]

The linear term in (2) is orthogonal to this space, so (9) is also a bound for the same projection of the full derivative $A\mathcal Y_N[K]$.

## A discrete trace capacity

Put

\[
C(K)=\sum_k c_k^2.
\]

For each fixed column $l$, take the half-line sequence $u_d=K_{l-d,l}$, $d\geq1$. It has finite support and boundary value $u_1=c_l$. Telescoping and Cauchy–Schwarz give

\[
|c_l|^2=\sum_{d\geq1}(u_d-u_{d+1})(u_d+u_{d+1})
\leq2\left(\sum_{d\geq1}u_d^2\right)^{1/2}
\left(\sum_{d\geq1}(u_d-u_{d+1})^2\right)^{1/2}.
\tag{10}
\]

Sum over $l$ and apply Cauchy–Schwarz again. The first squared sum is $M(K)$; the second is a subset of the energy (8). Hence

\[
\boxed{E(K)\geq{C(K)^2\over4M(K)}}
\tag{11}
\]

for every nonzero finite kernel. No macroscopic smoothness, fixed support shape, or fixed separation width is assumed.

Combining (3), (9), and (11) yields the source-force capacity

\[
\boxed{
\|\mathcal Y_N[K]\|_2^2
\|\Pi_3A\mathcal Y_N[K]\|_2^2
\geq{12\over N^4}C(K)^2.}
\tag{12}
\]

If $c_k=f(k/N)+o(1)$ in the normalized sampled $\ell^2$ norm for a fixed nonzero $f$, then $C(K)/N\to\|f\|_{L^2}^2$. Thus a uniformly bounded source norm forces an $N^{-1}$ lower bound on this three-spin derivative projection. For the usual smooth bilocal kernel the known upper cutoff-force scale $N^{-1}\sqrt{\log N}$ is consequently within a logarithmic factor of a positive bounded-degree lower bound.

## A formulation using only cubic contact

The same conclusion requires only one nonzero smooth spin contact. Let $g\in C_c^\infty(\mathbb R)$ and

\[
Z_N(g)=\sqrt{3/N}\sum_jg(j/N)n_j,
\qquad
h_N=N^{3/2}\langle\mathcal Y_N[K],AZ_N(g)\rangle.
\]

The [exact current contact](area-spin-contact.md) gives

\[
h_N=2\sqrt3\sum_k c_k[g(k/N)-g((k-1)/N)].
\tag{13}
\]

Writing $D_N(g)=\sum_k|g(k/N)-g((k-1)/N)|^2$, Cauchy–Schwarz gives $C(K)\geq|h_N|^2/[12D_N(g)]$. Equation (12) becomes

\[
\boxed{
\|\mathcal Y_N[K]\|_2^2
\|\Pi_3A\mathcal Y_N[K]\|_2^2
\geq{|h_N|^4\over12N^4D_N(g)^2}.}
\tag{14}
\]

Since $ND_N(g)\to\|g'\|_{L^2}^2$, every sequence of finite kernels with $\sup_N\|\mathcal Y_N[K_N]\|_2\leq M_0<\infty$ and $h_N\to h\ne0$ satisfies

\[
\boxed{
\liminf_{N\to\infty}N\|\Pi_3A\mathcal Y_N[K_N]\|_2
\geq{|h|^2\over\sqrt{12}\,M_0\|g'\|_{L^2}^2}>0.}
\tag{15}
\]

This includes arbitrary $N$-dependent bilocal corrections and arbitrary finite kernel support growth. It excludes obtaining an $O(N^{-3/2})$ instantaneous force by such static kernel optimization alone.

## Observable cutoff and temporal limitation

All projections above can be obtained from bounded current cutoffs. Replace $G_k$ by $G_k\mathbf1_{|G_k|\leq R}$. Its contact with $n_{k-1}\times n_k$ is

\[
\chi_R={R^4\over(1+R^2)^2},
\]

so (4)–(9) acquire the factors $\chi_R$ and $\chi_R^2$ respectively. Consequently every fixed $R>0$ already gives a nonzero lower bound of the same $N^{-1}$ force order. The cutoff is an observable used for this static projection, not a replacement spin generator.

For the actual filtered source $F_{N,\eta}=Q_\eta^B\mathcal Y_N[K]$, commutation gives $AF_{N,\eta}=Q_\eta^BA\mathcal Y_N[K]$ in its established domain. But $Q_\eta^B$ does not commute with $\Pi_3$. Source preservation in $L^2$ and the cubic contact theorem therefore do not transfer (15) to $AF_{N,\eta}$: doing so would require a dynamical estimate on these three-spin detectors or their cross-flow response. In particular this note neither proves nor excludes an $O(N^{-3/2})$ filtered force.

The obstruction identifies the next correction requirement. A static bilocal correction retaining bounded norm and spin contact cannot remove the force even in its lowest three-spin polynomial sector. A successful construction must use genuine temporal suppression of that sector or a nonlinear source outside the bilocal kernel space, with its new force terms controlled.
