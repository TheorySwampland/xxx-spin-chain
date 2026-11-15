# Temporal grading of the anchor fugacity

Date: 2026-11-15. Status: exact grading and integration formula for the higher marked source, not independently reviewed. No numerical computation was performed. The result concerns the full anchor-fugacity family, not an additional assumption about its long-time limit.

The [higher marked compact formula](rational-higher-marked-anchor-telescoping.md) replaces $j$ distinguished positive anchors by $j$ compact decorated pairs. Joint source-contact cancellation allows all their top contours to contract inside the source circles. Their double coincidence zero gives a time-degree threshold $j(M+j)$ and an exact Bessel-block operation with time argument $t/2$. The [marked-series convergence theorem](rational-marked-series-convergence.md) permits these statements after the original-order sum.

## Contracted pair block

Let the original order be $n$, the number of marks be $j\geq1$, and $N=n-j\geq2j$ the remaining number of rows and sources. The canonical source has $j$ ordered pairs with physical positions
\[
v_\alpha-1,\ v_\alpha,\qquad 1\leq\alpha\leq j,
\]
and $N-2j$ ordinary singleton rows on their outer compact circles.

By the multiple-anchor transport theorem, the paired top circles can be moved from their prescribed compact radius to a common smaller radius below every source circle, after the source integrations are retained. All crossed unshifted contacts have zero integral in their own source variable, including simultaneous contacts with other promoted roots. The ordinary rows remain outside that contracted disk. This is an integrated contour identity; it does not set the pointwise contact residue to zero.

On the contracted polydisk, the complete rational factor is holomorphic in all $v_\alpha$. The first pair-residue factor is regular at equal pair centers: its pair-pair denominator is a product of the shifted factors $(v_\alpha-v_\beta)^2-1$ and $(v_\alpha-v_\beta)^2-4$. The two second-kernel rows in each pair are the same two analytic functions of its top. When two tops coincide, both rows coincide; subtracting them shows that the second determinant is divisible by $(v_\alpha-v_\beta)^2$. Divisibility holds simultaneously for every pair of tops.

The rational block therefore has the form
\[
\Delta(v)^2\,\mathcal R(v;\mathrm{spectator}),
\tag{1}
\]
where $\mathcal R$ is symmetric and holomorphic in the contracted roots. Its spectators are all remaining sources, ordinary rows and the counting parameter. Their exact factors are retained.

The physical phase for each pair is
\[
B_2(v;M,t)=\left(\frac{v}{v-2}\right)^M
\exp\!\left[-\frac{it}{v(v-2)}\right].
\tag{2}
\]
For $M\geq0$, the spatial factor has a zero of order $M$ at zero. At $t=0$, the total root degree supplied by (1), (2) and the differentials is at least
\[
j(j-1)+jM+j=j(M+j).
\]
Each power of time from the pair phase can supply at most one inverse root power. Spectator time factors cannot reduce this required root degree. Thus
\[
\boxed{
[t^k]\left.\partial_\zeta^j\mathscr P_n(\zeta;\kappa,M,t)\right|_{\zeta=1}=0,
\qquad k<j(M+j).
}
\tag{3}
\]
Counting differentiation does not change the argument.

In particular every positive fugacity derivative vanishes at $t=0$. The static polynomial is independent of fugacity:
\[
\boxed{
\mathscr P_n(\zeta;\kappa,M,0)=Q_n(\kappa;M,0)
=\binom Mn\kappa^{M-n}\left(\frac{1-\kappa}{2}\right)^n,
}
\tag{4}
\]
with zero when $n>M$. Individual anchor residues can remain nonzero; (4) is a collective source-integrated statement.

## Exact half-time Bessel operation

Use the pair momentum coordinate
\[
x=\frac{v}{v-2},\qquad
v=\frac{2x}{x-1},\qquad
\frac1{v(v-2)}=\frac{x+x^{-1}-2}{4}.
\tag{5}
\]
The root measure transforms as
\[
\Delta(v)^2\prod_\alpha dv_\alpha
=(-1)^j2^{j^2}\Delta(x)^2
\prod_\alpha(1-x_\alpha)^{-2j}dx_\alpha.
\]
Define the exact transformed spectator amplitude
\[
A(x)=(-1)^j2^{j^2}
\prod_\alpha(1-x_\alpha)^{-2j}
\mathcal R\!\left(\frac{2x_1}{x_1-1},\ldots,
\frac{2x_j}{x_j-1};\mathrm{spectator}\right).
\tag{6}
\]
Then the complete contracted pair block is
\[
\boxed{
e^{ijt/2}
\oint\prod_{\alpha=1}^j\frac{dx_\alpha}{2\pi i}
\,\Delta(x)^2 A(x)\prod_\alpha x_\alpha^M
\exp\!\left[-\frac{it}{4}(x_\alpha+x_\alpha^{-1})\right].
}
\tag{7}
\]

This is precisely the [origin Bessel operation](rational-origin-bessel-transform.md) at time $t/2$, with the actual amplitude (6). If
\[
A(x)=\sum_{\lambda:\ell(\lambda)\leq j}a_\lambda s_\lambda(x),
\]
write $p_i=i$ and $q_k(\lambda)=-M-1-k-\lambda_{j-k}$ for $i,k=0,\ldots,j-1$. With the free lattice propagator $U_\tau(p,q)=(-i)^{p-q}J_{p-q}(\tau)$, (7) equals
\[
\boxed{
j!e^{ijt/2}\sum_\lambda a_\lambda
\det[U_{t/2}(p_i,q_k(\lambda))].
}
\tag{8}
\]
All source integrations, singleton phases and normalization factors from the canonical higher-mark formula remain outside this block.

For an amplitude analytic on $|x_\alpha|\leq R<1$ with supremum $M_A(R)$, the same Schur orthogonality and weighted Cauchy–Binet argument gives
\[
|\text{block}|
\leq j!M_A(R)R^{j(M+j)}
\exp\!\left[\frac{j|t|}{4}(R^{-1}-R)\right].
\tag{9}
\]
The first allowed coefficient is
\[
[t^{j(M+j)}](\text{block})
=(-1)^{j(j-1)/2}j!
\left(-\frac i4\right)^{j(M+j)}
\frac{\prod_{r=0}^{j-1}r!}
{\prod_{r=0}^{j-1}(M+j+r)!}\,A(0).
\tag{10}
\]
Later source integration may cancel it. The available amplitude radius and norm still depend on the actual source geometry; no unit-circle bound for the full physical source is inferred.

## Finite time-jet support

There is an independent original-order restriction. Keep the canonical pair and singleton contours fixed outside the source circles, and shrink both source families by a common radius factor. The first determinant retains $\Delta(a)\Delta(b)$ and the second retains the full common-source alternant $\Delta(a,b)$. Including source differentials and the mixed denominator, their total source degree is
\[
D_{\ell,r}=\ell^2+r^2-\ell r,
\qquad \ell+r=N.
\]
The spatial factors change this by $-M(\ell-r)$. A time coefficient of order $k$ supplies at most $k$ inverse source powers; the row contours are fixed during this degree argument. Therefore a nonzero coefficient requires
\[
D_{\ell,r}-M(\ell-r)\leq k.
\tag{11}
\]
In particular,
\[
\boxed{
N\leq2\sqrt{k+M^2/3},
\qquad
j(M+j)\leq k,
\qquad n=N+j.
}
\tag{12}
\]
The two restrictions are separate necessary conditions. Their lower bounds on time degree are not added without an additional argument, because the contour contraction used in (3) changes the allocation of row and source time powers.

The complete time-$k$ coefficient of the normally convergent fugacity source is thus a finite original-order sum and a polynomial in $\zeta-1$ of degree at most
\[
\boxed{
j_{\max}(M,k)=
\left\lfloor\frac{\sqrt{M^2+4k}-M}{2}\right\rfloor.
}
\tag{13}
\]
A safe parent-order cutoff is the sum of the two upper bounds in (12). For the physical centered spatial difference, apply the statement to $M=m-1,m,m+1$ separately; the minimum marked onset is $j(m-1+j)$ at $m\geq1$. No stronger physical onset is inferred from this deformed-source grading.

Equations (3), (8) and (12) keep the full fugacity family, source sectors and physical counting operation. They organize exact dynamics near the time origin and give a closed integration step. They do not evaluate the source amplitude or its critical large-time behavior.
