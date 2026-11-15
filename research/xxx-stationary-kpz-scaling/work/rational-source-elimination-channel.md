# Rational source elimination channel

Date: 2026-11-15. Status: an exact source-elimination rule for the complete compact densities, with a controlled Hardy part and explicit interacting contact channels, not independently reviewed. No numerical simulation or quadrature was performed. A closed finite matrix Riemann–Hilbert system for the whole source and its KPZ asymptotic remain unproved.

The two source channels of [the one-source evolution](rational-one-source-channel-evolution.md) give more than a one-row formula. They integrate one source variable of the actual many-row density by a finite, explicit contact operation. Every coefficient in that operation is a residue of the complete rational density, so the two determinants, both source families, counting field and decorated-pair insertions are retained. Its favorable Hardy part has polynomial real-time bounds. Its remaining terms are precisely source phases evaluated at the actual row or source contacts.

The same-family contacts do not close on the original two channels: they generate source strings. Their two endpoint channels have a uniform length-dependent Hardy bound, and their complete rational interactions are explicit in [the source-string contact](rational-source-string-contact.md). That necessary family is an actual interaction effect, not an additional arbitrary jump function. Its presence does not itself supply a complete closed basis for repeated elimination.

## Density and pole alphabet

Fix a term of the compact higher-mark formula, with $N=n-j$ remaining sources, $j$ decorated pairs and $N-2j$ ordinary rows. The complete density is the one in equation (14) of [the higher-mark telescope](rational-higher-marked-anchor-telescoping.md); in particular a pair has physical positions $v-1,v$ and second-kernel rows

\[
G_{v-1}+\tfrac12G_v,
\qquad G_{v+1}+\tfrac12G_v.
\tag{1}
\]

The argument also applies before that reorganization to the original compact rational coefficient and to its physical holomorphic-kernel marking.

Select one remaining source coordinate $q$, of family $\sigma\in\{0,1\}$. Remove its phase from the complete density and call the resulting rational function of $q$ by $R_\sigma(q)$. All other variables, their phases and all normalization factors may be treated as fixed coefficients. The removed phase is

\[
f_0(q)=f_M(q,t)=b_{M,t}(q)^{-1},
\qquad f_1(q)=g_M(q,t)=b_{M,t}(q+1)^{-1}.
\tag{2}
\]

At a generic separated spectator configuration, the finite pole list of $R_\sigma$ is as follows. Cancellations can remove entries from this list; no nonexistent pole is to be reinserted.

| Contact | Possible source coordinate $p$ | Maximum order |
| --- | --- | --- |
| Another source $q'$ in the same family | $q'-1,q'+1$ | one |
| Another source $q'$ in the other family | $q'$ | one |
| Ordinary physical row $w$, selected family $\sigma=0$ | $w,w+1$ | two at $w$, one at $w+1$ |
| Ordinary physical row $w$, selected family $\sigma=1$ | $w-1,w+1$ | two at $w-1$, one at $w+1$ |
| Decorated pair with top $v$ | $v-2,v-1,v,v+1,v+2$ | at most two |

The ordinary-row list is the actual canceled pole list of [the row–source residue theorem](rational-source-pole-residue.md). For a marked physical $H$ row, the same list is a valid upper bound; some diagonal orders decrease. For (1), all second-kernel poles are simple and belong to the displayed five-point set. The first pair-residue determinant has source denominators only at its two physical rows, as seen directly from its polynomial formula. Their product gives order at most two.

The same-family denominator contributes simple shifted poles. The apparent double mixed-source pole loses one order because the common-source second determinant is alternating in its source columns. This statement remains true for (1).

There is no polynomial part at infinity:

\[
R_\sigma(q)=O(q^{-3})
\quad\text{for the original and decorated-pair density},
\qquad
R_\sigma(q)=O(q^{-1})
\quad\text{for physical $H$ marking}.
\tag{3}
\]

For the original first determinant, the selected source column has order $q^{-1}$ and every other column has order $q$ after its scalar row factors are included, giving determinant order at most $q^{N-2}$. The scalar dressing has order $q^{-N+2}$. The selected second-determinant column has order $q^{-3}$, or $q^{-1}$ when a physical $H$ entry is present. These powers prove (3). Taking the finite internal pair residues preserves the bound. Thus ordinary partial fractions give an exact finite decomposition

\[
R_\sigma(q)=\sum_{p\in\mathcal P_\sigma}
\left(\frac{c_{p,1}}{q-p}+\frac{c_{p,2}}{(q-p)^2}\right),
\tag{4}
\]

with a zero second coefficient at every simple pole. The coefficients in (4) are the complete density residues and first Laurent coefficients. They depend on every spectator and on the counting parameter. Replacing them by bare kernel residues would not be this operation.

## Exact elimination kernel

Let $I_\rho(p)$ be one or zero according as the pole $p$ is inside or outside the original source circle $|q|=\rho$. No pole is placed on the circle. Put

\[
F_0=F_M=P_-f_M,
\qquad F_1=G_M=P_-g_M,
\]

and define the signed kernel

\[
\mathcal K_{\sigma,\rho}(p)
=I_\rho(p)f_\sigma(p)-F_\sigma(p).
\tag{5}
\]

Then the selected source integral is exactly

\[
\boxed{
\oint_{|q|=\rho}\frac{dq}{2\pi i}\,
R_\sigma(q)f_\sigma(q)
=\sum_{p\in\mathcal P_\sigma}
\left[c_{p,1}\mathcal K_{\sigma,\rho}(p)
+c_{p,2}\partial_p\mathcal K_{\sigma,\rho}(p)\right].
}
\tag{6}
\]

For a proof, the negative Laurent expansion gives

\[
\oint\frac{dq}{2\pi i}\frac{f_\sigma(q)}{q-p}
=-F_\sigma(p)
\]

when $p$ lies outside. Moving $p$ inside adds its complete residue $f_\sigma(p)$. Differentiating this identity within a fixed chamber supplies the double-pole formula. Equation (3) excludes an additional polynomial moment term.

The actual two-source identity

\[
f_M(p)=1+F_M(p)+G_M(p-1)
\tag{7}
\]

turns (5) into four explicit channels:

\[
\begin{array}{c|cc}
&I_\rho(p)=0&I_\rho(p)=1\\\hline
\sigma=0&-F_M(p)&1+G_M(p-1)\\
\sigma=1&-G_M(p)&1+F_M(p+1).
\end{array}
\tag{8}
\]

In particular, the canonical outer $a$ contour encloses all $b$ sources. Its mixed-source contact uses $1+G_M(b-1)$, not an independently selected evaluation of $f_M(b)$ or $F_M(b)$. The contour prescription is part of the elimination kernel.

Equation (6) is exact before any remaining source or row integration. It therefore commutes with the original finite source-sector sum, the complete counting Hessian, the spatial stencil and time subtraction. In the finite physical window it is an exact operation at every retained original order. This statement does not exchange an unbounded number of eliminations with the order sum.

## Controlled part and retained jump

The favorable halfplanes of the actual source channels are

\[
\operatorname{Re}p>\tfrac12\quad\text{for }F_M(p),
\qquad
\operatorname{Re}p<-\tfrac12\quad\text{for }G_M(p).
\]

Define an indicator determined by these physical dividers,

\[
I_{\rm H}(0,p)=\mathbf1_{\{\operatorname{Re}p<1/2\}},
\qquad
I_{\rm H}(1,p)=\mathbf1_{\{\operatorname{Re}p>-1/2\}},
\tag{9}
\]

and let $\mathcal K_{\sigma,\rm H}$ be (5) with $I_\rho$ replaced by $I_{\rm H}$. Every nonconstant projected term in this kernel is evaluated in its favorable halfplane. The exact jump retained by the actual source prescription is

\[
\boxed{
\mathcal K_{\sigma,\rho}(p)
=\mathcal K_{\sigma,\rm H}(p)
+[I_\rho(p)-I_{\rm H}(\sigma,p)]f_\sigma(p).
}
\tag{10}
\]

Its first derivative has the corresponding identity within each chamber. These are explicit contact coefficients, not new arbitrary jump data. At a row contact they reproduce the retained anchor phases; at a source contact they couple two actual source phases.

For example, if every projected evaluation in a part of (6) has distance at least $\delta>0$ from its favorable divider, [the exact Hardy norm](rational-one-source-channel-evolution.md) and the Cauchy formula give

\[
|F_M(p)|,|G_M(p)|
\leq\frac{\sqrt{M+2\sqrt{|t|}}}{\sqrt{2\delta}},
\]

\[
|F_M'(p)|,|G_M'(p)|
\leq\frac{\sqrt{M+2\sqrt{|t|}}}{2\delta^{3/2}}.
\tag{11}
\]

Thus, after separating the constant terms in (8), its Hardy contribution is bounded by

\[
C\sqrt{M+2\sqrt{|t|}}
\left(\delta^{-1/2}\sum_p|c_{p,1}|
+\delta^{-3/2}\sum_p|c_{p,2}|\right).
\tag{12}
\]

This is uniform in real time and uses the actual source functions. It is conditional on the displayed spectator separation and does not bound the remaining coefficient norms or the contacts in (10). Boundary coincidences require a singular-integral limit and its contact terms; they cannot be estimated by setting $\delta=0$ in (12).

## Source-string channel generated by the jump

Consider an unshifted same-family pole $p=a'-1$, which is outside the original tiny source circle. On the prospective physical source line $\operatorname{Re}a'=1/2$, this evaluation lies on the unfavorable side for $F_M$. Equation (10) gives

\[
-F_M(a'-1)=1+G_M(a'-2)-f_M(a'-1).
\tag{13}
\]

The last term multiplies the remaining source's own factor $f_M(a')$. Its phase is exactly

\[
f_M(a')f_M(a'-1)
=\left(\frac{a'-2}{a'}\right)^M
\exp\left[\frac{it}{a'(a'-2)}\right].
\tag{14}
\]

This is a source string of length two. Its coefficient is the complete same-family source residue from (4), not a free product-source coefficient. Iterated descending contacts generate the exact length-$s$ phase

\[
\boxed{
f_{s,M}(v,t)
:=\prod_{r=0}^{s-1}f_M(v-r,t)
=\left(\frac{v-s}{v}\right)^M
\exp\left[\frac{its}{2v(v-s)}\right]
=f_M\left(\frac vs,\frac ts\right).
}
\tag{15}
\]

The full source-string contact keeps all $s$ determinant columns and the external source factors. The companion [source-string formula](rational-source-string-contact.md) records those factors and proves that this family is not universally removed by the integrated physical spin mark. Hence a closure that keeps only the two length-one phase channels and declares the contact term in (13) null loses actual source information.

There is nevertheless polynomial real-time control on each newly forced phase channel. Define

\[
F_{s,M}(v,t)=F_M(v/s,t/s),
\qquad G_{s,M}(v,t)=G_M(v/s,t/s).
\]

The exact two-endpoint decomposition is

\[
f_{s,M}(v,t)=1+F_{s,M}(v,t)+G_{s,M}(v-s,t),
\tag{16}
\]

and its physical-divider bounds follow by changing variables in the length-one identities:

\[
\boxed{
\int_{\mathbb R}\!
\left(|F_{s,M}(s/2+iy,t)|^2
+|G_{s,M}(-s/2+iy,t)|^2\right)dy
\leq2\pi sM+4\pi\sqrt{s|t|}.
}
\tag{17}
\]

The derivative identity is also exact:

\[
\boxed{
\int_{\mathbb R}\!
\left(|\partial_vF_{s,M}(s/2+iy,t)|^2
+|\partial_vG_{s,M}(-s/2+iy,t)|^2\right)dy
=\frac{4\pi M^2}{s}+\frac{2\pi t^2}{s^3}.
}
\tag{18}
\]

The length-$s$ boundary feedback is the same explicit Bessel drive at time $t/s$. These estimates are uniform for every integer $s\geq1$ and $M\geq0$. They control actual fused source phases, without estimating an essential exponential on an arbitrary small circle.

## Remaining closure problem

Equations (4), (6) and (10) specify the first interacting source elimination exactly, including its finite pole alphabet, derivative order, contour signs and complete rational coefficients. They apply directly to every compact decorated-pair term in the entire fugacity family. Equations (15)–(18) supply a controlled infinite family of phase channels forced by the same operation.

They do not yet form a finite matrix jump system for the fully integrated source. After one elimination, the remaining density contains projected functions such as $F_M(a'\pm1)$ as well as fused phases. Repeated elimination therefore also generates compositions of Cauchy projections with the spectator-dependent residue coefficients. The source-string channels are a necessary explicit subset, not a proved complete basis for those compositions. Their determinant column blocks and rational external interactions cannot be reconstructed from the string length and phase alone.

At a fixed original order, this is a finite hierarchy inherited from a finite rational density. On the controlled growing-order window, its maximum source-string length grows with that cutoff. A finite-dimensional closure, or a uniformly bounded singular-integral realization of this hierarchy with its determinant blocks and the full counting/spatial source, is still missing. The available Gaussian order tail controls the original compact source; it does not automatically control the separate contact-channel norms after (10).

The advance is therefore an explicit source-preserving elimination rule with a polynomially bounded Hardy part, together with polynomial bounds for the forced source-string phases. The unresolved estimate has moved to their interacting contact coefficients and projection compositions, rather than the elementary two-source phase evolution.
