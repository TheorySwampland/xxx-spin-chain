# Rational source pole residue

Date: 2026-11-15. Status: exact rational residue calculation with both source families and the spin mark retained; not independently reviewed. No numerical quadrature or simulation was performed. The stationary KPZ statement remains open.

The [physical rational source](physical-rational-source.md) makes the normally convergent master-equation series a fixed-time representation of the longitudinal correlation. The [bare pole-train phase](rational-pole-train.md) does not determine which poles or residues survive its determinants. This note classifies the actual row–source poles and evaluates a complete surviving residue family. The companion [pair-train calculation](rational-pair-train-source.md) treats two integration rows differing by one, and the [arbitrary row-train formula](rational-row-train-residue.md) evaluates consecutive trains of any finite length.

## Actual pole divisor

Use the source sector

\[
z=(a_1,\ldots,a_\ell,1+b_1,\ldots,1+b_r),
\qquad q=(a,b),\qquad n=\ell+r.
\]

Write

\[
D_-(w_j)=\prod_{i=1}^n(w_j-w_i-1),\qquad
D_+(w_j)=\prod_{i=1}^n(w_j-w_i+1).
\]

Cancel the corresponding numerator in each entry of the first determinant before identifying its poles:

\[
M_\kappa(j,k)=
\frac{\prod_{h\ne k}(w_j-z_h-1)}{(w_j-z_k)D_-(w_j)}
+\kappa\frac{\prod_{h\ne k}(w_j-z_h+1)}{(w_j-z_k)D_+(w_j)}.
\tag{1}
\]

Thus $M_\kappa$ has no generic divisor $w_j=z_k\pm1$. Its row–source poles are at $w_j=z_k$.

The source-contour factorization can likewise be written without any apparent canceled divisor. Define

\[
C_{\ell,r}(a,b)=
\frac{(-1)^{\ell r}}{
\prod_{i,i'}(a_i-a_{i'}-1)
\prod_{h,h'}(b_h-b_{h'}-1)
\prod_{i,h}(b_h-a_i)^2}.
\tag{2}
\]

Let $K$ have its first $\ell$ columns indexed by $a$ and its remaining $r$ columns indexed by $b$:

\[
K_{j,a_k}=
\frac{\prod_{i\ne k}(w_j-a_i-1)\prod_h(w_j-b_h)}
{(w_j-a_k)(w_j-a_k+1)},
\tag{3}
\]

\[
K_{j,b_k}=
\frac{\prod_i(w_j-a_i-1)\prod_{h\ne k}(w_j-b_h)}
{(w_j-b_k-1)(w_j-b_k+1)}.
\tag{4}
\]

Indeed, multiply row $j$ of $[g(w_j-q_k)]$ by

\[
N_j=\prod_i(w_j-a_i-1)\prod_h(w_j-b_h).
\]

The factor $w_j-a_k-1$ cancels in an $a_k$ column, and $w_j-b_k$ cancels in a $b_k$ column. Consequently the complete coefficient integrand, omitting only its differential and constant $1/[2^n(n!)^2]$, is exactly

\[
\boxed{
\mathcal I_\kappa
=\kappa^{m-\ell}C_{\ell,r}(a,b)
\prod_j\frac{b_{m,t}(w_j)}{b_{m,t}(z_j)}
\det M_\kappa\det K.
}
\tag{5}
\]

In particular the actual generic row–source pole list is:

| Source column | Pole location | Maximum order |
| --- | --- | --- |
| $a_k$ | $w_j=a_k$ | two |
| $a_k$ | $w_j=a_k-1$ | one |
| $b_k$, with original position $z_k=1+b_k$ | $w_j=b_k+1$ | two |
| $b_k$, with original position $z_k=1+b_k$ | $w_j=b_k-1$ | one |

The apparent poles at $w_j=a_k+1$ and $w_j=b_k$ are absent as divisors of the full integrand. At intersections another listed divisor can still pass through the same point; this is a generic-divisor assertion and does not discard such intersections. The shifted row–row poles in $D_\pm$ remain a separate issue.

## Complete simple residue

Fix a source label $k$ and put $v=q_k-1$. Assume initially that all other listed divisors are separated. Only column $k$ of row $j$ of $K$ is singular there. Its residue is

\[
\rho_{a_k}
=-\prod_{i\ne k}(a_k-a_i-2)\prod_h(a_k-b_h-1),
\tag{6}
\]

\[
\rho_{b_k}
=-\frac12\prod_i(b_k-a_i-2)\prod_{h\ne k}(b_k-b_h-1).
\tag{7}
\]

Let $K^{j|k}$ denote the row and column minor, and evaluate every remaining occurrence of $w_j$ at $v$. Cofactor expansion gives the exact residue

\[
\boxed{
\operatorname*{Res}_{w_j=q_k-1}\mathcal I_\kappa
=(-1)^{j+k}\rho_k C_{\ell,r}\,
\kappa^{m-\ell}e^{itE_v}W_v^m
\det M_\kappa\det K^{j|k}.
}
\tag{8}
\]

Here $W_v=\prod h(w_i)/h(z_i)$ and $E_v=\sum[e(z_i)-e(w_i)]$, after that substitution. Equation (8) includes the complete first determinant. It is not a residue of its bare phase or of one forest edge.

To display the spin mark, use the exact polynomial divisibility

\[
T_\kappa=\frac{\det M_\kappa}{\kappa-1},
\qquad T_1=\left.\partial_\kappa\det M_\kappa\right|_1,
\]

from the [source determinant identity](rational-determinant-source.md). Put $d(W)=W+W^{-1}-2$. Counting differentiation and the centered spatial difference commute with the local residue, and (8) gives

\[
\begin{aligned}
&2\Delta_m\left.\partial_\kappa^2
\operatorname*{Res}_{w_j=q_k-1}\mathcal I_\kappa\right|_1\\
&\quad=4(-1)^{j+k}\rho_k C_{\ell,r}
e^{itE_v}W_v^m\det K^{j|k}
\left\{
d(W_v)\big[(m-\ell)T_1+T'_1\big]
+(W_v-W_v^{-1})T_1
\right\}.
\tag{9}
\end{aligned}
\]

All quantities on the right are evaluated on the pole. This is an arbitrary-order formula; it preserves both source families and the determinant zero. It does not simplify to the original order-$(n-1)$ integrand. For example, deleting the pinned row and its source multiplies the two spectator-row terms of $M$ by different factors. If the pinned source is $z_k=q_k+\sigma$, $\sigma\in\{0,1\}$, those factors are

\[
\frac{w_i-q_k-\sigma-1}{w_i-q_k},
\qquad
\frac{w_i-q_k-\sigma+1}{w_i-q_k+2}.
\tag{10}
\]

This mismatch is one explicit obstruction to replacing the residue by an undeformed smaller determinant or a scalar train fugacity.

## A source-integrated surviving family

At $n=1$, (5) is particularly transparent. In the unshifted sector put $d=w-a$; in the shifted sector put $d=w-b-1$. The two exact integrands are respectively

\[
\mathcal I_\kappa^{(a)}
=-\frac{\kappa^{m-1}(\kappa-1)}{d^2(d+1)}
\frac{b_{m,t}(w)}{b_{m,t}(a)},
\tag{11}
\]

\[
\mathcal I_\kappa^{(b)}
=-\frac{\kappa^m(\kappa-1)}{d^2(d+2)}
\frac{b_{m,t}(w)}{b_{m,t}(b+1)}.
\tag{12}
\]

Their simple shifted residues are

\[
\operatorname*{Res}_{w=a-1}\mathcal I_\kappa^{(a)}
=-\kappa^{m-1}(\kappa-1)
\frac{b_{m,t}(a-1)}{b_{m,t}(a)},
\tag{13}
\]

\[
\operatorname*{Res}_{w=b-1}\mathcal I_\kappa^{(b)}
=-\frac14\kappa^m(\kappa-1)
\frac{b_{m,t}(b-1)}{b_{m,t}(b+1)}.
\tag{14}
\]

Both generally have nonzero pointwise spin marks. They also illustrate why the mixed-source collision cancellation does not apply: the relevant phase ratios still have an essential source singularity at nonzero time.

There is a complete source-contour evaluation at $t=0$. Set

\[
W_a(a)=\frac{(a-1)^2}{a(a-2)},
\qquad
W_b(b)=\frac{b(b-1)}{(b-2)(b+1)},
\qquad
c_m=\frac{\binom{2m}{m}}{4^m}.
\tag{15}
\]

For every integer $m\geq0$, $W_b(b)^m$ is holomorphic at zero, so the entire shifted-family source integral of (14) vanishes. For the other source family,

\[
\boxed{
\oint\frac{da}{2\pi i}W_a(a)^m=-mc_m.
}
\tag{16}
\]

For a direct proof, $W_a=1+[a(a-2)]^{-1}$, and the generating function of the residues in (16) is

\[
\operatorname*{Res}_{a=0}\frac1{1-xW_a(a)}
=-\frac{x}{2(1-x)^{3/2}}.
\tag{17}
\]

The residue can be computed at the root $a=1-(1-x)^{-1/2}$ of $(1-x)a(a-2)-x=0$ which lies near zero. The identity is initially valid for small $x$ on a fixed source circle and then coefficientwise. Differentiating the central-binomial generating function $(1-x)^{-1/2}=\sum c_mx^m$ proves (16).

Include the original normalization $1/2$ at order one. Equations (13)–(16), with both source sectors integrated, give the generating residue

\[
\mathcal R_\kappa(m,0)
=\frac12\kappa^{m-1}(\kappa-1)mc_m.
\tag{18}
\]

Its second counting derivative is $m(m-1)c_m$. Since $c_{m+1}=(2m+1)c_m/[2(m+1)]$, its exact spin mark is

\[
\boxed{
2\Delta_m\left.\partial_\kappa^2
\mathcal R_\kappa(m,0)\right|_1
=\frac{3m}{2m-1}\frac{\binom{2m}{m}}{4^m},
\qquad m\geq1.
}
\tag{19}
\]

In particular it is $3/2$ at $m=1$, and is nonzero at every positive separation. Thus neither the counting zero, the complete spin mark, nor the sum over both source contour families universally annihilates the genuine simple shifted poles.

## Dynamic residue after time subtraction

The same family is not merely a static term removed by subtracting the $t=0$ generating function. Define the exact source integrals

\[
A_m(t)=\operatorname*{Res}_{u=0}
\exp\left[-\frac{it}{u(u-1)(u-2)}\right]W_a(u)^m,
\tag{20}
\]

\[
B_m(t)=\operatorname*{Res}_{u=0}
\exp\left[-\frac{it(2u-1)}{u(u-1)(u-2)(u+1)}\right]W_b(u)^m.
\tag{21}
\]

These exponents are exactly $-it[e(u-1)-e(u)]$ and $-it[e(u-1)-e(u+1)]$. Equations (13)–(14), including both sectors and normalization, give

\[
\mathcal R_\kappa(m,t)
=-\frac12(\kappa-1)
\left[\kappa^{m-1}A_m(t)+\frac14\kappa^m B_m(t)\right],
\tag{22}
\]

\[
q_m(t):=\left.\partial_\kappa^2\mathcal R_\kappa(m,t)\right|_1
=-(m-1)A_m(t)-\frac m4 B_m(t).
\tag{23}
\]

Every time coefficient is a finite exact coefficient extraction:

\[
[t^k]A_m(t)=\frac{(-i)^k}{k!}
[u^{m+k-1}](u-1)^{2m-k}(u-2)^{-m-k},
\tag{24}
\]

\[
[t^k]B_m(t)=\frac{(-i)^k}{k!}
[u^{k-m-1}](2u-1)^k(u-1)^{m-k}
(u-2)^{-m-k}(u+1)^{-m-k}.
\tag{25}
\]

A negative requested Taylor power means zero. These formulas follow by expanding only the exponential and collecting the explicit power of $u$; all remaining factors are holomorphic at zero. They also give a recurrence-free exact procedure at arbitrary jet order for this residue family. At the two lowest positive orders they give:

| $k$ | $m$ | $[t^k]A_m$ | $[t^k]B_m$ | $[t^k]q_m$ |
| --- | --- | --- | --- | --- |
| $1$ | $0$ | $-i/2$ | $i/2$ | $-i/2$ |
| $1$ | $1$ | $0$ | $0$ | $0$ |
| $1$ | $2$ | $0$ | $0$ | $0$ |
| $2$ | $0$ | $-3/8$ | $3/8$ | $-3/8$ |
| $2$ | $1$ | $3/32$ | $-1/16$ | $1/64$ |
| $2$ | $2$ | $1/64$ | $0$ | $-1/64$ |

The entries were obtained by exact rational coefficient extraction, with a symbolic residue calculation as the implementation; no approximate evaluation enters. Therefore the complete source-integrated mark of this ordered source-pole family at spin separation one is

\[
\boxed{
2[q_2(t)-2q_1(t)+q_0(t)]
=\frac32-it-\frac{27}{32}t^2+O(t^3).
}
\tag{26}
\]

Time subtraction removes $3/2$ but leaves both displayed dynamic terms. The imaginary odd term is another direct indication that an individual contour residue family is not a separate physical correlation: further deformation terms must restore the reality and time symmetry of the full spin correlation.

## Meaning for a train reorganization

The original compact $w$ contours do not cross the poles evaluated above. These are exact residues available to a future contour deformation, not extra terms to append to the compact series. A legitimate deformation must specify its cycles, orientations, remaining contour integrals, essential singularities, and every crossed divisor. Equation (19) is an especially sharp warning against interpreting a surviving residue as an isolated physical weight: it has a nonzero spatial tail at $t=0$, whereas the physical off-site correlation is exactly zero. If this family is introduced by a valid reorganization, other deformation pieces must cancel it.

The calculation proves an exact source-specific cancellation of two apparent pole divisors, gives arbitrary-order marked residues at the surviving simple source poles, and exhibits a complete source-integrated nonvanishing family. It supplies no positivity, dominance, uniform giant-train bound, or large-time profile. Those require a contour reorganization with its cancellations and unbounded train lengths controlled together.
