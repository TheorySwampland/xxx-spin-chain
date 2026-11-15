# Decorated pair source phase

Date: 2026-11-15. Status: exact source evolution and a restricted finite-closure obstruction, not independently reviewed. No numerical simulation or quadrature was performed. The stationary KPZ profile remains unresolved.

The compact singleton–decorated-pair gas has an exact Cauchy-node representation with a finite local alphabet. Its time evolution nevertheless produces an unbounded source-pole hierarchy. This statement concerns a fixed finite rational source span; it does not exclude a finite matrix jump problem retaining the essential time phase. A quantitative lower bound shows why a fixed source pole order cannot approximate the gauge-normalized phase on growing real-time windows.

The complementary [pair vertex note](rational-pair-vertex-closure.md) treats the actual first-determinant residue and interactions between distinct pairs. Neither note replaces that residue by an independent pair weight. The [higher-mark theorem](rational-higher-marked-anchor-telescoping.md) and [marked convergence theorem](rational-marked-series-convergence.md) supply the complete, normally convergent gas to which the identities below apply.

## Full gas and phase assignment

Put $p\geq0$, $j\geq0$, $N=p+2j$, and $n=p+3j$. The coefficient of a configuration with $p$ ordinary singleton roots and $j$ decorated pair roots in the complete fugacity sum is

\[
\frac{(\zeta-1)^j}{2^{p+3j}p!j!\ell!r!},
\qquad \ell+r=N.
\tag{1}
\]

The remaining density contains the actual simultaneous first-determinant pair residue, the modified second determinant, the full scalar source dressing, and $\kappa^{m-\ell}$. These factors will all be retained. The physical rows in a pair with top $v$ are $v-1,v$; the source coordinates are $z=q+\sigma$, with $\sigma=0,1$ on the two separate source circles.

Set

\[
e(z)=\frac1{2z(z-1)},\qquad h(z)=\frac z{z-1}.
\]

Every source phase may be placed in its column of the second determinant. Its time-dependent part is $e^{it e(q+\sigma)}$. All remaining column weights, including $h(q+\sigma)^{-m}$, are unchanged. The pair physical phase is exactly

\[
b_2(v;m,t)
=\exp\!\left[-\frac{it}{v(v-2)}\right]
\left(\frac v{v-2}\right)^m.
\tag{2}
\]

The inserted spectral nodes below do not carry separate physical energies. In particular, no $e(v+1)$ is inserted into (2). The counting factor $\kappa^{m-\ell}$ stays outside this phase assignment, so the counting Hessian and spatial difference remain the full ones.

## Four-node pair stencil

Write $C_x(q)=1/(x-q)$ and $g(y)=1/[y(y^2-1)]$. The two decorated rows obey the exact identities

\[
\begin{aligned}
g(v-1-q)+\tfrac12g(v-q)
&=\tfrac12 C_{v-2}(q)-\tfrac34 C_{v-1}(q)+\tfrac14 C_{v+1}(q),\\
g(v+1-q)+\tfrac12g(v-q)
&=\tfrac14 C_{v-1}(q)-\tfrac34 C_{v+1}(q)+\tfrac12 C_{v+2}(q).
\end{aligned}
\tag{3}
\]

Thus the actual decorated pair uses the four nodes

\[
X_v=(v-2,v-1,v+1,v+2),\qquad
D_v=\begin{pmatrix}
\tfrac12&-\tfrac34&\tfrac14&0\\
0&\tfrac14&-\tfrac34&\tfrac12
\end{pmatrix}.
\tag{4}
\]

The gap between the two middle nodes is two. Both vectors $1$ and $x$ on these nodes lie in $\ker D_v$, and they span that kernel. For a singleton $w$, the usual three nodes $(w-1,w,w+1)$ have row $(1/2,-1,1/2)$ and the same two-dimensional nullspace.

For completeness, concatenate the node blocks of $k=p+j$ objects, obtaining $L=N+2k$ nodes, and let $D$ be the block diagonal matrix of these stencils. Let $K$ be the $L\times2k$ matrix whose two columns on each block are $1,x$ and vanish on the other blocks. For every $L\times N$ matrix $B$,

\[
\boxed{\det(DB)=2^{-p}8^{-j}\det[K,B].}
\tag{5}
\]

Indeed, the complementary-minor relation follows from $DK=0$ and their full ranks. Delete the first two nodes of every block. The retained singleton minor is $1/2$, the retained decorated-pair minor is $1/8$, and each corresponding $K$ minor is one. The complementary sign is positive: the node-index sum of the deleted rows has the same parity as $0+\cdots+(2k-1)$. This fixes the constant in (5). The identity holds first for disjoint nodes, then as the complete analytic expression at coincidences.

Equation (5) is an actual finite local structure of the marked gas. It retains the source columns and the decorated gap. Replacing the pair block by an ordinary consecutive two-row block would change $1/8$ to $1/4$ and would change the node set itself. Neither replacement is allowed.

## Exact source evolution

For $a\in\{-2,-1,1,2\}$ and each source family define the row function

\[
F_{a\sigma}(v,q;t)
=\frac{e^{it e(q+\sigma)}}{v+a-q},
\qquad
H_{\sigma r}(q;t)
=\frac{e^{it e(q+\sigma)}}{q+\sigma-r},
\quad r=0,1.
\tag{6}
\]

Any unchanged time-independent source-column weight can multiply every function in (6). The identities below still hold. Put $x=v+a+\sigma$. Direct subtraction of the rational dispersion gives

\[
\frac{e(q+\sigma)-e(x)}{v+a-q}
=\frac12\left[
\frac1{(q+\sigma-1)(x-1)}-
\frac1{(q+\sigma)x}\right].
\]

Consequently the eight colored Cauchy components have the exact evolution

\[
\boxed{
\partial_t F_{a\sigma}
=i e(v+a+\sigma)F_{a\sigma}
+\frac i2\left[
\frac{H_{\sigma1}}{v+a+\sigma-1}
-\frac{H_{\sigma0}}{v+a+\sigma}\right].
}
\tag{7}
\]

The four-node stencil (3) applies to these functions without modification. For a two-source exterior product, include (2); its total scalar time derivative is exactly

\[
i\left[e(q+\sigma)+e(q'+\sigma')-\frac1{v(v-2)}\right]
\tag{8}
\]

times that product. Thus the apparent shifted energies on the right of (7) are an algebraic decomposition of the source action; they do not change the physical pair energy.

The functions $H_{\sigma r}$ prevent a finite closure of (7) in a fixed rational source span. Their derivatives are

\[
\partial_t^dH_{\sigma r}(q;0)
=\frac{i^d e(q+\sigma)^d}{q+\sigma-r}.
\tag{9}
\]

For $r=\sigma$, the pole order at $q=0$ is exactly $d+1$. In either source family it increases without bound. A source weight with a finite-order zero merely shifts this sequence by a fixed number.

More generally, multiplication by the nonconstant rational function $e(q+\sigma)$ has no nonzero finite-dimensional invariant space of rational functions on the source annulus. If a nonzero rational $f$ belonged to such a space, some nonzero polynomial $P$ would obey $f(q)P(e(q+\sigma))=0$ identically. On an open set where $f\ne0$, this would force a nonzero polynomial to vanish on the open image of a nonconstant analytic function, a contradiction. This proof applies separately to both source families; mixing the two finite component lists cannot remove it.

This excludes closure by finitely many rational source moments under multiplication alone. It does not exclude a differential operator in the spectral variable, an essential exponential retained in a jump matrix, a non-Gaussian auxiliary field, or a contour deformation that is proved for the complete source.

## Necessary source bandwidth at large time

The exact source dispersion separates into its pole and regular part:

\[
e(q)= -\frac1{2q}-\frac1{2(1-q)},\qquad
e(q+1)=\frac1{2q}-\frac1{2(1+q)}.
\tag{10}
\]

After dividing by the explicitly known nonvanishing regular exponential, the source phase on $|q|=\rho$ is therefore

\[
E_{\sigma,t}(q)
=\exp\!\left[\frac{(-1)^{\sigma+1}it}{2q}\right].
\tag{11}
\]

This is an exact analytic gauge, not a change in the integrated source. The regular factor must be restored when evaluating the full density.

Let $\mathcal V_K$ consist of boundary values with no Fourier modes below $-K$; equivalently, these are square-integrable functions meromorphic inside the circle with a pole of order at most $K$ at the origin and otherwise holomorphic. Put

\[
A=\frac{|t|}{2\rho}.
\]

Orthogonality of Fourier modes gives the exact best approximation error

\[
\boxed{
\frac{\inf_{f\in\mathcal V_K}\|E_{\sigma,t}-f\|_2^2}
{\|E_{\sigma,t}\|_2^2}
=\frac{\sum_{d>K} A^{2d}/(d!)^2}
{\sum_{d\geq0} A^{2d}/(d!)^2}.
}
\tag{12}
\]

The norm uses normalized angular measure. Both source families have the same error formula; their radii may differ.

Fix $0<\delta<1$. There are $c_\delta,C_\delta>0$ such that, for $A\geq1$ and $K\leq(1-\delta)A$,

\[
\boxed{
\frac{\inf_{f\in\mathcal V_K}\|E_{\sigma,t}-f\|_2^2}
{\|E_{\sigma,t}\|_2^2}
\geq1-C_\delta e^{-c_\delta A}.
}
\tag{13}
\]

Here is an elementary proof. The summands $w_d=A^{2d}/(d!)^2$ increase up to $d=\lfloor A\rfloor$ because $w_{d+1}/w_d=A^2/(d+1)^2$. The lower sum in (12) is at least $w_{\lfloor A\rfloor}$, while $\sum_{d\leq K}w_d\leq(K+1)w_K$. Stirling's formula gives

\[
\log\frac{w_K}{w_{\lfloor A\rfloor}}
\leq-2A\big[\delta+(1-\delta)\log(1-\delta)\big]+O_\delta(\log(A+1)).
\tag{14}
\]

The bracket is strictly positive. Absorb the polynomial factors into half the exponential rate, increasing $C_\delta$ for the bounded remaining range. This proves (13).

Thus a bounded relative error strictly below one requires a negative Laurent bandwidth at least $(1-o(1))|t|/(2\rho)$ for this exactly gauge-normalized source phase. Counting or spatial monomials shift the Fourier index by their order; they do not remove the essential phase. On the KPZ observation window $m=O(t^{2/3})$, that shift is sublinear in the required $O(t)$ bandwidth on each fixed source circle.

This is a restriction on the specified source approximation class. It is not a lower bound on the number of physically dominant pairs, a source-order cutoff, or the error of an already integrated correlation. In particular, division by the regular exponential is not uniformly bounded in time, so (13) must not be quoted as the same relative-norm theorem for an arbitrarily weighted ungauged source. A finite jump formulation can retain (11) exactly and is not excluded.

## Remaining operator problem

The complete gas has a finite local Cauchy alphabet, the exact pair stencil (3), and the source evolution (7). A direct finite rational moment closure fails for the explicit pole-order reason (9), with the growing-time approximation obstruction (13). The separate pair-vertex analysis shows why the existing bounded Gaussian field cannot simply be copied onto coincident pair circles, and why a quadratic fermion closure preserving both source families is insufficient.

A viable further reduction must retain the essential source phase and absorb the interacting pair vertex without discarding its confluent diagonal cancellation. The present results do not provide that reduction, an averaged resolvent bound, or the stationary KPZ limiting profile.
