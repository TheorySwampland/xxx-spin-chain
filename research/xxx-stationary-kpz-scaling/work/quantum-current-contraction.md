# A complete quantum contraction for the transported carrier residual

Date: 2026-11-01. Status: analytic finite-spin source and detector estimate with a quantitative word-localization bound, not independently reviewed. No numerical computation was performed.

The overlap-grouping improvement has an exact quantum version. For a local rank-one source with zero total-spin contact, the complete mixed spatial Fourier covariance under a large carrier is its quantum rotation coefficient times the original covariance, with error proportional to the square root of its support length. The remote source and detector contribution is retained as an exact geometric series. Applied to the actual transported fixed-carrier residual, the leading error is $O_b(L/c)$ rather than a sum of separate local-channel errors.

The argument uses the ordered finite-spin tensor from [the relative-source calculation](quantum-relative-source.md). It neither replaces that tensor by a classical rotation nor projects away rank-one multiplicities. This is a new quantitative source-contraction estimate. It does not improve the existing fixed-probe primitive power by itself, or bound the difference current's selected Poisson response in [the selected-scale criterion](selected-current-poisson.md).

## Quantum carrier and local source

Use the zero-rapidity transformation $\theta_c=\theta_{c-1/2,0}$, with $c\geq2$, and boundary spins $B_{c,j}$. Put

\[
r_c=1-c^{-2},\qquad C_c=c^2-\tfrac14,
\]

\[
\mathsf O_c^{\alpha\beta}(B)
=\left(-1+\frac1{2c^2}\right)\delta_{\alpha\beta}
+\frac{\{B^\alpha,B^\beta\}}{c^2}.
\tag{1}
\]

Its entries are bounded uniformly in $c$, and normalized auxiliary trace gives exactly

\[
\boxed{\operatorname{tr}_c\mathsf O_c=-\frac{r_c}{3}I_3.}
\tag{2}
\]

Let $F=(F^x,F^y,F^z)$ be a Hermitian, globally rotation-covariant vector operator supported on sites $0,\ldots,L-1$. It may have arbitrary physical Pauli weight and rank-one multiplicity. Write

\[
s_L=\sum_{j=0}^{L-1}\boldsymbol S_j,
\qquad \tau(F\cdot s_L)=0.
\tag{3}
\]

The vector mean vanishes by covariance. Denote its summed-component spatial spectral density by

\[
K_F(k)=\sum_j e^{ikj}\tau(F\cdot\tau_jF),
\qquad \sup_kK_F(k)\leq B^2.
\]

Define the mixed density with the same translation convention and put

\[
E=\max_{D\in\{L,2L\}}
\|\theta_cF-\mathsf O_c(B_{c,D})F\|_2.
\tag{4}
\]

The displayed order is fixed. At $D=L,2L$ the carrier commutes with $F$, since its physical embedding lies beyond the source interval.

Then, uniformly in the spatial Fourier phase,

\[
\boxed{
\left|K_{F,\theta_cF}(k)+\frac{r_c}{3}K_F(k)\right|
\leq C\sqrt L\,B E\left(1+\frac Lc\right).
}
\tag{5}
\]

All constants in this local estimate are absolute. In particular the bound concerns the complete Fourier covariance, not only its overlapping part or its value at zero momentum.

## Grouping the overlap

The overlapping translates are $-L<j<L$. Form their phase-weighted sum

\[
V_k=\sum_{j=-L+1}^{L-1}e^{-ikj}\tau_jF.
\]

Its squared norm is bounded by $C L B^2$ by the spatial spectral representation. The carrier at cut $2L$ belongs to a tensor factor disjoint from every physical spin in $V_k$ and $F$. Replacing $\theta_cF$ by $\mathsf O_c(B_{c,2L})F$ and then taking the auxiliary trace therefore gives

\[
\left|
\sum_{|j|<L}e^{ikj}\tau[(\tau_jF)\cdot\theta_cF]
+\frac{r_c}{3}K_F(k)
\right|
\leq C\sqrt L\,B E.
\tag{6}
\]

The covariance of $F$ itself vanishes outside these overlaps. The estimate is one Cauchy–Schwarz inequality after grouping the translates; bounding the translates separately would lose an additional factor $\sqrt L$.

## The block-spin detector

The exact fundamental-spin exchange is

\[
\theta_c\boldsymbol S_j
=\mathsf O_c(B_{c,j+1})\boldsymbol S_j
+\frac{B_{c,j+1}}{c^2}.
\tag{7}
\]

The exact boundary covariance gives

\[
\|B_{c,j}-B_{c,l}\|_2^2
=2C_c(1-r_c^{|j-l|})\leq2|j-l|.
\tag{8}
\]

The difference of two tensors (1) consequently has Hilbert norm at most $C\sqrt{|j-l|}/c$. In the sum

\[
\sum_{j<L}
[\mathsf O_c(B_{c,j+1})-\mathsf O_c(B_{c,L})]\boldsymbol S_j,
\]

the summands are reverse martingale differences: their coefficients belong to the future algebra, commute with $\boldsymbol S_j$, and tracing site $j$ gives zero. Distinct summands are therefore orthogonal in tracial Hilbert space. Summing their squared norms and adding the affine term in (7) proves

\[
\boxed{
\|\theta_cs_L-\mathsf O_c(B_{c,L})s_L\|_2
\leq C L/c.
}
\tag{9}
\]

The affine term is bounded by $c^{-2}\sum_{j<L}\|B_{c,j+1}\|_2\leq CL/c$. No independence between the carrier and the entire block is asserted during this calculation.

## The entire remote tail

After tracing the physical source block, covariance and the multiplicity-one rank-one sector of the single auxiliary matrix algebra give

\[
\mathbb E_{\mathrm{aux},L}(\theta_cF)=\kappa_F B_{c,L}.
\tag{10}
\]

Here the conditional expectation is the finite-train auxiliary source, embedded at cut $L$. The physical source may have many rank-one multiplicities; they are all retained before this exact auxiliary conditional expectation.

The finite-block Burke factorization makes the output block independent of $B_{c,0}$, while the input block is independent of $B_{c,L}$. The exact spin exchange is

\[
\theta_cs_L-s_L=B_{c,L}-B_{c,0}.
\]

Using (3) before and after applying the transformation gives

\[
C_c\kappa_F=-\tau[(\theta_cF)\cdot s_L],
\qquad h_F:=\tau(F\cdot B_{c,0})=-\tau(F\cdot\theta_cs_L).
\tag{11}
\]

Replace the first transformed source by its approximation in (4). The contribution of $\mathsf O_c(B_{c,L})F$ vanishes by independent auxiliary trace and (3), so

\[
|\kappa_F|\leq C\sqrt L\,E/c^2.
\]

Apply (9) in the second identity. Its independent-rotation contribution also vanishes, giving

\[
\boxed{|h_F|\leq C L\|F\|_2/c.}
\tag{12}
\]

Propagation across every fresh physical site multiplies the auxiliary rank-one component by $r_c$. Thus for $j\geq L$ the complete remote correlation is exactly

\[
\tau[(\tau_jF)\cdot\theta_cF]
=\kappa_F h_F r_c^{j-L}.
\tag{13}
\]

The opposite disjoint tail vanishes by right-half-chain causality and the product trace. Since $|1-r_ce^{ik}|^{-1}\leq(1-r_c)^{-1}=c^2$, the whole phase-weighted remote sum has absolute value at most

\[
C L^{3/2}\|F\|_2 E/c.
\]

Finally $\|F\|_2\leq B$. Combining with (6) proves (5). In particular no growing inverse norm of a composite auxiliary channel enters this one-new-carrier tail estimate.

## Localization of a finite quantum word

The source to which the estimate will be applied is an actual transformed residual. Fix $b>1$, and put

\[
D_b=\boldsymbol B_{b,0}-v_b\boldsymbol S_0,
\quad v_b=4(b^2-\tfrac14)/3,
\quad
H=P_kD_b,
\quad
P_k=\prod_{i<k}\frac{I+\theta_{r_i}}2.
\tag{14}
\]

The transformations commute. Their convex averages preserve the bound $\|H\|_\infty\leq C_b$ componentwise and contract every spatial fiber. In particular $\sup_kK_H(k)\leq C_b$. The total-spin contact is zero: it is zero for $D_b$, and every boundary transformation fixes the physical spin vector in the zero-momentum susceptibility quotient.

There is a useful localization bound with a sum, rather than a product, of carrier range scales. Set

\[
\ell_k=1+b^2+\sum_{i<k}r_i^2.
\]

Then, after changing absolute constants in the exponential,

\[
\boxed{
\|H-\mathbb E_{[0,L-1]}H\|_2
\leq C_b\ell_k e^{-cL/\ell_k}.
}
\tag{15}
\]

For clarity, the one-step estimate behind (15) applies to any bounded operator $X$ supported before a cut. Its transformed image is a finite physical train with one spin-$(r-1/2)$ matrix factor at that cut. Absorbing this factor into a buffer of $R$ fresh sites gives error at most

\[
C r^2\|X\|_\infty e^{-cR/r^2}.
\tag{16}
\]

This follows from the spectator version of the group-Fourier embedding estimate (20)–(21) in [the two-carrier algebra note](two-carrier-gauge-algebra.md). It has no factor depending on the physical prefix length or its matrix dimension. Taking the final product-trace conditional expectation preserves the operator bound.

Starting from the fixed-$b$ tail of $D_b$, truncate after each transformation and allocate buffer lengths proportional to $b^2,r_0^2,\ldots,r_{k-1}^2$. Unitarity transports each preceding Hilbert error without growth, while every new error is bounded by (16). Their sum proves (15). The same allocation works for every subset word in the convex expansion of $P_k$, so no factor $2^k$ appears. Small total buffer lengths can be absorbed in the prefactor.

Let $F_L=\mathbb E_{[0,L-1]}H$ and remove its residual spin contact by subtracting $a_L\boldsymbol S_0$, where

\[
a_L=\frac43\tau(F_L\cdot s_L),\qquad F_L^0=F_L-a_L\boldsymbol S_0.
\]

Future measurability, the zero contact of $H$, and (15) give $|a_L|\leq C_b\ell_k^2e^{-cL/\ell_k}$. Decomposing the remaining tail into conditional-expectation increments at lengths $L,2L,4L,\ldots$ gives the uniform fiber estimate

\[
\boxed{
\sup_p\sqrt{K_{H-F_L^0}(p)}
\leq\zeta_{k,L}
:=C_b(\ell_k\sqrt L+\ell_k^2)e^{-c'L/\ell_k}.
}
\tag{17}
\]

The elementary input is that a centered density on $d$ physical sites has fiber norm at most $\sqrt{2d-1}$ times its physical Hilbert norm. Exponential decay makes the dyadic sum converge. This passage is needed because a pointwise Hilbert approximation alone would not control susceptibility.

## Actual transported-source contraction

Put $A_k=1+\sum_{i<k}r_i$. The finite-spin relative-source theorem proves, for $D\geq1$ and $c\geq2b$,

\[
\|\theta_cH-\mathsf O_c(B_{c,D})H\|_2
\leq\frac{C_b(A_k+\sqrt D)}c.
\tag{18}
\]

This theorem is specific to the fixed-carrier residual (14); it uses fused-$R$ interpolation and exact auxiliary-spin exchange. Apply it at $D=L,2L$, replace $H$ by $F_L^0$ using (17), and use (5). Fiber contraction and Cauchy–Schwarz transfer the complete mixed covariance back to $H$. If $\zeta_{k,L}\leq1$, the result is

\[
\boxed{
\sup_p\left|
K_{H,\theta_cH}(p)+\frac{r_c}{3}K_H(p)
\right|
\leq C_b\left[
\sqrt L\,\zeta_{k,L}
+\frac{A_k\sqrt L+L}{c}
\right]\left(1+\frac Lc\right)
+C_b\zeta_{k,L}.
}
\tag{19}
\]

Thus, when $c\geq L$ and $A_k\leq\sqrt L$, the leading large-carrier error is $C_bL/c$, with an exponentially controlled localization remainder. Since

\[
K_{(I+\theta_c)H/2}(p)
=\tfrac12K_H(p)+\tfrac12\operatorname{Re}K_{H,\theta_cH}(p),
\]

equation (19) gives a positive contraction toward the coefficient

\[
\boxed{\tfrac12-\tfrac{r_c}{6}=\tfrac13+\tfrac1{6c^2}.}
\tag{20}
\]

This controls the actual source after every specified finite old word, and is uniform in physical momentum. Both the noncommutative carrier motion and the entire spatial tail enter the estimate.

## What remains for the selected difference current

The fixed-carrier primitive and the difference current are distinct sources. The new estimate acts on $P_kD_b$ under a fresh large transformation $\theta_c$. The response in [selected-current-poisson.md](selected-current-poisson.md) instead measures $j_{D_a}$ under arbitrarily many powers of one fixed moving transformation $\Psi=\tau_{-5}\theta_2$. Neither its source nor its iteration regime can be substituted into (18) without an additional estimate.

In particular, applying the word bound to $r$ repetitions of a fixed old probe gives $A_k$ of order $r$ and localization scale of order $r$. The new carrier required to make (19) small then grows with that time. Its rectangle primitive retains its large carrier norm. This does not establish a bounded fixed-probe Poisson density or improve the existing $5/3$ fixed-residual variance power. The estimate supplies the full quantum source-and-tail counterpart of the useful classical contraction mechanism, while leaving the selected positive difference-current response unresolved.
