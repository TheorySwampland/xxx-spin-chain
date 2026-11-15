# Rational series convergence

Date: 2026-11-15. Status: an analytic all-order estimate for the explicit compact-contour rational series, not independently reviewed. No numerical simulation or quadrature was performed. The subsequent [physical endpoint theorem](physical-rational-source.md) identifies its spin source using a uniform finite-temperature extension of this bound and the adopted published master equation.

The rational coefficients from [the direct determinant route](high-temperature-determinant-route.md) admit a normally convergent sum on fixed compact contours. The proof controls all integration orders, including both source families and the spin counting derivative. A fixed source radius can be chosen so that the order-$n$ bound contains Gaussian decay in $n$. For a fixed spatial separation, every time Taylor coefficient receives contributions from only finitely many orders. These results give an analytic candidate and a finite algebraic route for matching its time derivatives to the microscopic dynamics; they do not establish that matching.

The [source-contour note](rational-source-contour.md) supplies the exact mixed-pole factorization, coefficientwise compactification of the canonical contour, and vanishing of integrated mixed-contour crossing residues. The [source determinant note](rational-determinant-source.md) retains the complete counting derivative as bordered determinants or rooted forests. Their microscopic normalization is unchanged: Sakai's coupling is $J=1/4$, time is the input time, and the Pauli correlation is $4C$.

## Compact coefficient

Use the order-$n$ rational integrand in equation (8) of [the determinant route](high-temperature-determinant-route.md). Keep the two source contours as distinct components. In a sector with $\ell$ zero-source variables and $r$ shifted-source variables, write

\[
n=\ell+r,\qquad z=(a_1,\ldots,a_\ell,1+b_1,\ldots,1+b_r),
\qquad q=(a,b).
\tag{1}
\]

Fix the contours

\[
|w_j|=c=\frac14,\qquad |a_i|=\varepsilon,
\qquad |b_j|=\frac\varepsilon2,
\qquad 0<\varepsilon<\frac1{32}.
\tag{2}
\]

All are positively oriented. The mixed source poles stay a distance at least $\varepsilon/2$ from the integration cycles. The shifted inter-row poles $w_i-w_j=\pm1$ are excluded because $2c<1$.

Let $Q_n(\kappa;m,t)$ be the complete order-$n$ coefficient, including its factor $\kappa^{m-n}/[2^n(n!)^2]$ and the sum over source sectors. For now $m\geq0$ is an integer, $t$ is complex, and $|\kappa-1|\leq1/2$. This definition is a finite compact contour integral, with no Trotter or endpoint limit hidden inside it.

The compactification is coefficientwise. It can be performed in the finite-anisotropy infinite-temperature expression on the $i\pi$-periodic spectral cylinder, where the canonical contour bounds a narrow strip. All poles inside that strip are the small source neighborhoods and the dynamical point zero. The translates of another row by $\pm\eta$ lie outside when the strip half-width is less than $\eta/2$. The periodic residue theorem therefore contracts each boundary to a small circle before the rational limit is taken. This argument is detailed in the source-contour note and does not exchange an infinite-order sum with an endpoint limit.

## Uniform order bound

There are absolute constants $C_0,C_1,C_2$ such that the contours (2) obey

\[
\boxed{
|Q_n(\kappa;m,t)|
\leq
\left(\frac32\right)^m
\frac{n^n}{(n!)^2}
\left[C_1e^{C_2|t|/\varepsilon}
\left(\frac{C_1}{\varepsilon}\right)^m\right]^n
\left(C_0\varepsilon^{1/4}\right)^{n^2},
\qquad n\geq1.
}
\tag{3}
\]

The constants are independent of $n,\ell,r,m,t,\kappa$ and $\varepsilon$ in the indicated range. In particular, fix one sufficiently small radius such that

\[
\theta:=C_0\varepsilon^{1/4}<1.
\tag{4}
\]

Then $\sum_{n\geq0}Q_n$ converges absolutely and uniformly on compact subsets of the time plane and on a neighborhood of the counting point. It defines an entire function of $t$, for each fixed $m$, and a holomorphic function of $\kappa$ near one. This is a statement about the compact-contour candidate. It does not assert that the microscopic correlation has the same entire continuation.

### Product factor

The source-contour factorization writes the product of the original rational prefactor and the second determinant as

\[
\kappa^r(-1)^{\ell r}\,
\frac{
\prod_{j=1}^n\prod_{i=1}^{\ell}(w_j-a_i-1)
\prod_{j=1}^n\prod_{k=1}^{r}(w_j-b_k)
}{
\prod_{i,i'=1}^{\ell}(a_i-a_{i'}-1)
\prod_{k,k'=1}^{r}(b_k-b_{k'}-1)
\prod_{i,k}(b_k-a_i)^2
}
\det[g(w_j-q_k)],
\tag{5}
\]

where $g(u)=1/[u(u^2-1)]$. Apart from the displayed mixed denominator, the product in (5) is bounded by $C^{n^2}$ and is analytic in all source variables on a fixed polydisk independent of $n$. The small factor $w_j-b_k$ is retained; replacing it by a constant only weakens the estimate.

### Alternant estimate

For functions $f_j$ analytic on $|q|\leq R_0$, uniformly bounded by $M$, divided differences give

\[
\left|\det[f_j(q_k)]_{j,k=1}^n\right|
\leq n^{n/2}
\left(\frac{MR_0}{R_0-\varepsilon}\right)^n
(R_0-\varepsilon)^{-n(n-1)/2}
|\Delta(q)|,
\tag{6}
\]

for $|q_k|\leq\varepsilon<R_0$. Here $\Delta(q)=\prod_{i<j}(q_j-q_i)$. To see this, perform successive column divided differences. Their determinant is the original determinant divided by the Vandermonde; the order-$s$ divided difference has Cauchy integral bound $MR_0/(R_0-\varepsilon)^{s+1}$. Hadamard's inequality for the resulting columns proves (6).

Take $R_0=1/8$. Since $|w_j|=1/4$, the functions $g(w_j-q)$ and each of

\[
\mathfrak t(q,w_j),\quad \mathfrak t(w_j,q),\quad
\mathfrak t(1+q,w_j),\quad \mathfrak t(w_j,1+q)
\tag{7}
\]

are analytic and bounded by an absolute constant on this disk. Applying (6) gives

\[
|\det[g(w_j-q_k)]|
\leq n^{n/2}C^{n^2+n}|\Delta(a,b)|.
\tag{8}
\]

For the first determinant, expand its $n$ rows into their two choices

\[
M_{jk}=A_j\mathfrak t(z_k,w_j)+\kappa B_j\mathfrak t(w_j,z_k).
\]

On (2), $|A_j|+|B_j|\leq C^n$. For each of the $2^n$ row choices, the scalar row factors are independent of the column. Divided differences can therefore be applied separately to the $\ell$ columns at $a_i$ and the $r$ columns at $1+b_j$. This yields

\[
|\det M_\kappa|
\leq 2^n n^{n/2}C^{n^2+n}
|\Delta(a)\Delta(b)|.
\tag{9}
\]

The row-choice expansion matters here: the factors $A_j,B_j$ depend on all source variables, so they cannot be treated as fixed one-variable functions in an unqualified application of (6).

### Mixed source power

Combining (5), (8) and (9) leaves

\[
\frac{|\Delta(a)|^2|\Delta(b)|^2}
{\prod_{i,k}|b_k-a_i|}.
\tag{10}
\]

The source radii give

\[
(10)\leq C^{n^2}\,
\varepsilon^{\ell(\ell-1)+r(r-1)-\ell r}.
\tag{11}
\]

The source differentials have total length bounded by $\varepsilon^n$ when normalized by $2\pi$, while the $w$ differentials contribute $c^n$. Thus the net source power is

\[
\boxed{
D_{\ell,r}=\ell^2+r^2-\ell r
=\frac{n^2+3(\ell-r)^2}{4}\geq\frac{n^2}{4}.
}
\tag{12}
\]

This positive quadratic exponent is what defeats the $C^{n^2}$ product bounds. Bounding the mixed denominator before extracting both alternants would lose it.

### Phase and counting factor

With $e(z)=1/[2z(z-1)]$ and $h(z)=z/(z-1)$, the phase is

\[
\prod_j e^{it(e(z_j)-e(w_j))}
\left(\frac{h(w_j)}{h(z_j)}\right)^m.
\]

On (2), its absolute value is bounded by

\[
e^{C|t|n/\varepsilon}\left(\frac C\varepsilon\right)^{mn}.
\tag{13}
\]

The explicit counting factor is $\kappa^{m-n+r}$ and is bounded by $(3/2)^mC^n$ in the chosen counting disk. Summing the $\binom n\ell$ sectors costs at most $2^n$. Equations (5)–(13), including $1/[2^n(n!)^2]$, establish (3).

## Controlled order tail

For the fixed radius (4), put $\gamma=-\log\theta>0$. Since $n^n/(n!)^2\leq e^{2n}$, (3) has the form

\[
|Q_n|\leq C_m\exp[-\gamma n^2+A(m,|t|)n],
\qquad A(m,|t|)\leq C_\varepsilon(1+m+|t|).
\tag{14}
\]

Consequently there are constants depending only on the fixed contours such that

\[
\sum_{n\geq C_\varepsilon(1+m+|t|)+R}|Q_n|
\leq C_mC_\varepsilon e^{-c_\varepsilon R^2},
\qquad R\geq0.
\tag{15}
\]

The factor $C_m$ can be absorbed into the cutoff by increasing its coefficient of $m$. Cauchy's formula in a smaller counting disk proves the same kind of estimate for any fixed counting derivative at one, including the physical second derivative. Taking the centered spatial difference uses the bounds at $m-1,m,m+1$ and retains this estimate.

Thus in the window $0\leq m\leq Kt^{2/3}$, a cutoff linear in $t$ plus a margin of order $\sqrt{\log t}$ makes the absolute order tail tend to zero even after summation over a window containing $O(t^{2/3})$ sites. The constants provided by this proof can be very large. The statement supplies an analytic truncation scale, not a proposed numerical algorithm. It does not by itself control the candidate's spatial tails beyond that window.

## Finite support of every time jet

At each finite $n$, shrinking both source radii together with their ratio fixed changes no enclosed pole. Hence the coefficient is independent of sufficiently small $\varepsilon$. The source-contour theorem additionally shows that exchanging the two source nesting choices has vanishing integrated crossing residues, but that stronger fact is not needed for the following shrinking-radius argument.

Fix $n,m,k$ and a source sector. At $t=0$, the $k$th time derivative of the phase contributes a bound $C_{n,k}\varepsilon^{-k}$ because $e(a)$ and $e(1+b)$ have only simple poles at their respective source origins. Retain the different spatial powers of the two families:

\[
\prod_j\left|\frac{h(w_j)}{h(z_j)}\right|^m
\leq C_{n,m}\varepsilon^{-m\ell+mr}.
\tag{16}
\]

The proof of (3), without replacing the two families by the common rough bound (13), therefore gives

\[
\left|\partial_t^k Q_{n;\ell,r}(\kappa;m,0)\right|
\leq C_{n,m,k}\,
\varepsilon^{D_{\ell,r}-m(\ell-r)-k}.
\tag{17}
\]

The constant is independent of the shrinking radius. If the exponent is positive, radius independence and $\varepsilon\downarrow0$ force the derivative to vanish exactly:

\[
\boxed{
D_{\ell,r}-m(\ell-r)>k
\quad\Longrightarrow\quad
\partial_t^k Q_{n;\ell,r}(\kappa;m,0)=0.
}
\tag{18}
\]

This is an analytic identity in $\kappa$, so it remains true after the counting derivatives. Writing $d=\ell-r$ gives

\[
D_{\ell,r}-md
=\frac{n^2}{4}+\frac34\left(d-\frac{2m}{3}\right)^2-\frac{m^2}{3}.
\tag{19}
\]

It follows that

\[
\boxed{
n>2\sqrt{k+\frac{m^2}{3}}
\quad\Longrightarrow\quad
\partial_t^kQ_n(\kappa;m,0)=0.
}
\tag{20}
\]

The exact sector test (18) is stronger than the convenient common cutoff (20). At $t=0$ only the unshifted source family remains, recovering the familiar finite static-order cutoff from the contour integrand. For a centered spatial source at positive $m$, use (20) with $m+1$ to bound all three generating-function terms. Normal convergence established above justifies taking each time derivative through the compact-contour sum.

## What the estimate settles

The following operations are now justified for the compact-contour rational candidate: summation over all integration orders, counting differentiation near one, fixed-order time differentiation, a finite spatial difference, and a time-dependent order cutoff with the tail (15). The normal convergence is stronger than merely writing the determinant coefficient at each fixed $n$.

It still does not prove that the finite-Trotter physical source converges to this sum. In particular, the finite precursor has its own auxiliary functions and regulator dependence; a contribution escaping to integration orders that grow with the precursor width is not excluded by a bound proved only after taking each coefficient limit. The time-jet theorem suggests a narrower bridge: show that every fixed physical time jet agrees with the finitely many rational coefficients allowed by (18). Together with the local real-analyticity criterion in [the source-jet criterion](rational-source-jet-criterion.md), that would identify the real-time candidate without a uniform-in-time precursor limit. The required precursor jet identity has not been established here.

The functional Lagrange-series machinery in [Kitanine–Kozlowski–Maillet–Slavnov–Terras, arXiv:0808.0227v2, Appendix C](https://arxiv.org/html/0808.0227v2#A3) is a neighboring resummation method. Its application requires a specific analytic functional translation or cycle representation; the rooted-forest source alone does not provide that identification. The present proof controls the actual two-source coefficient through its alternants. The later [uniform finite-temperature extension](physical-rational-source.md) closes the physical endpoint identification relative to the adopted master equation; the collective large-time evaluation remains open.

The independent [separated-jet calculation](rational-source-separated-jet.md) also sharpens (20): shrinking each source family separately gives $r(m+r)\leq k$ and $\ell(\ell-m)\leq k$ for a nonzero coefficient, hence $n\leq\sqrt{m^2+4k}$. The earlier cutoff remains valid but is no longer the strongest available one.
