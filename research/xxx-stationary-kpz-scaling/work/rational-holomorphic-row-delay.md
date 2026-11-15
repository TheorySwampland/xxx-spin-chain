# Rational holomorphic row delay

Date: 2026-11-15. Status: an all-order cancellation theorem at fixed original integration order, not independently reviewed. No numerical simulation or quadrature was performed.

Adding a jointly holomorphic kernel to the second determinant is invisible at time zero, as shown in [the static grading theorem](rational-static-grading.md). At nonzero time its $k$-row contribution is delayed until time order $k(M+k)$ at separation $M\geq0$. This delay retains both source families and the original order $n$; it is not a statement about an isolated residue family after a global train deformation.

The bound is sharp for general holomorphic kernels. An explicit polynomial family attains it at every $M,k$. That universal sharpness does not assert sharpness for the particular regular part of the physical kernel.

## Deformed coefficient and result

Use the compact coefficient and normalization of [the convergence note](rational-series-convergence.md). In a sector with $L$ sources $a_i$ and $K$ shifted sources $1+b_j$, put

\[
n=L+K,\qquad z=(a,1+b),\qquad q=(a,b),
\qquad |w_i|=c<\frac12,
\]

with all source circles strictly inside the row circle and with distinct radii where needed. Replace only the common kernel in the factored second determinant by

\[
G_\lambda(w,q)=G(w,q)+\lambda H(w,q).
\tag{1}
\]

Assume $G$ has only its diagonal pole $w=q$ inside the row disk, is holomorphic in the source disk for $w$ on the outer row circle, and satisfies the same separated-contour conditions as the actual $g(w-q)$. Assume $H$ is jointly holomorphic on a neighborhood of the row and source disks. These assumptions apply to

\[
G(w,q)=-\frac1{w-q},\qquad
H(w,q)=\frac12\left(\frac1{w-q-1}+\frac1{w-q+1}\right),
\tag{2}
\]

whose sum is the physical rational kernel.

Let $Q_{n;L,K}^{(\lambda)}(\kappa;M,t)$ denote the complete sector coefficient after (1), including its original normalization, phase, first determinant, source products and counting factors. For $1\leq k\leq n$, its degree-$k$ term in $\lambda$ satisfies

\[
\boxed{
[\lambda^k t^d]Q_{n;L,K}^{(\lambda)}(\kappa;M,t)=0
\qquad\text{whenever }d<k(M+k).
}
\tag{3}
\]

The statement holds separately for each choice of $k$ marked rows in the second determinant. Hence it holds after sector summation at the same original $n$, and after any counting derivative near $\kappa=1$.

All marked rows use the same kernel $H$. This is what supplies their common row alternation. Merely assigning unrelated holomorphic functions to different marked rows would not justify the double-Vandermonde argument below.

## Contact cancellation with both source families

Write the second determinant for a fixed marked set $S$ as

\[
\det\Gamma_S(w,q),\qquad
\Gamma_S(i,j)=
\begin{cases}
H(w_i,q_j),&i\in S,\\
G(w_i,q_j),&i\notin S.
\end{cases}
\tag{4}
\]

The factored source prefactor is, apart from its counting and sign constants,

\[
\frac{\mathcal N(w;a,b)}{
\mathcal D(a,b)\prod_{i,j}(a_i-b_j)^2},
\]

\[
\mathcal N=
\prod_{r,i}(w_r-a_i-1)\prod_{r,j}(w_r-b_j),
\qquad
\mathcal D=
\prod_{i,i'}(a_i-a_{i'}-1)
\prod_{j,j'}(b_j-b_{j'}-1).
\tag{5}
\]

Choose a marked row $r\in S$. Its second-determinant entries have no row poles. After canceling the translated factors in each entry of the first determinant, its only source contacts inside the row disk are $w_r=a_i$. The shifted original source positions $1+b_j$ and all shifted row poles lie outside. There is also the dynamical origin singularity.

At $w_r=a_i$, the same cofactor calculation as in the static note gives

\[
\operatorname*{Res}_{w_r=a_i}\det M_\kappa
=(-1)^{r+i}(\kappa B_{r|i}-A_{r|i})
\det M_\kappa^{\rm red},
\tag{6}
\]

where

\[
A_{r|i}=
\frac{\prod_{l\ne i}(a_i-z_l-1)}{\prod_{j\ne r}(a_i-w_j-1)},
\qquad
B_{r|i}=
\frac{\prod_{l\ne i}(a_i-z_l+1)}{\prod_{j\ne r}(a_i-w_j+1)}.
\tag{7}
\]

Both factors in (7) are holomorphic in $a_i$ throughout its source disk; only shifted spectator differences occur in their denominators. The reduced first determinant is independent of the deleted source $a_i$.

The possible mixed-family obstruction cancels exactly. The row-$r$ contribution to $\mathcal N$ at contact supplies

\[
\prod_{j=1}^{K}(a_i-b_j).
\tag{8}
\]

The determinant (4), after setting $w_r=a_i$, remains divisible holomorphically by the same product. At $a_i=b_j$, its two source columns coincide: the marked contact row has entries $H(a_i,q)$, and every other row likewise uses one common function of the source coordinate. Thus (8) and this determinant factor cancel all the denominators $(a_i-b_j)^2$ in (5), including simultaneous source collisions by holomorphic extension.

Finally the complete row/source phase cancels at contact:

\[
\frac{b_{M,t}(w_r)}{b_{M,t}(a_i)}\bigg|_{w_r=a_i}=1,
\qquad
b_{M,t}(x)=h(x)^M e^{-it/[2x(x-1)]}.
\tag{9}
\]

All remaining dependence on $a_i$ is holomorphic inside its source contour. Unmarked second-kernel rows stay on the outer row circle, so their source poles remain outside. Other marked rows use the jointly holomorphic $H$, even if their row contours have already been shrunk. Therefore the subsequent $a_i$ integral of each complete contact residue is zero.

It follows that every marked row circle may be contracted to an arbitrarily small circle around zero, inside all source circles. These contractions can be made sequentially, and all their contact terms vanish after the indicated source integration. This is a statement about the complete integrated contact; it is not pointwise removal of the original contact pole.

## Double row alternation and time degree

After contracting the $k$ marked row contours, write their variables as $x_1,\ldots,x_k$ and choose a common radius $\eta$ smaller than every fixed source radius. All other row and source contours stay fixed. In the marked polydisk, the first determinant and (4) are holomorphic and separately alternating under permutations of the $k$ marked variables. Hence their product is divisible by

\[
\Delta(x)^2,\qquad
\deg\Delta(x)^2=k(k-1).
\tag{10}
\]

The quotients are jointly holomorphic there. The remaining rational prefactor has no marked-row pole at the origin. Each spatial row phase supplies a zero of order $M$, and the $k$ row differentials add degree $k$. Thus the non-time part of the marked-row integral has total degree at least

\[
kM+k(k-1)+k=k(M+k).
\tag{11}
\]

At Taylor order $d$ in the common time, the row energy factors can lower this degree by at most $d$, because each $e(x)=1/[2x(x-1)]$ has only a simple pole at zero. Source and unmarked-row energy factors remain bounded while $\eta\downarrow0$. Consequently the complete order-$d$ integral is bounded by

\[
C_{n,M,d}\,\eta^{k(M+k)-d}.
\tag{12}
\]

Its value is independent of $\eta$ by the contact cancellation. If the exponent is positive, sending $\eta$ to zero proves (3).

This proof uses the common dynamical parameter before contracting the rows. Splitting row and source times independently would destroy the phase cancellation (9), so separate row and source lower bounds cannot simply be added.

## Combined selection rule

The source-analytic deformation (1) preserves the same source alternants and integrated mixed-source collision cancellation as the original second kernel. The independent source shrinking rules therefore still hold coefficientwise in $\lambda$. A nonzero sector coefficient must satisfy all four inequalities

\[
\boxed{
\begin{aligned}
d&\geq k(M+k),\\
d&\geq K(M+K),\\
d&\geq L(L-M),\\
d&\geq L^2+K^2-LK-M(L-K).
\end{aligned}}
\tag{13}
\]

These are simultaneous necessary conditions, equivalently a maximum of the four lower bounds. No additive refinement is asserted.

In particular, at any fixed time degree $d$, the polynomial dependence on the holomorphic-kernel parameter has degree at most

\[
\boxed{
k\leq r_*(M,d):=
\left\lfloor\frac{\sqrt{M^2+4d}-M}{2}\right\rfloor,
}
\tag{14}
\]

at every original order $n$. The existing source rule also gives $n\leq M+2r_*(M,d)$. Static holomorphic-kernel invariance is the case $d=0$ of (14).

## Sharpness for a polynomial kernel

For any integers $M\geq0$ and $k\geq1$, choose original order $n=k$ and the jointly holomorphic polynomial

\[
\boxed{
H_{M,k}(w,q)=\sum_{r=0}^{k-1}w^r q^{M+k-1-r}.
}
\tag{15}
\]

Consider the coefficient $\lambda^k$, so every second-determinant row is marked. Set

\[
d_0=k(M+k),\qquad D_k=\frac{k(k-1)}2.
\]

The determinant in (15) is exactly

\[
\det H_{M,k}(w_i,q_j)
=(-1)^{D_k}\Delta(w)\Delta(q)\prod_jq_j^M.
\tag{16}
\]

At the first allowed time degree $d_0$, every inverse marked-row power must come from the most singular part of its time phase, $\exp[it/(2w)]$. Source time powers, analytic corrections to the row phase, or positive marked-row degrees beyond the two Vandermondes would force a larger time degree.

At this leading degree every shifted sector vanishes. After taking the lowest marked-row coefficient, the first determinant is holomorphic in the shifted source variables $b_j$ for fixed outer $a$ contours. The factor $\mathcal N$ evaluated at the marked origin contributes $\prod_j b_j^k$. The remaining shifted spatial factors and (16) have no negative powers of $b_j$, while mixed denominators stay outside the shrinking $b$ circles. Their contour integrals are therefore zero.

In the pure unshifted sector, shrink the source circles after taking that leading marked-row coefficient. The most singular part of the first determinant is

\[
(1-\kappa)^k\Delta(w)
\det[a_j^{-r-1}]_{r=0}^{k-1}
=(-1)^{D_k}(1-\kappa)^k
\frac{\Delta(w)\Delta(a)}{\prod_j a_j^k}.
\tag{17}
\]

Derivatives of its analytic row prefactors have lower source-pole degree and vanish under this source scaling. The spatial signs from rows and sources cancel, and the remaining source prefactor has leading constant one. The two universal integrals are

\[
\oint\prod_j\frac{da_j}{2\pi i}
\frac{\Delta(a)^2}{\prod_j a_j^k}=(-1)^{D_k}k!,
\tag{18}
\]

\[
[t^{d_0}]\oint\prod_j\frac{dw_j}{2\pi i}
\Delta(w)^2\prod_jw_j^M e^{it/(2w_j)}
=k!\left(\frac i2\right)^{d_0}
\det\left[\frac1{(M+i+j+1)!}\right]_{i,j=0}^{k-1}.
\tag{19}
\]

The factorial determinant is

\[
\det\left[\frac1{(M+i+j+1)!}\right]
=(-1)^{D_k}
\frac{\prod_{j=0}^{k-1}j!}{\prod_{j=0}^{k-1}(M+k+j)!}.
\tag{20}
\]

For example, multiply row $i$ by $(M+i+k)!$. Column $j$ becomes a monic polynomial in $M+i$ of degree $k-j-1$. Its reversed-degree Vandermonde gives (20).

Restoring the original factor $\kappa^{M-k}/[2^k(k!)^2]$, equations (16)–(20) give the complete sector-summed coefficient

\[
\boxed{
[\lambda^k t^{k(M+k)}]Q_k^{(\lambda)}(\kappa;M,t)
=\frac{\kappa^{M-k}(1-\kappa)^k}{2^k}
\left(\frac i2\right)^{k(M+k)}
\frac{\prod_{j=0}^{k-1}j!}{\prod_{j=0}^{k-1}(M+k+j)!}.
}
\tag{21}
\]

It is nonzero as an analytic function of $\kappa$ near one. Thus the threshold in (3) cannot be increased for arbitrary jointly holomorphic $H$. Its order-$k$ counting zero also shows why this universal sharpness is not a claim that the physical spin Hessian sees every first allowed holomorphic-row coefficient.

## Scope

The theorem gives a new grading of the complete dynamical defect caused by a holomorphic second-kernel addition, at each unchanged integration order. It proves the quadratic onset $k(M+k)$ and the finite defect-degree cutoff (14), while preserving both source families and all contact cancellation partners.

The specific regular part in (2) has additional algebraic structure and can have further cancellations. Equation (21) uses a different polynomial kernel chosen to test the universal theorem. Neither that example nor the general delay estimates the actual defect at large time, controls a sum of long trains, or identifies the stationary KPZ function.
