# Marked rational series convergence

Date: 2026-11-15. Status: analytic order bound and source-tail theorem, not independently reviewed. No simulation or quadrature was performed. The one-mark result uses the [compact marked-pair identity](rational-marked-anchor-telescoping.md). The higher-mark application uses the proved [multiple-anchor transport](rational-multiple-anchor-transport.md) and [higher-mark telescope](rational-higher-marked-anchor-telescoping.md). No large-time profile is evaluated.

The canonical compact decorated-pair density has a Gaussian order majorant uniform in the number of pairs. Both source families and both source alternants are retained. Consequently the unrestricted marked-occurrence series and the entire positive-anchor fugacity converge normally, including the complete counting Hessian, spatial difference, and time subtraction. They have a sufficient cutoff proportional to time plus separation. The same bound controls the nonempty-positive-anchor family counted once through its full Taylor reconstruction.

## Compact density

Let there be $N$ remaining rows and sources, $j$ decorated pairs, and $p=N-2j$ ordinary singleton rows, where $0\leq j\leq N/2$. The physical pair rows are $v_\alpha-1,v_\alpha$. Their second-kernel rows, in that order, are

\[
G_{v_\alpha-1}+\tfrac12G_{v_\alpha},
\qquad G_{v_\alpha+1}+\tfrac12G_{v_\alpha},
\qquad G_x=(g(x-q_k))_{k=1}^N,
\qquad g(u)=\frac1{u(u^2-1)}.
\tag{1}
\]

Every ordinary row uses $G_w$. The first determinant is its actual simultaneous pair residue, while the scalar dressing and physical phase use the actual physical rows, including every offsite bottom $v_\alpha-1$. Write $\mathcal U_{N,j}^{\rm dec}$ for this complete unnormalized density, including the explicit counting factor $\kappa^{m-\ell}$, but excluding occupation, source-sector, and root-permutation factorials.

Fix contours and a source analyticity disk by

\[
|v_\alpha|=c=\frac18,
\qquad |w_i|=d=\frac14,
\qquad |a_i|=\epsilon,
\qquad |b_k|=\frac\epsilon2,
\qquad R_0=\frac1{16},
\qquad 0<\epsilon<\frac1{64}.
\tag{2}
\]

Here $\ell+r=N$, $z=(a,1+b)$, and $q=(a,b)$. The nesting $c<d$ is exactly the promoted-root prescription. Equal pair-root circles are allowed: the apparent pair-center coincidence poles cancel in the actual first determinant before an absolute bound is taken.

The [polynomial pair bound](rational-decorated-pair-polynomial-bound.md) proves, uniformly in $N,j,\ell,r$ and $|\kappa-1|\leq1/2$,

\[
\left|\operatorname{Res}_{\rm pair}\det M_\kappa\right|
\leq N! C^{N^2+N}|\Delta(a)\Delta(b)|,
\tag{3}
\]

and

\[
|\det G^{\rm dec}|
\leq N^{N/2}C^{N^2+N}|\Delta(a,b)|.
\tag{4}
\]

The constants are independent of $\epsilon$ in (2). In particular, (3) is an estimate for the fused first determinant, not an application of an unfused compact-row estimate to the offsite rows. Its proof clears denominators polynomially, extracts the full row and source alternants, and bounds the polynomial quotient by an elementary multivariate Mahler estimate. The cross factors left after pair fusion are bounded at coincident centers. Equation (4) is an ordinary source divided-difference estimate on $|q|\leq R_0$; every row in (1) is analytic and uniformly bounded on that disk.

For a single pair there is also a direct route to (3). Put $u=v-1$, $P_{\rm out}(x)=\prod_{i=1}^{N-2}(x-w_i)$, $Q(x)=\prod_{k=1}^N(x-z_k)$, and $R=Q/P_{\rm out}$. The exact pair-residue formula is a sum of three determinants, with paired rows

\[
(C(u),C'(u)),\qquad (C(u-1),C(u)),\qquad (C(u),C(u+1)),
\quad C(x)_k=\frac1{(x-z_k)(x-z_k+1)},
\tag{5}
\]

and coefficients $\kappa R(u)R(u+1)$, $-R(u-1)R(u)/2$, and $-\kappa^2R(u+1)R(u+2)/2$. The ordinary rows are evaluated at the fused physical pair. On (2), $|w-v|\geq d-c$, every shifted denominator is uniformly separated, and every coefficient and ordinary scalar row factor is bounded by $C^{O(N)}$. Expanding the remaining rows into their two kernel choices gives only analytic column functions, to which separate divided differences in $a$ and $b$ apply. This proves the needed source alternants without omitting the derivative row or moving the bottom from $v-1$ to $v$.

## Source power

The unchanged scalar dressing has denominator

\[
\mathcal D(a,b)=
\prod_{i,i'}(a_i-a_{i'}-1)
\prod_{k,k'}(b_k-b_{k'}-1)
\prod_{i,k}(b_k-a_i)^2.
\tag{6}
\]

Its numerator is $\prod_{x\in\mathrm{physical\ row}}\prod_i(x-a_i-1)\prod_k(x-b_k)$. All numerator factors and all same-family reciprocal factors in (6) contribute at most $C^{N^2}$. Combining (3) and (4) with the mixed denominator leaves

\[
\frac{|\Delta(a)|^2|\Delta(b)|^2}
{\prod_{i,k}|b_k-a_i|}.
\tag{7}
\]

Since $|b-a|\geq\epsilon/2$, the source differentials supply the missing linear power, and the net exponent of $\epsilon$ is

\[
D_{\ell,r}=\ell^2+r^2-\ell r
=\frac{N^2+3(\ell-r)^2}{4}
\geq\frac{N^2}{4}.
\tag{8}
\]

Both source alternants are essential to this conclusion. The second determinant alone does not supply (8).

For $e(x)=1/[2x(x-1)]$ and $h(x)=x/(x-1)$, the physical phase is

\[
\exp\!\left\{it\left[\sum_k e(z_k)-\sum_xe(x)\right]\right\}
\left[\frac{\prod_xh(x)}{\prod_kh(z_k)}\right]^m.
\tag{9}
\]

On a pair, the exact physical identities are

\[
e(v-1)+e(v)=\frac1{v(v-2)},
\qquad h(v-1)h(v)=\frac v{v-2}.
\tag{10}
\]

The inserted spectral point $v+1$ contributes no physical phase. All physical row energies are bounded on (2), whereas source energies cost $C/\epsilon$. For $m\geq0$ and complex $t$, (9) is bounded by

\[
e^{C|t|N/\epsilon}(C/\epsilon)^{mN}.
\tag{11}
\]

The counting prefactor is bounded by $(3/2)^m2^\ell$. Every root differential has normalized absolute length at most one. Therefore, with absolute integration over the complete product of contours, the unnormalized sector obeys

\[
\boxed{
\int\!|\mathcal U_{N,j}^{\rm dec}|\,|dq\,dv\,dw|
\leq
\left(\frac32\right)^m
N!N^{N/2}
\left[C_1 e^{C_2|t|/\epsilon}(C_1/\epsilon)^m\right]^N
\left(C_0\epsilon^{1/4}\right)^{N^2}.
}
\tag{12}
\]

All differentials in (12) are normalized by $2\pi$ in absolute value. The bound is uniform in the whole range $0\leq j\leq N/2$, including coinciding pair centers and coinciding ordinary roots. It bounds the absolute compact integral, not just a cancellation after source integration.

## One marked occurrence

The exact one-mark telescope identifies $\mathscr M_{N+1}=\partial_\zeta\mathscr P_{N+1}(1)$ as

\[
\mathscr M_{N+1}
=\frac1{2^{N+1}(N-2)!}
\sum_{\ell+r=N}\frac1{\ell!r!}
\oint\mathcal U_{N,1}^{\rm dec},
\qquad N\geq2.
\tag{13}
\]

The two smallest parent orders vanish. Because $\sum_{\ell+r=N}1/(\ell!r!)=2^N/N!$, (12) gives

\[
\boxed{
|\mathscr M_{N+1}|
\leq
\left(\frac32\right)^m
\frac{N^{N/2}}{(N-2)!}
\left[C_1e^{C_2|t|/\epsilon}(C_1/\epsilon)^m\right]^N
\left(C_0\epsilon^{1/4}\right)^{N^2}.
}
\tag{14}
\]

Increasing $C_1$ absorbs harmless absolute factors. The factorial quotient is at most $e^{2N}$ for $N\geq2$. Choose one fixed sufficiently small $\epsilon$ in (2). There are then $c,C>0$, independent of $N,m,t,\kappa$, such that

\[
\boxed{
|\mathscr M_{N+1}(\kappa;m,t)|
\leq C\exp\{-cN^2+CN(1+m+|t|)+Cm\}.
}
\tag{15}
\]

Thus the unrestricted one-mark series converges absolutely and locally uniformly for every complex time and $|\kappa-1|<1/2$, at each integer separation $m\geq0$. It defines an entire function of time. This establishes the new marked-family convergence directly from its actual compact density.

## Higher mark and fugacity

For clarity, distinguish original order $n$ from remaining order $N=n-j$. The exact higher-mark telescope gives

\[
D_{n,j}:=\left.\partial_\zeta^j\mathscr P_n(\zeta)\right|_{\zeta=1}
=\frac1{2^n(n-3j)!}
\sum_{\ell+r=n-j}\frac1{\ell!r!}
\oint\mathcal U_{n-j,j}^{\rm dec},
\quad 0\leq j\leq\lfloor n/3\rfloor.
\tag{16}
\]

The $j$ pair roots are ordered in (16); there is no $1/j!$ in a derivative. Its derivation requires the complete multi-prefix contour transport, source-rank identification, and finite partition telescope. Equation (12) itself does not prove those identities. The $j=0$ case is the usual compact coefficient and the $j=1$ case is (13).

Put $p=N-2j=n-3j$. Combining the proved normalization (16) with (12) gives

\[
|D_{n,j}|
\leq
\left(\frac32\right)^m
\frac{2^{-j}N^{N/2}}{p!}
\left[C_1e^{C_2|t|/\epsilon}(C_1/\epsilon)^m\right]^N
\left(C_0\epsilon^{1/4}\right)^{N^2}.
\tag{17}
\]

This includes the worst case $p=0$. Use $N^{N/2}\leq e^{N^2/2}$ and choose the fixed source radius small enough that $e^{1/2}C_0\epsilon^{1/4}<1$. Since $2n/3\leq N\leq n$, there are fixed $c,C>0$ with

\[
\boxed{
|D_{n,j}|\leq C\exp\{-cn^2+Cn(1+m+|t|)+Cm\},
\qquad 0\leq j\leq\lfloor n/3\rfloor.
}
\tag{18}
\]

The constants do not depend on the mark order. Consequently the finite Taylor expansion around one satisfies

\[
\boxed{
|\mathscr P_n(\zeta)|
\leq Ce^{|\zeta-1|}
\exp\{-cn^2+Cn(1+m+|t|)+Cm\}.
}
\tag{19}
\]

The degree-zero term is included in this estimate. Thus $\sum_n\mathscr P_n(\zeta)$ is locally normally convergent jointly in the two entire variables $t,\zeta$, with holomorphic counting dependence near one. The fugacity is an auxiliary anchor variable, not the physical counting field.

In particular, the nonempty-positive-anchor contribution counted once has the convergent expansion

\[
\mathscr P_n(1)-\mathscr P_n(0)
=\sum_{j=1}^{\lfloor n/3\rfloor}
\frac{(-1)^{j+1}}{j!}D_{n,j}.
\tag{20}
\]

Equations (18)–(19) justify summing (20) also over $n$. This does not replace that family by its first derivative: a leaf with $a$ positive anchors contributes $a$ times to $D_{n,1}$, while the complete alternating sum in (20) gives one for every $a\geq1$.

## Source tail

For the one-mark source, let

\[
H_{N,m}(t)=\left.\partial_\kappa^2
[\mathscr M_{N+1}(\kappa;m,t)-\mathscr M_{N+1}(\kappa;m,0)]\right|_{\kappa=1}.
\tag{21}
\]

Cauchy's formula on a fixed counting circle inside $|\kappa-1|\leq1/2$ and (15) yield the same majorant for $H_{N,m}$. There are constants $A,c,C>0$ such that

\[
\boxed{
\sum_{N>K}|H_{N,m}(t)|
\leq Ce^{-cK^2},
\qquad K\geq A(1+m+|t|).
}
\tag{22}
\]

Indeed, beyond that cutoff both $CN(1+m+|t|)$ and $Cm$ are absorbed into half of the negative quadratic term; the remaining Gaussian tail is summable. A centered spatial difference at $m\geq1$ uses $m-1,m,m+1$, so increasing $A$ proves (22) for the full $2\Delta_m H_{N,m}$ as well. The proof retains the counting factor at all three separations and therefore retains the complete physical source operation.

Using the exact higher-mark identity (16), the identical argument gives (22) in original order $n$ for the second-counting derivative, exact time subtraction, and centered spatial difference of $\mathscr P_n(\zeta)$, uniformly for $\zeta$ in any fixed compact set. It also gives the bound for $D_{n,j}$ uniformly in all allowed $j$, and for the nonempty family (20).

For example, on a finite spatial window $0\leq m\leq Bt$ with fixed $B$ and $t\geq1$, one may take $K_t=\lceil A_B(1+t)\rceil$. The source-order tail, even after summing over $O(t)$ separations with bounded weights, is $O(e^{-ct^2})$. This sufficient cutoff is an analytic error control. It does not identify the orders or marked sectors that dominate the retained finite sum, and it supplies no locality bound for an isolated marked family.

The contour majorant closes the growing-order summability problem for the actual compact marked density. The remaining scaling problem is the collective asymptotic of that finite, source-preserving expression; neither Gaussian order suppression nor analyticity in the anchor fugacity identifies the stationary KPZ function.
