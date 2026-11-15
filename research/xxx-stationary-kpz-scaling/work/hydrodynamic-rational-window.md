# A controlled rational window for the weak profile observable

Date: 2026-11-15. Status: exact source reorganization with exponential truncation error, not independently reviewed. No numerical computation was performed.

The specified weak spin observable can be reduced to a finite rational source with both spatial separation and integration order bounded by fixed multiples of time. The error is exponentially small and uniform over the observation scale. This combines physical locality with the established all-order determinant bound; it does not assume that the dominant integration order is linear in time.

The finite spatial sum can then be performed inside the marked integral exactly, replacing the separation dependence by one explicit test polynomial and its derivative. This preserves the origin contact, the static subtraction, both source families, and the full forest mark. It provides a controlled object for a collective asymptotic, without interchanging an uncontrolled infinite spatial sum with the raw contour series.

## Physical test and time-subtracted source

Write $F(x,t)=4C(x,t)$ and let $Q_n(\kappa;m,t)$ be the compact-contour coefficient of [the physically identified rational source](physical-rational-source.md). For $m\geq0$ define

\[
A_{n,m}(t)=\left.\partial_\kappa^2
[Q_n(\kappa;m,t)-Q_n(\kappa;m,0)]\right|_{\kappa=1}.
\tag{1}
\]

The order-zero term is time independent and cancels. The physical source identity and the exact static product state give, for $m\geq1$,

\[
\boxed{F(m,t)=2\Delta_m\sum_{n\geq1}A_{n,m}(t).}
\tag{2}
\]

For a bounded test $\varphi$ and an observation length $\ell>0$, put

\[
\omega_{\ell,\varphi}(m)
=\varphi(m/\ell)+\varphi(-m/\ell)-2\varphi(0).
\tag{3}
\]

Reflection and the exact susceptibility sum rule imply

\[
\boxed{
\sum_{x\in\mathbb Z}F(x,t)\varphi(x/\ell)
=\varphi(0)+\sum_{m\geq1}\omega_{\ell,\varphi}(m)F(m,t).
}
\tag{4}
\]

At each fixed real time both sums converge absolutely. The weight is bounded by $4\|\varphi\|_\infty$. Equation (4) retains the unknown origin correlation through an exact conservation identity; it does not infer its scaling from a separated-site formula.

## Spatial locality cutoff

The finite-range locality bound in [the exact correlation structure](exact-structure.md) gives fixed $v,\mu,C>0$ such that

\[
\sum_{m>M}|F(m,t)|\leq C e^{-\mu(M-vt)}
\quad\text{when }t\geq1,\ M\geq vt+1.
\tag{5}
\]

Choose a fixed $B>v+1$ and $M_t=\lceil Bt\rceil$. Then

\[
\left|\sum_xF(x,t)\varphi(x/\ell)-\varphi(0)
-\sum_{m=1}^{M_t}\omega_{\ell,\varphi}(m)F(m,t)\right|
\leq C\|\varphi\|_\infty e^{-c t},
\tag{6}
\]

uniformly over $\ell>0$. No spatial moment convergence or positivity of $F$ is used.

This spatial cutoff is of ballistic size, rather than the conjectured $t^{2/3}$ scale. It removes only the locality tail. The contribution of all intermediate separations is retained.

## Uniform integration-order cutoff

Fix once and for all the sufficiently small source contours from [the rational convergence theorem](rational-series-convergence.md). Its bound, Stirling's elementary estimate, and Cauchy's formula on a fixed counting circle imply constants $c_0,C_0>0$ with

\[
|A_{n,m}(t)|
\leq C_0\exp\{-c_0n^2+C_0n(1+t+m)+C_0m\}
\tag{7}
\]

for $t\geq1$, $m\geq0$, and $n\geq1$. The same estimate applies at $t=0$ before subtraction. Counting differentiation costs a constant independent of $n,m,t$ after bounding on that circle; its counting prefactors have already been included in (7).

Choose an absolute $A$ sufficiently large. For $n\geq A(1+t+m)$ the last two positive terms in the exponent can be absorbed into half the negative quadratic term. Thus

\[
\boxed{
\sum_{n>K}|A_{n,m}(t)|\leq C e^{-cK^2},
\qquad K\geq A(1+t+m).
}
\tag{8}
\]

Take

\[
K_t=\left\lceil A(2+t+M_t)\right\rceil,
\qquad
F^{[K_t]}(m,t)=2\Delta_m\sum_{n=1}^{K_t}A_{n,m}(t).
\tag{9}
\]

The bound includes $m-1,m,m+1$ for every $1\leq m\leq M_t$. Consequently

\[
\sup_{1\leq m\leq M_t}|F(m,t)-F^{[K_t]}(m,t)|
\leq C e^{-cK_t^2}.
\tag{10}
\]

Combining (6) and (10) proves the finite-window theorem

\[
\boxed{
\sum_xF(x,t)\varphi(x/\ell)
=\varphi(0)+2\sum_{m=1}^{M_t}\omega_{\ell,\varphi}(m)
\Delta_m\sum_{n=1}^{K_t}A_{n,m}(t)
+O(\|\varphi\|_\infty e^{-ct}).
}
\tag{11}
\]

The constants are independent of $\ell$ and the test apart from the displayed norm. In particular one may set $\ell=a t^{2/3}$ for any fixed candidate scale $a>0$. The sufficient linear cutoffs are mathematical error controls, not a prediction for the dominant excitation count or spreading length.

An equivalent Fourier version is uniform at every real lattice momentum:

\[
\widehat F(k,t)
=1+2\sum_{m=1}^{M_t}[\cos(km)-1]F^{[K_t]}(m,t)
+O(e^{-ct}).
\tag{12}
\]

Thus the same construction can be used inside the original momentum-averaged resolvent criterion without assuming pointwise hydrodynamic convergence. Uniformity of the error does not assert positivity of each contour term.

## Perform the finite spatial sum inside the spin mark

All sums in (11) are finite. They may therefore be exchanged with the compact contour integrals without an additional convergence argument. Use the notation of [the rooted-forest source](rational-determinant-source.md). For an order-$n$ sector with $\ell_0$ unshifted sources, let

\[
U=\prod_j\frac{h(w_j)}{h(z_j)},\qquad
\mathcal E=\frac12\sum_j\left[
\frac1{z_j(z_j-1)}-\frac1{w_j(w_j-1)}\right],
\qquad h(w)=\frac{w}{w-1}.
\tag{13}
\]

Use $\mathcal F_1$, $\mathcal F'_1$, and $\mathcal F_2$ for the rooted-tree, marked-tree, and two-root-forest factors evaluated at counting parameter one. They depend on all spectral variables and retain their complex weights. The spatial source mark before testing is

\[
U^m\left\{
d(U)[(m-\ell_0)\mathcal F_1+\mathcal F'_1+\mathcal F_2]
+(U-U^{-1})\mathcal F_1\right\},
\quad d(U)=U+U^{-1}-2.
\tag{14}
\]

Define the explicit finite polynomial

\[
P_{t,\ell,\varphi}(U)=
\sum_{m=1}^{M_t}\omega_{\ell,\varphi}(m)U^m.
\tag{15}
\]

The exact tested mark is then

\[
\boxed{
\begin{aligned}
\mathcal S_{t,\ell,\varphi}(U)
={}&d(U)\left\{
[(U\partial_U-\ell_0)P_{t,\ell,\varphi}(U)]\mathcal F_1
+P_{t,\ell,\varphi}(U)(\mathcal F'_1+\mathcal F_2)
\right\}\\
&+(U-U^{-1})P_{t,\ell,\varphi}(U)\mathcal F_1.
\end{aligned}}
\tag{16}
\]

Multiplying (16) by the unchanged rational product, $\det R_1/\prod_jv_j$, the factor $4(-1)^n/[2^n(n!)^2]$, and $e^{it\mathcal E}-1$, then integrating and summing over all sectors and $1\leq n\leq K_t$, gives the finite correction to $\varphi(0)$ in (11). Apparent poles from $\prod_jv_j$ are still interpreted through the original determinant identity; no new contour prescription is introduced by the forest form.

The factors $d(U)$ and $U-U^{-1}$ are retained exactly. Dropping either one, or omitting the time subtraction, changes the physical spin mark. The constant tail $-2\varphi(0)$ in (3) is also retained in the finite polynomial; it encodes the contact reconstruction and cannot be removed before controlling the resulting boundary term.

Equations (11) and (16) reduce the conjecture to a concrete sequence of finite, source-preserving contour expressions with exponential error. The remaining difficulty is their collective asymptotic as both cutoffs grow. Neither the uniform truncation nor the polynomial packaging selects a dominant residue family, supplies a limiting Fredholm kernel, or identifies the stationary KPZ function.
