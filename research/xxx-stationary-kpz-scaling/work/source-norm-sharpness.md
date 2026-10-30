# Linear growth of the symmetric source inverse-energy norm

Date: 2026-10-30. Status: explicit finite-polynomial diffusion calculation and fixed-iteration microscopic consequence, not independently reviewed. No numerical calculation was performed.

The linear iteration dependence in the source-only Dirichlet estimate is sharp in order. For the sequential carrier diffusion, let $Z_n$ be the actual vector area source and let

\[
\mathcal E_n(f)=-\operatorname{Re}\langle f,L_nf\rangle
=\frac12\sum_{\beta=1}^3\|X_\beta f\|_2^2.
\]

For each component $\gamma$ and every $n\geq2$,

\[
\boxed{
\frac{n}{10368}
\leq
\sup_{\mathcal E_n(f)>0}
\frac{|\langle Z_n^\gamma,f\rangle|^2}{\mathcal E_n(f)}
\leq\frac n3.
}
\tag{1}
\]

The supremum may be taken first over smooth functions. The constants are deliberately unoptimized.

This does **not** prove linear growth of the signed reversed-detector pairing
$-\langle\Pi Z_n,(-L_n)^{-1}Z_n\rangle$. The [current-area calculation](current-area-tail.md) records its additional rotation structure and the exponential cancellation already present at equal spatial time. A better current Fejér bound must use such detector alignment or cancellation; improving the norm of the source alone cannot remove the factor $n$.

## Independent input-frame coordinate

Use the [sequential carrier coordinate](sequential-carrier-source.md#input-frame-coordinate-and-area-source)

\[
M_1,\ldots,M_n\overset{\rm iid}{\sim}\omega_{S^2},
\qquad
K_{i-1}=\sum_{j<i}M_j,
\qquad
Z_n=\sum_{i<j}M_i\times M_j.
\]

For $e=e_\beta$, its exact noise derivative is

\[
X_\beta M_i
=e-M_i^\beta M_i
+2\bigl[(K_{i-1}\cdot M_i)e-M_i^\beta K_{i-1}\bigr].
\tag{2}
\]

The independent sphere moments give

\[
\|Z_n^\gamma\|_2^2=\frac{n(n-1)}9.
\tag{3}
\]

To bound its Dirichlet energy without an excessive power of $n$, it is useful to keep the orthogonal coordinate-set decomposition of its derivative.

## An explicit derivative decomposition

For unit vectors $u,v,w$, define

\[
P_\beta(u,v)
=-(u^\beta+v^\beta)u\times v
+2(u\cdot v)u\times e,
\]

\[
\widetilde P_\beta(u,v)
=P_\beta(u,v)-\frac13e\times u+e\times v,
\tag{4}
\]

and

\[
\begin{aligned}
G_\beta(u,v,w)={}&(u\cdot v)e\times w
-v^\beta u\times w\\
&+(u\cdot w)v\times e
+(v\cdot w)u\times e.
\end{aligned}
\tag{5}
\]

Differentiating the pair sum defining $Z_n$ with (2), and grouping equal index sets, gives

\[
\boxed{
X_\beta Z_n
=-\frac23\sum_{i=1}^n(n-i)e\times M_i
+\sum_{i<j}\widetilde P_\beta(M_i,M_j)
+2\sum_{i<j<k}G_\beta(M_i,M_j,M_k).
}
\tag{6}
\]

Here is a direct way to check the grouping. The terms without $K_{i-1}$ first give
$\sum_{i<j}[e\times M_j+M_i\times e-(M_i^\beta+M_j^\beta)M_i\times M_j]$.
The repeated-index term from $K_{j-1}$ is
$2\sum_{i<j}(M_i\cdot M_j)M_i\times e$, which completes $P_\beta$.
The terms on three distinct indices combine into $2G_\beta$; the two terms proportional to $M_k^\beta(M_i\times M_j)$ cancel.

Finally,

\[
\mathbb E_u P_\beta(u,v)=-e\times v,
\qquad
\mathbb E_v P_\beta(u,v)=\frac13e\times u.
\]

Subtracting these one-coordinate projections gives (4). Their accumulated contribution changes the original coefficient $2i-n-1$ of $e\times M_i$ into $-2(n-i)/3$, exactly as in (6).

## Orthogonality and the energy bound

The pair polynomial $\widetilde P_\beta$ is centered conditionally on either of its two coordinates. The polynomial $G_\beta$ is linear in each of its three coordinates, and is therefore centered conditionally on any two of them. Consequently all summands in (6) attached to different coordinate sets are mutually orthogonal in product measure. The one-coordinate, two-coordinate, and three-coordinate sums are orthogonal to one another as well.

The elementary pointwise bounds are

\[
|\widetilde P_\beta(u,v)|\leq\frac{16}3,
\qquad |G_\beta(u,v,w)|\leq4.
\tag{7}
\]

For each fixed component $\gamma$, equation (6), orthogonality, and
$\mathbb E[(e_\beta\times M)^\gamma]^2\leq1/3$ therefore imply

\[
\begin{aligned}
\mathcal E_n(Z_n^\gamma)
&\leq\frac12\sum_{\beta=1}^3
\left[
\frac4{27}\sum_{i=1}^n(n-i)^2
+\frac{256}9\binom n2
+64\binom n3
\right]\\
&\leq32n^3,\qquad n\geq2.
\end{aligned}
\tag{8}
\]

The estimate has cubic growth because the linear term has coefficients of order $n$, the centered pair term has only $O(n^2)$ orthogonal summands, and the multiaffine triple term has $O(n^3)$ orthogonal summands. No independence is assumed between different functions of the same coordinate set.

Take $f=Z_n^\gamma$ in the variational ratio. Equations (3) and (8) give

\[
\frac{|\langle Z_n^\gamma,Z_n^\gamma\rangle|^2}
{\mathcal E_n(Z_n^\gamma)}
\geq\frac{(n-1)^2}{2592n}
\geq\frac n{10368}.
\]

The upper bound in (1) is the established divergence estimate from the sequential-carrier note. Thus the symmetric inverse-energy norm grows linearly, up to absolute constants.

## Consequence for the microscopic source inequality

Let $Q_{n,a}$ and $\mathcal E_{n,a}$ be the exact finite-spin current source and composite channel. Define its optimal zero-phase source constant by

\[
\kappa_{n,a}^{\rm opt}
=\sup_{\mathcal D_{n,a}(X)>0}
\frac{|\langle Q_{n,a},X\rangle|^2}{\mathcal D_{n,a}(X)},
\quad
\mathcal D_{n,a}(X)
=\operatorname{Re}\langle X,(I-\mathcal E_{n,a})X\rangle.
\tag{9}
\]

At each fixed $n$, the finite polynomial current-source limit gives
$a^2Q_{n,a}\to Z_n$, and the generator scaling gives
$a^2(I-\mathcal E_{n,a})\to-L_n$ on these fixed-degree polynomials. Take the specific test $X_a=a^2Q_{n,a}$ in (9). Only these fixed-polynomial limits are needed; no convergence of inverse operators is used. They imply

\[
\boxed{
\liminf_{a\to\infty}a^2\kappa_{n,a}^{\rm opt}
\geq\frac n{10368}.
}
\tag{10}
\]

The [finite Stinespring estimate](current-source-dirichlet.md) gives the complementary upper bound
$\kappa_{n,a}^{\rm opt}\leq(1-t_a^n)/4$, whose fixed-$n$ limit after multiplication by $a^2$ is $n/3$.

In particular, there is no estimate $\kappa_{n,a}^{\rm opt}\leq C/a^2$ with one constant valid for every $n$ and $a$: choose an arbitrarily large fixed $n$, then take $a\to\infty$ in (10). This obstruction concerns the source-only inequality. It neither establishes a lower bound for the signed reversed-detector resolvent nor prevents cancellation in the physical current Fejér sum.
