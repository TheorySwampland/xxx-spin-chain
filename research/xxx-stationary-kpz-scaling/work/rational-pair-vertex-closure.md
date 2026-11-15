# Rational pair vertex closure

Date: 2026-11-15. Status: exact local pair factorization and limited operator-closure obstruction, not independently reviewed. No numerical calculation was performed. The stationary KPZ profile remains unresolved.

The compact marked pair has a decomposable first-determinant two-form. Its three residue channels therefore do not furnish a local Plücker obstruction. However, its two-plane depends explicitly on every spectator, and a direct extension of the bounded Gaussian Fredholm construction develops a fourth-order pair-center singularity. The source-preserving pair insertion is also quartic in two independent determinant source families; integrating additional Gaussian fermions cannot turn that local insertion into a quadratic one. These statements restrict specific closure mechanisms, rather than exclude a finite-component Fredholm identity obtained by a different reorganization.

The input is the exact pair residue in [the row-train note](rational-row-train-residue.md), the simultaneous-residue prescription in [the multitrain first-determinant note](rational-multitrain-first-determinant.md), and the complete compact gas from [the higher-mark telescope](rational-higher-marked-anchor-telescoping.md). The source families remain $z=(a,1+b)$ and $q=(a,b)$, and the explicit counting prefactor remains $\kappa^{m-\ell}$.

## Local vertex

Write the physical pair as $(u,u+1)$, so its promoted top is $v=u+1$. Set

\[
Q(x)=\prod_{k=1}^{N}(x-z_k),\qquad
P_{\mathrm{out}}(x)=\prod_{y\text{ outside the selected pair}}(x-y),
\qquad R(x)=\frac{Q(x)}{P_{\mathrm{out}}(x)},
\qquad C(x)_k=\frac1{(x-z_k)(x-z_k+1)}.
\tag{1}
\]

All outside rows are evaluated at the fused physical pair. Put

\[
A=\kappa R(u)R(u+1),\qquad
B=\frac12R(u-1)R(u),\qquad
D=-\frac{\kappa^2}{2}R(u+1)R(u+2).
\tag{2}
\]

With the common row placed first, the exact first-determinant residue two-form is

\[
\boxed{
\Omega(u)
=A\,C(u)\wedge C'(u)
+B\,C(u)\wedge C(u-1)
+D\,C(u)\wedge C(u+1)
=C(u)\wedge\big[A C'(u)+B C(u-1)+D C(u+1)\big].
}
\tag{3}
\]

The positive sign of $B$ is essential: the original residue has coefficient $-R(u-1)R(u)/2$ multiplying the row order $[C(u-1),C(u)]$. Reordering those two rows gives (3). Formula (3) uses the residue coordinate $x_+-x_--1$ with the bottom held fixed, consistently with the compact gas.

Thus the local branch alphabet has three elements:

| Branch | Ordered first-determinant row pair | Coefficient | Coefficient evaluation nodes |
| --- | --- | --- | --- |
| $0$ | $[C(u),C'(u)]$ | $\kappa R(u)R(u+1)$ | $\{u,u+1\}$ |
| $-$ | $[C(u),C(u-1)]$ | $R(u-1)R(u)/2$ | $\{u-1,u\}$ |
| $+$ | $[C(u),C(u+1)]$ | $-\kappa^2R(u+1)R(u+2)/2$ | $\{u+1,u+2\}$ |

In every branch the second determinant retains the same ordered pair

\[
B_-(u)_k=g(u-q_k)+\tfrac12g(u+1-q_k),\qquad
B_+(u)_k=g(u+2-q_k)+\tfrac12g(u+1-q_k),
\qquad g(x)=\frac1{x(x^2-1)}.
\tag{4}
\]

The physical phase is still the one at $(u,u+1)$; neither $u-1$ nor $u+2$ introduced in (3) receives a physical phase. The branch decomposition changes neither source family nor the scalar source dressing. For $p$ singleton vertices and $j$ pair vertices, its occupation coefficient remains

\[
\frac{(\zeta-1)^j}{2^{p+3j}p!j!\ell!r!},
\qquad \ell+r=p+2j.
\tag{5}
\]

For several disjoint pairs, expand (3) for each pair with its actual $P_{\mathrm{out}}$. This is the simultaneous residue, not a product of isolated two-row residues: the prefix-row proof permits all pair fusions while retaining the other fused rows in each outside polynomial. A derivative of an outside row or scalar coefficient at an internal pair fusion multiplies a determinant with duplicate singular rows and vanishes. All cross-pair dependence in (1) therefore remains in the branch coefficients.

## Spectator dependence

On the generic chart $A\ne0$, normalize (3) as

\[
\frac{\Omega(u)}{A}
=C(u)\wedge\big[C'(u)+r_-(u)C(u-1)+r_+(u)C(u+1)\big],
\]

\[
\boxed{
r_-(u)=\frac{R(u-1)}{2\kappa R(u+1)},\qquad
r_+(u)=-\frac{\kappa R(u+2)}{2R(u)}.
}
\tag{6}
\]

Adding one physical spectator $w$ to $P_{\mathrm{out}}$, with $Q$ held fixed, multiplies these two coefficients by

\[
\boxed{
\frac{r_-^{\mathrm{new}}}{r_-^{\mathrm{old}}}
=\frac{u+1-w}{u-1-w},\qquad
\frac{r_+^{\mathrm{new}}}{r_+^{\mathrm{old}}}
=\frac{u-w}{u+2-w}.
}
\tag{7}
\]

Here “adding” is an algebraic comparison of the outside-polynomial factor, not a change of the balanced source order. A new physical pair $(v-1,v)$ contributes the products

\[
\boxed{
\frac{r_-^{\mathrm{new}}}{r_-^{\mathrm{old}}}
=\frac{(u+2-v)(u+1-v)}{(u-v)(u-1-v)},\qquad
\frac{r_+^{\mathrm{new}}}{r_+^{\mathrm{old}}}
=\frac{(u+1-v)(u-v)}{(u+3-v)(u+2-v)}.
}
\tag{8}
\]

For generic source evaluations with sufficiently many columns, the rows $C(u)$, $C'(u)$, $C(u-1)$ and $C(u+1)$ are linearly independent. This follows directly from their rational source-variable poles: $C(u-1)$ has the unique endpoint pole at $z=u-1$, $C(u+1)$ has the unique endpoint pole at $z=u+2$, and $C'(u)$ has double poles absent from $C(u)$. Thus (7) generally changes the two-plane in (3), not only its scalar normalization. A construction assigning one fixed local pair two-plane independently of the spectators does not reproduce the actual first determinant.

Equations (7)–(8) are compatible with an interacting auxiliary-field construction. They do not forbid three branch labels; their role is to specify the cross factors that such a construction must keep.

## Diagonal singularity of the direct Gaussian extension

The branch coefficients factor into source products and interactions with the physical outside rows. Consider two branch-$0$ pairs with bottoms $u,u'$ and let $d=u-u'$. Their mutual contribution from the two outside polynomials is exactly

\[
\begin{aligned}
J_{00}(d)
&=\left[\prod_{x\in\{u,u+1\}}\prod_{y\in\{u',u'+1\}}(x-y)
\prod_{x\in\{u',u'+1\}}\prod_{y\in\{u,u+1\}}(x-y)\right]^{-1}\\
&=\boxed{\frac1{d^4(d^2-1)^2}}.
\end{aligned}
\tag{9}
\]

Both canonical promoted-root variables lie on the same circle, so $d$ can approach zero. A logarithm reproducing (9) contains $-4\log d$. This differs from the uniformly bounded covariance remainder and bounded multipliers used in [the Gaussian Fredholm source](gaussian-fredholm-source.md).

The singularity in (9) is canceled inside the complete determinant expression. For any analytic row vector $f$, Taylor subtraction gives

\[
\begin{aligned}
&\det[f(u),f'(u),f(u+h),f'(u+h),\ldots]\\
&\hspace{10mm}
=\frac{h^4}{12}\det[f(u),f'(u),f''(u),f'''(u),\ldots]+O(h^5).
\end{aligned}
\tag{10}
\]

Indeed, after subtracting $f(u)+hf'(u)$ from the third row and $f'(u)$ from the fourth, their leading $h^3$ wedge vanishes; their $h^4$ coefficient is $1/4-1/6=1/12$. Apply this with $f=C$. The decorated second determinant additionally obeys

\[
\det[B_-(u),B_+(u),B_-(u+h),B_+(u+h),\ldots]
=O(h^2)
\tag{11}
\]

by subtracting each repeated row. For generic remaining data all other factors of this two-pair branch are holomorphic. Consequently the product of (9) and the two determinants is $O(h^2)$ at this collision. Separating the scalar interaction before taking these determinant zeros discards the cancellation needed for a bounded pair multiplier.

There is a quantitative obstruction to retaining the old Gaussian estimate. Suppose random multipliers $V_\delta(u)$ reproduce $J_{00}(u-u')$ at separations at least $\delta$, in particular at some pair of points with $|u-u'|\asymp\delta$. Cauchy–Schwarz gives

\[
|J_{00}(u-u')|
=|\mathbb E[V_\delta(u)V_\delta(u')]|\leq
\big(\mathbb E|V_\delta(u)|^2\,\mathbb E|V_\delta(u')|^2\big)^{1/2}.
\]

Hence, for small $\delta$,

\[
\boxed{
\sup_u\mathbb E|V_\delta(u)|^2\geq c\delta^{-4},\qquad
\sup_u\|V_\delta(u)\|_{L^2}\geq c\delta^{-2}.
}
\tag{12}
\]

This excludes a direct pair-field extension with uniformly bounded second moments on the common pair circle. It does not exclude a distributional Gaussian field with renormalized vertices, a contour-dependent regularization followed by the full determinant cancellation, or a different factorization that first absorbs (10). In the last option, the normalized confluent determinant must itself be retained; it is not an ordinary determinant with independently assigned one-vertex rows.

## Limited Gaussian fermion obstruction

To make the source-preserving condition precise, introduce two independent formal Grassmann source families $\theta_1,\ldots,\theta_N$ and $\chi_1,\ldots,\chi_N$ for the first and second determinants. These formal variables are distinct from the spectral source coordinates $z,q$. For a row $F$, write $F[\theta]=\sum_kF_k\theta_k$, and similarly for $\chi$. The actual local pair insertion is

\[
\boxed{
\mathcal V_u
=C(u)[\theta]\,
\big[A C'(u)+B C(u-1)+D C(u+1)\big][\theta]\,
B_-(u)[\chi]\,B_+(u)[\chi].
}
\tag{13}
\]

Its bidegree is $(2,2)$. In particular it contains no bilinear term in the retained source families. Products are ordered with both $\theta$ factors before both $\chi$ factors, so its $\theta_1\theta_2\chi_1\chi_2$ coefficient at $N=2$ is exactly the first residue times the ordered second determinant.

This quartic coefficient is not identically zero. With only one physical pair and $N=2$, the exact compressed first determinant is

\[
\operatorname{Res}_{\mathrm{pair}}\det M_\kappa
=\frac{(z_2-z_1)(\kappa-1)\,[\kappa Q(u+1)-Q(u)]}
{Q(u)Q(u+1)}.
\tag{14}
\]

The two rows in (4), regarded as rational functions of $q$, are linearly independent: $B_-$ has a pole at $q=u-1$ absent from $B_+$, while $B_+$ has a pole at $q=u+3$ absent from $B_-$. Thus their two-column evaluation determinant is generically nonzero on the source analytic domain. Equation (14) vanishes at $\kappa=1$ but is a nonzero counting-field germ. The required explicit counting prefactor does not erase its second derivative: writing $d=m-\ell$, its first-determinant part has

\[
\left.\partial_\kappa^2
\big[\kappa^d\operatorname{Res}_{\mathrm{pair}}\det M_\kappa\big]\right|_{\kappa=1}
=\frac{2(z_2-z_1)\big[(d+1)Q(u+1)-dQ(u)\big]}
{Q(u)Q(u+1)},
\tag{15}
\]

which is again generically nonzero. This is a local source statement; no nonvanishing of every fully integrated physical specialization is inferred.

Temporarily give singleton insertion an independent bookkeeping activity and set that activity to zero. Keep the local pair activity $\eta$ and the two independent retained source families. At first order in $\eta$, the local source functional contains $\eta\mathcal V_u$ and no pair-induced bilinear. A normalized Gaussian fermionic functional has the form

\[
\exp\!\left(\tfrac12\Xi^{\mathsf T}K(\eta)\Xi\right),\qquad
\Xi=(\theta,\chi),
\tag{16}
\]

with $K(0)=0$ in this comparison. Absence of a bilinear at order $\eta$ forces $K'(0)=0$, so (16) has no quartic term at that order. It cannot reproduce (13). The same conclusion holds after integrating additional Gaussian fermions whenever their normalized source functional is defined: completing the square gives another quadratic exponent in the retained variables, by its Schur complement. Equivalently, the formal logarithm of the actual local insertion has a nonzero quartic coefficient, whereas that of (16) does not.

The restriction is local and source preserving. It applies to a representation required to reproduce the insertion at each $u$, or after multiplication by arbitrary local pair test sources. It does not exclude an identity only for the final scalar partition function after spectral integration. It does not exclude a non-Gaussian auxiliary average; the existing complex Gaussian multiplier average is an average of different fermionic quadratic expressions and need not itself be fermionic Gaussian. It also does not exclude a Pfaffian construction that changes the retained observables or introduces non-Gaussian pair constraints. No generic no-go theorem for finite-component Fredholm or Pfaffian representations follows.

## Consequence for the next operator construction

The three branch labels and the exact ratios (7)–(8) provide a finite local description of the actual pair. They retain $\kappa^{m-\ell}$, both source determinants, the physical offsite row and all cross-pair weights. A direct independent-pair kernel loses (7)–(8); the unchanged bounded Gaussian construction fails at (9)–(12); a local quadratic fermion replacement loses (13).

A source-preserving continuation must therefore handle an interacting quartic pair vertex or absorb its confluent diagonal cancellation before attempting a Fredholm or Pfaffian closure. The quantitative bound (12) concerns an auxiliary diagonal regularization only. It is not a time exponent, a dominant-order estimate, or a stationary KPZ asymptotic. The convergent compact gas and its full counting, spatial-difference and time-subtraction operations remain available from the existing marked-series theorem, but the collective large-time response is still unevaluated.
