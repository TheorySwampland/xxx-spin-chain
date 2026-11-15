# Complete train anchor contour transport

Date: 2026-11-15. Status: analytic derivation, not independently reviewed. This note proves transport of the inherited top circle for a complete train, including every permitted consecutive anchor chain. It does not prove the corresponding statement for several interacting trains or for additional factors depending on deleted source coordinates.

The density is the exact [consecutive-anchor formula](rational-anchor-chain.md), built from [the shifted-source deletion](rational-shifted-source-anchor.md) and [the dressed train products](rational-train-dressed-determinant.md). The transport below keeps its rational insertion and proves cancellation of each crossed contact after its own source integral.

## Statement

Let a complete train initially have length and order $s=L+h$, with $L\geq1$ remaining rows and $h\geq1$ consecutive shifted-source anchors removed. Let $v$ be its remaining physical top, $u=v-L+1$, and let the remaining common and original source lists be

\[
q=(a_1,\ldots,a_\ell,b_1,\ldots,b_r),\qquad
z=(a_1,\ldots,a_\ell,1+b_1,\ldots,1+b_r),\qquad \ell+r=L.
\]

Put $A(x)=\prod_i(x-a_i)$, $B(x)=\prod_j(x-b_j)$, and $P=AB$. The established consecutive-anchor identity gives the inherited density

\[
\mathcal F_{L,h}(v;a,b)
=c_{L,h}\frac{P(v)P(v+1)}{P(v+h)P(v+h+1)}\mathcal J_L(v;a,b),
\qquad
c_{L,h}=\frac{(-1)^h(L+h+1)}{4^h(L+1)h!(h+1)!},
\tag{1}
\]

where $\mathcal J_L$ is the ordinary normalized complete-train generating density. In particular $h=1$ gives the single-anchor multiplier $-(L+2)P(v)/[8(L+1)P(v+2)]$.

Choose all distinct source radii below $\epsilon_0$, and $\epsilon_0<c<1/2$. Let the inherited top circle $|v|=\rho$ have radius below every unshifted source radius and avoid every remaining source circle. Its relation to the shifted source radii is arbitrary. Then

\[
\boxed{
\oint_{a,b}\oint_{|v|=\rho}\mathcal F_{L,h}\frac{dv}{2\pi i}
=\oint_{a,b}\oint_{|v|=c}\mathcal F_{L,h}\frac{dv}{2\pi i}.
}
\tag{2}
\]

Every crossed contact vanishes after integration in its own remaining unshifted source variable, holding all other sources fixed. Equation (2) holds at every integer generating separation $m$, for $\kappa\ne0$ near one, and every finite real or complex time. It also holds after the full counting Hessian, spatial difference, and time subtraction.

The equality retains the rational insertion in (1). It does not identify this density with an ordinary coefficient with its insertion removed.

## Contact formula

Assume first $L\geq2$. Define

\[
\mathscr S_{\ell,r}(a,b)=\frac{\Delta(q)\Delta(z)}{\mathcal D(a,b)},
\quad
Q(x)=A(x)B(x-1),
\quad
\mathcal B_L(\kappa;u,z)=\sum_{j=0}^{L-1}(-1)^{L-1-j}\binom{L-1}{j}\kappa^jQ(u+j),
\tag{3}
\]

with $\mathcal D$ as in the dressed-train product note. The complete generating density follows by multiplying its two established determinant products:

\[
\mathcal J_L=C_{L,\ell,r}\kappa^{m-\ell}(\kappa-1)
\frac{\mathscr S_{\ell,r}\mathcal B_L(\kappa;u,z)}
{A(u)A(v)^2A(v+1)B(u-1)^2B(v-1)B(v+1)}
W^m e^{itE},
\tag{4}
\]

\[
C_{L,\ell,r}=\frac{(-1)^{\ell r+L(L-1)/2}(L+1)(L-1)!}{4^L},
\quad
W=\frac{v}{v-L}\prod_{z_j}h(z_j)^{-1},
\quad
E=\sum_{z_j}e(z_j)-\frac{L}{2(v-L)v},
\tag{5}
\]

where $h(x)=x/(x-1)$ and $e(x)=1/[2x(x-1)]$. The source ratio $\mathscr S$ includes the actual mixed source poles; none have been discarded.

Multiplication by the insertion in (1) cancels all factors at $v+1$ and one $A(v)$, yielding

\[
\mathcal F_{L,h}=c_{L,h}C_{L,\ell,r}\kappa^{m-\ell}(\kappa-1)
\frac{\mathscr S_{\ell,r}\mathcal B_L(\kappa;u,z)B(v)}
{A(u)A(v)B(u-1)^2B(v-1)P(v+h)P(v+h+1)}W^m e^{itE}.
\tag{6}
\]

Thus the only nonzero source divisors inside $|v|<c$ are the simple contacts $v=a_i$. Every shifted denominator in (6) is at distance at least $1-\epsilon_0>c$ from the origin. The phase singularity at $v=0$ lies inside both top circles and is not crossed.

Fix a contact $a=a_i$, let $a^-$ omit this source, and set $z^-=(a^-,1+b)$. The exact residue is

\[
\begin{aligned}
\operatorname*{Res}_{v=a}\mathcal F_{L,h}
={}&c_{L,h}C_{L,\ell,r}\kappa^{m-\ell}(\kappa-1)
\frac{\mathscr S_{\ell,r}(a,b)B(a)}{A'(a)}\\
&\times
\frac{\mathcal B_L(\kappa;a-L+1,z)}
{A(a-L+1)B(a-L)^2B(a-1)P(a+h)P(a+h+1)}
(W^-)^m e^{itE^-},
\end{aligned}
\tag{7}
\]

\[
W^-=\frac{a-1}{a-L}\prod_{z_j\in z^-}h(z_j)^{-1},
\qquad
E^-=\sum_{z_j\in z^-}e(z_j)-\frac{L-1}{2(a-L)(a-1)}.
\tag{8}
\]

Equation (8) is the exact cancellation of the physical top row phase against the source phase at $a$. The remaining row train ends at $a-1$, so both its phase and reciprocal spatial factor are holomorphic throughout the source disk.

## Reduced contact operator

The residue can also be written as an explicit operator on an ordinary train with one fewer row and one fewer unshifted source. Write $A(x)=(x-a)A_0(x)$ and $P_0=A_0B$. Before multiplication by the chain scalar $c_{L,h}$, the identity is

\[
\boxed{
\begin{aligned}
\operatorname*{Res}_{v=a}\left[
\frac{P(v)P(v+1)}{P(v+h)P(v+h+1)}\mathcal J_{L,\ell,r}(v;a,b)\right]
={}&\frac{(L+1)(L-1)}{4Lh(h+1)\kappa}\\
&\times\frac{A_0(a)^2A_0(a-1)B(a-2)B(a)}
{A_0(a+1)P_0(a+h)P_0(a+h+1)}
\mathcal J_{L-1,\ell-1,r}(a-1;a^-,b).
\end{aligned}
}
\tag{8a}
\]

The physical bottom stays $a-L+1$ and the top becomes $a-1$. The factor $\kappa^{-1}$ is necessary because deleting an unshifted source changes the ordinary counting prefactor from $\kappa^{m-\ell}$ to $\kappa^{m-\ell+1}$. Formula (8a) is interpreted near $\kappa=1$, where this factor causes no issue.

For a derivation, the counting polynomial at the contact reduces exactly:

\[
\mathcal B_L(\kappa;a-L+1,(a,z^-))=(L-1)\mathcal B_{L-1}(\kappa;a-L+1,z^-).
\tag{8b}
\]

This follows termwise from $(j-L+1)\binom{L-1}{j}=-(L-1)\binom{L-2}{j}$; the last term is zero. The source ratio and scalar ratio are

\[
\frac{\mathscr S_{\ell,r}}{\mathscr S_{\ell-1,r}}
=(-1)^\ell\frac{A_0(a)^2B(a-1)}{A_0(a-1)A_0(a+1)B(a)},
\qquad
\frac{C_{L,\ell,r}}{C_{L-1,\ell-1,r}}
=(-1)^{\ell-1}\frac{(L+1)(L-1)}{4L}.
\tag{8c}
\]

Use $A(a-L+1)=-(L-1)A_0(a-L+1)$ and $P(a+h)P(a+h+1)=h(h+1)P_0(a+h)P_0(a+h+1)$ in (7), then divide by the lower train endpoint denominator. Equations (8b)–(8c) give (8a), including its sign. The formula includes $L=2$, using the actual one-row density on its right side.

Although (8a) is a closed local source-contact recursion, its integral is best evaluated through the holomorphy argument below. The lower train is based at top $a-1$, not at an ordinary top circle around zero.

## Mixed-source cancellation

The factorized source ratio is

\[
\mathscr S_{\ell,r}=(-1)^L
\frac{\Delta(a)^2\Delta(b)^2}
{\prod_{i<i'}[1-(a_i-a_{i'})^2]\prod_{j<j'}[1-(b_j-b_{j'})^2]}
\prod_{i,j}\frac{1+b_j-a_i}{b_j-a_i}.
\tag{9}
\]

Consequently the entire contact factor involving its potentially singular source coordinate satisfies

\[
\boxed{
\frac{\mathscr S_{\ell,r}(a,b)B(a)}{A'(a)}
=(-1)^{r+1}\mathscr S_{\ell-1,r}(a^-,b)
\prod_{a_j\in a^-}\frac{a-a_j}{1-(a-a_j)^2}
\prod_{j=1}^{r}(1+b_j-a).
}
\tag{10}
\]

Indeed, $B(a)$ cancels every mixed denominator $b_j-a$, with sign $(-1)^r$, and one power of each same-family alternant cancels $A'(a)$. The change from $(-1)^L$ to $(-1)^{L-1}$ gives the remaining minus sign. This is an identity before any source integration.

Every denominator in the right side of (10), and every denominator in the second line of (7), is nonzero for $|a|<\epsilon_0$ with the other sources fixed inside that disk: $L-1\geq1$, $L\geq2$, $h\geq1$, and $2\epsilon_0<1$. The polynomial $\mathcal B_L$ has no source denominator. Equation (8) is holomorphic there, for arbitrary integer $m$ and finite time. Hence (7) is holomorphic in $a$ throughout its entire source disk, including the points $a=0$, $a=a_j$, and $a=b_j$.

It follows that

\[
\boxed{
\oint_{|a_i|=\epsilon_i}\operatorname*{Res}_{v=a_i}\mathcal F_{L,h}\frac{da_i}{2\pi i}=0
}
\tag{11}
\]

with all other sources held fixed. This establishes individual contact cancellation; no sum over unshifted source labels or source sectors is required.

## One-row endpoint

For $L=1$ there is exactly one remaining source. If it is unshifted, write $d=v-a$. Directly from the one-row coefficient,

\[
\mathcal J_1=-\frac{\kappa^{m-1}(\kappa-1)}{2d^2(d+1)}\frac{b_{m,t}(v)}{b_{m,t}(a)},
\qquad
\mathcal F_{1,h}=-\frac{c_{1,h}\kappa^{m-1}(\kappa-1)}{2d(d+h)(d+h+1)}\frac{b_{m,t}(v)}{b_{m,t}(a)}.
\tag{12}
\]

The sole crossed residue is the source-independent constant

\[
\operatorname*{Res}_{v=a}\mathcal F_{1,h}
=-\frac{c_{1,h}\kappa^{m-1}(\kappa-1)}{2h(h+1)}.
\tag{13}
\]

Its remaining $a$ integral is zero. At $h=1$, (13) is $3\kappa^{m-1}(\kappa-1)/64$, agreeing with the previous mixed two-row calculation.

If the remaining source is shifted, write $d=v-b$. Then

\[
\mathcal J_1=-\frac{\kappa^m(\kappa-1)}{2(d-1)^2(d+1)}\frac{b_{m,t}(v)}{b_{m,t}(1+b)},
\qquad
\mathcal F_{1,h}=-\frac{c_{1,h}\kappa^m(\kappa-1)d}{2(d-1)^2(d+h)(d+h+1)}\frac{b_{m,t}(v)}{b_{m,t}(1+b)}.
\tag{14}
\]

There is no crossed source pole near the origin. This includes an inherited circle lying on either side of the remaining shifted source radius.

## Contour conclusion

For fixed source points on their separated compact circles, ordinary one-variable contour deformation gives the outer $v$ integral minus the inner one as the sum of the residues (7), or (13). All original product cycles are compact and avoid their poles, so their integrals may be reordered; the displayed contact identity removes the possible singularities in the contact variable itself. Integrating each contact first in its own source variable gives (11), proving (2).

The argument is locally uniform in $\kappa\ne0$ and finite time. Counting derivatives and the finite spatial difference commute with all integrals and preserve the contact holomorphy. The same proof applied at $t=0$ permits exact subtraction afterward.

This resolves the inherited-circle transport for one complete train and every allowed consecutive anchor chain. Additional train interactions can introduce contact poles or dependence on deleted source coordinates, so this result does not by itself transport a general multitrain anchor history.
