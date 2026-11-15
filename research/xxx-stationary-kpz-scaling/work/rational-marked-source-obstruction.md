# Rational marked source obstruction

Date: 2026-11-15. Status: an exact source-integrated calculation at original order one, not independently reviewed. No numerical simulation or quadrature was performed.

The physical holomorphic addition in [the marked-row theorem](rational-holomorphic-row-delay.md) already exhibits a genuine obstruction to continuing its source-integrated Bessel amplitude to the unit momentum disk. At order one, both source integrals are exact negative Laurent projections. Their original small source bands disappear, but a singularity remains at $w=-1$, or $x=w/(w-1)=1/2$. The full counting Hessian, spatial difference and time subtraction do not remove it. This does not exclude a continuation that retains explicit anchor corrections or cancellation between different original orders.

## Exact marked coefficient

Write $b_M(u)=b_{M,t}(u)$, with the convention of [the Bessel transform](rational-origin-bessel-transform.md), and let

\[
H(d)=\frac12\left(\frac1{d-1}+\frac1{d+1}\right)
=\frac{d}{d^2-1}.
\tag{1}
\]

At original order $n=1$, the coefficient of the addition $\lambda H$ has one marked row. The exact unshifted and shifted integrands, before the original normalization $1/2$, are

\[
\mathcal I_H^{(a)}
=-\kappa^{M-1}(\kappa-1)
\frac{b_M(w)}{b_M(a)}\frac1{w-a+1},
\tag{2}
\]

\[
\mathcal I_H^{(b)}
=-\kappa^M(\kappa-1)
\frac{b_M(w)}{b_M(1+b)}
\frac{(w-b)^2}{(w-b-1)^2(w-b+1)}.
\tag{3}
\]

Indeed, the first determinant is $(\kappa-1)/(w-z)$. The complete source prefactor is $-(w-a-1)$ in (2) and $-\kappa(w-b)$ in (3), before the common $\kappa^{M-1}$. Multiplication by (1) gives the displayed formulas. The unshifted contact $w=a$ cancels pointwise in this particular one-row marked coefficient; no extension of that cancellation to more rows is assumed.

For a function holomorphic in a punctured neighborhood of zero, define its negative Laurent projection by

\[
(P_-f)(v)=\sum_{j\geq1}[u^{-j}]f(u)\,v^{-j}.
\tag{4}
\]

Set

\[
\begin{aligned}
f_M(u)&=b_M(u)^{-1}
=\left(\frac{u-1}{u}\right)^M
\exp\left[\frac{it}{2u(u-1)}\right],\\
g_M(u)&=b_M(1+u)^{-1}
=\left(\frac{u}{u+1}\right)^M
\exp\left[\frac{it}{2u(u+1)}\right],\\
F_M&=P_-f_M,\qquad G_M=P_-g_M.
\end{aligned}
\tag{5}
\]

Both negative Laurent series converge on every compact subset of $v\ne0$. For an initial circle $|u|=\varepsilon<|v|$, geometric expansion gives

\[
\oint\frac{du}{2\pi i}\frac{f(u)}{v-u}=P_-f(v),
\qquad
\oint\frac{du}{2\pi i}\frac{f(u)}{(v-u)^2}=-(P_-f)'(v).
\tag{6}
\]

The elementary partial fraction identity

\[
\frac{v^2}{(v-1)^2(v+1)}
=\frac1{4(v+1)}+\frac3{4(v-1)}+\frac1{2(v-1)^2}
\tag{7}
\]

therefore integrates both source families exactly. Define $\mathscr D_{\kappa,M,t}(w)$ so that its row integral is the complete normalized marked coefficient, $\oint dw\,\mathscr D/(2\pi i)=[\lambda]Q_1^{(\lambda)}(\kappa;M,t)$. Then

\[
\boxed{
\begin{aligned}
\mathscr D_{\kappa,M,t}(w)
=-\frac{\kappa-1}{2}b_M(w)
\bigg\{&\kappa^{M-1}F_M(w+1)\\
&+\kappa^M\left[
\frac14G_M(w+1)+\frac34G_M(w-1)-\frac12G'_M(w-1)
\right]\bigg\}.
\end{aligned}
}
\tag{8}
\]

The formula holds on the original row circle and supplies its exact analytic continuation. No source family, counting factor, spatial power or occupation normalization has been discarded. The bracket in (8) is holomorphic on $\mathbb C\setminus\{-1,1\}$; the separate row phase retains its original singularities at zero and one.

## Shifted singularity and spin mark

Put $y=w+1$. The terms $G_M(w-1)$ and $G'_M(w-1)$ are holomorphic near $y=0$. Also $F_M-f_M$ and $G_M-g_M$ are holomorphic there. Since $b_M(y-1)$ is holomorphic and nonzero near $y=0$, (8) has, modulo a function holomorphic near $y=0$, the exact representative

\[
-\frac{\kappa-1}{2}
\left[
\kappa^{M-1}W_a(y)^M E_a(y,t)
+\frac{\kappa^M}{4}W_b(y)^M E_b(y,t)
\right],
\tag{9}
\]

where

\[
\begin{aligned}
W_a(y)&=\frac{(y-1)^2}{y(y-2)},&
E_a(y,t)&=\exp\left[-\frac{it}{y(y-1)(y-2)}\right],\\
W_b(y)&=\frac{y(y-1)}{(y-2)(y+1)},&
E_b(y,t)&=\exp\left[-\frac{it(2y-1)}{y(y-1)(y-2)(y+1)}\right].
\end{aligned}
\tag{10}
\]

These are the same actual shifted-source phase ratios that appear in [the surviving source-pole family](rational-source-pole-residue.md). In particular, this continuation has retained that family rather than making its contour contribution vanish.

Let the source-integrated, time-subtracted spin density be

\[
\mathscr S_{m,t}(w)
=2\Delta_m\left.\partial_\kappa^2
\big[\mathscr D_{\kappa,m,t}(w)-\mathscr D_{\kappa,m,0}(w)\big]
\right|_{\kappa=1},\qquad m\geq1.
\tag{11}
\]

Here $\Delta_m$ acts on every occurrence of the generating separation, including $b_M$, $F_M$ and $G_M$. If $d(W)=W+W^{-1}-2$, its full singular part near $w=-1$ is represented by

\[
\begin{aligned}
&-2W_a^m(E_a-1)
\big[(m-1)d(W_a)+W_a-W_a^{-1}\big]\\
&\quad-\frac12W_b^m(E_b-1)
\big[m\,d(W_b)+W_b-W_b^{-1}\big].
\end{aligned}
\tag{12}
\]

All statements about singular parts here mean equality modulo a function holomorphic near $y=0$. Equation (12) follows directly from (9) and

\[
\Delta_m\big[(m-c)W^m\big]
=W^m\big[(m-c)d(W)+W-W^{-1}\big].
\tag{13}
\]

An especially direct noncancellation test is its first time coefficient:

\[
\boxed{
[t]\mathscr S_{m,t}(y-1)
=\frac{(-1)^{m+1}im}{2^{m+1}}\,y^{-m-2}
+O(y^{-m-1}),\qquad m\geq1.
}
\tag{14}
\]

For a derivation retaining the source projection, the $M=m+1$ unshifted term is the only term of the stencil with a pole of order $m+2$. Its source coefficient is

\[
[t]f_{m+1}(y)=\frac i2\frac{(y-1)^m}{y^{m+2}},
\]

and $b_{m+1,0}(-1)=2^{-m-1}$. The normalized counting Hessian supplies $-m$, and the spatial stencil supplies $2$, giving (14). At this time order, $G_M=0$ for $M\geq1$; the possible $M=0$ shifted term is killed by its counting factor $M$. Thus the other source family cannot cancel the leading pole.

For every fixed nonzero real $t$, the obstruction is essential rather than a finite pole. The two phases in (10) have local forms

\[
E_a=e^{-it/(2y)}e^{O(1)},\qquad
E_b=e^{it/(2y)}e^{O(1)}.
\tag{15}
\]

The rational coefficient of $E_a$ in (12) is nonzero for every $m\geq1$: its leading term is proportional to $mW_a^{m+1}$. Along a complex ray where $e^{-it/(2y)}$ grows exponentially and $e^{it/(2y)}$ decays, a nonzero rational coefficient cannot cancel this growth. The resulting singularity is essential. The same argument applies to (8) before counting differentiation for generic $\kappa\ne1$.

## Consequence for continuation

The momentum map sends this genuine singularity to $x=1/2$; its Jacobian and the Bessel amplitude's factor $(1-x)^{-2}$ are regular and nonzero there. Therefore the actual marked coefficient and its complete spin source do not admit ordinary holomorphic continuation of their source-integrated Bessel amplitude to the unit disk. Removing the original source-contact bands does not suffice to justify the unweighted unitary estimate.

A finite Laurent principal-part subtraction cannot remove (15). A finite vector of explicit source-contact functions could retain the two exponentials in (9), so this calculation does not exclude every finite-rank or Riemann–Hilbert formulation. It specifies what such a formulation must keep. Moreover, a correction whose product with the row phase is holomorphic throughout the enlarged domain cannot remove (12), because the row phase is regular at $w=-1$.

The loop around this shifted singularity is not a null row operation. Equations (9)–(10), integrated in $y$, reproduce exactly the two source-integrated residues in the source-pole note. That note gives their complete time-subtracted spin loop at separation one as $-it-27t^2/32+O(t^3)$. Thus discarding the singularity changes the marked source. Cancellation with other contour pieces or other original orders remains possible and is required in any successful global continuation.
