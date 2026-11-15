# Rational shifted Cauchy factor

Date: 2026-11-15. Status: an exact operator factorization of the second determinant in the compact rational source, not independently reviewed. No simulation or quadrature was performed. The [physical endpoint identity](physical-rational-source.md) is used as an established prior result relative to the adopted published input; it is not reconsidered here.

The factorization below retains the first determinant and every integration variable. It replaces the second determinant by an ordinary Cauchy determinant times a trace-class Fredholm determinant on a fixed auxiliary circle. This cancels the direct product coupling every shifted source to every row. The new Fredholm kernel still depends on the complete empirical row and source polynomials, so it is not yet a Fredholm representation with an integration-order-independent kernel for the full correlation.

## Fixed operator

Use the compact contours from [the convergence theorem](rational-series-convergence.md): $|w_j|=c=1/4$, while all shifted source coordinates $q_k$ lie inside $|q|\leq1/32$. Fix an additional circle

\[
\Gamma_\rho=\{|u|=\rho\},\qquad \rho=\frac18.
\]

For $n$ rows and sources define

\[
P_w(z)=\prod_{j=1}^{n}(z-w_j),\qquad
P_q(z)=\prod_{k=1}^{n}(z-q_k),\qquad
R(z)=\frac{P_q(z)}{P_w(z)}.
\tag{1}
\]

On $L^2(\Gamma_\rho)$, with contour measure $dv/(2\pi i)$ in the integral operator, set

\[
\boxed{
\mathcal K_R(u,v)
=\frac12\sum_{s\in\{-1,1\}}
\frac{R(u+s)}{u+s-v}\,\frac1{R(v)}.
}
\tag{2}
\]

Every shifted denominator stays away from zero. The poles of $R(u+s)$ lie outside the $u$ disk, and $R(v)^{-1}$ has poles only at the source points enclosed by the $v$ circle. The kernel is analytic on a fixed annular neighborhood of the product integration cycle, so its Fourier coefficients decay geometrically and the operator is trace class. Define

\[
\mathfrak D[R]=\operatorname{Det}(I-\mathcal K_R).
\tag{3}
\]

This definition has no denominator involving a difference between two source points. It therefore remains holomorphic when sources coincide, provided they remain inside the circle.

## Exact determinant identity

Put

\[
C_0(j,k)=\frac1{w_j-q_k},\qquad
C_s(j,k)=\frac1{w_j-q_k-s},\qquad s=\pm1.
\]

The kernel of the second determinant satisfies

\[
g(w_j-q_k)=-C_0(j,k)+\frac12C_1(j,k)+\frac12C_{-1}(j,k).
\tag{4}
\]

Assume distinct row and source points initially. Write

\[
v_l=\frac{P_w(q_l)}{P_q'(q_l)}.
\]

Rational interpolation gives

\[
\boxed{
(C_0^{-1}C_s)_{lk}
=\frac{v_lR(q_k+s)}{q_k+s-q_l}.
}
\tag{5}
\]

Indeed, the function $f(z)=\sum_l x_l/(z-q_l)$ agreeing with $1/(z-r)$ at every $w_j$, for $r=q_k+s$, is

\[
f(z)=\frac1{z-r}-\frac{P_q(r)}{P_w(r)}\frac{P_w(z)}{(z-r)P_q(z)}.
\]

Taking its residue at $z=q_l$ proves (5).

The Fredholm expansion of (3) can be evaluated by source residues. In each coefficient, its only interior poles are the $q_l$ from $R(v)^{-1}$; the shifted pair denominators have no interior zero. Choosing a repeated source makes two determinant rows coincide, so orders above $n$ vanish. The resulting finite matrix is the transpose of the average of the two matrices in (5). Hence

\[
\boxed{
\det[g(w_j-q_k)]
=(-1)^n\det C_0\,\mathfrak D[R].
}
\tag{6}
\]

The Cauchy determinant now yields

\[
\boxed{
\frac{\det[g(w_j-q_k)]}{\Delta(q)}
=(-1)^{n(n+1)/2}
\frac{\Delta(w)}{\prod_{j,k}(w_j-q_k)}\,\mathfrak D[R],
}
\tag{7}
\]

where $\Delta(q)=\prod_{j<k}(q_k-q_j)$, and similarly for $w$. The identities extend to coincident variables by holomorphy. The factors $P_q'(q_l)$ in the interpolation proof introduce no additional singularity into the operator definition (2).

## Cancellation in the actual source

Split the sources as

\[
z=(a_1,\ldots,a_L,1+b_1,\ldots,1+b_K),
\qquad q=(a,b),\qquad n=L+K.
\]

Use the notation from [the source contour factorization](rational-source-contour.md):

\[
\mathcal S_{L,K}(a,b)
=\frac{\Delta(a)\Delta(b)}{\prod_{i,k}(a_i-b_k)},
\]

\[
\mathcal D(a,b)
=\prod_{i,i'=1}^{L}(a_i-a_{i'}-1)
\prod_{k,k'=1}^{K}(b_k-b_{k'}-1).
\]

Let $P(w,z)=\prod_{j,k}(w_j-z_k-1)/(z_j-z_k-1)$ be the prefactor preceding the two original determinants. Substitution of (7) into that factorization gives

\[
\boxed{
\begin{aligned}
P(w,z)\det R_\kappa(w,z)
={}&\kappa^K(-1)^{n(n+1)/2}
\Delta(w)\,
\prod_{j=1}^{n}\prod_{i=1}^{L}\frac{w_j-a_i-1}{w_j-a_i}\\
&\quad\times
\frac{\mathcal S_{L,K}(a,b)}{\mathcal D(a,b)}
\,\mathfrak D[P_q/P_w].
\end{aligned}
}
\tag{8}
\]

The factors $\prod_{j,k}(w_j-b_k)$ cancel exactly. The shifted family remains present in $P_q$, in $\mathcal S_{L,K}$, in $\mathcal D$, in the first determinant, and in the dynamical phase. It has not been integrated out or discarded.

For clarity, the full generating function can now be written as

\[
\begin{aligned}
Q_\kappa(m,t)
={}&\sum_{L,K\geq0}
\frac{\kappa^{m-L}(-1)^{n(n+1)/2}}{2^n n!L!K!}
\int\frac{d^nw\,d^La\,d^Kb}{(2\pi i)^{2n}}\,
\prod_{j=1}^{n}b_{m,t}(w_j)
\prod_{i=1}^{L}\frac1{b_{m,t}(a_i)}
\prod_{k=1}^{K}\frac1{b_{m,t}(1+b_k)}\\
&\quad\times\det M_\kappa(w,z)\,
\Delta(w)\prod_{j,i}\frac{w_j-a_i-1}{w_j-a_i}
\frac{\mathcal S_{L,K}(a,b)}{\mathcal D(a,b)}
\,\mathfrak D[P_q/P_w],
\qquad n=L+K,
\end{aligned}
\tag{9}
\]

with $b_{m,t}(w)=e^{-it/[2w(w-1)]}[w/(w-1)]^m$ and the unchanged matrix $M_\kappa$ of the direct determinant route. The $n=0$ term is $\kappa^m$. The factor $n!/(L!K!)$ from the source-sector sum has been retained.

The operator factor has no counting-field dependence. Consequently the existing exact spin Hessian and centered-difference formulas apply to (9) without any additional source term. Normal convergence of the original coefficient series permits this exact coefficientwise substitution; (9) does not introduce an independent limiting prescription.

## Uniform control of the operator factor

On the fixed auxiliary circle,

\[
|R(v)^{-1}|
\leq\left(\frac{\rho+c}{\rho-1/32}\right)^n=4^n,
\qquad
|R(u\pm1)|\leq C^n,
\qquad
|u\pm1-v|\geq1-2\rho.
\tag{10}
\]

Thus $\|\mathcal K_R\|\leq C^{n+1}$ on a fixed normalized angular $L^2$ space. The same bounds on a slightly larger product annulus give trace-class control by a geometrically convergent Fourier expansion.

Only $n$ eigenvalues can be nonzero. One way to see this without assuming that the entire operator has finite rank is that its range is holomorphic in the $u$ disk. On that analytic range, the next application is exactly the $n$-point residue map. Equivalently, all Fredholm coefficients above order $n$ vanish by the argument preceding (6). Therefore

\[
\boxed{
|\mathfrak D[P_q/P_w]|
\leq(1+C^{n+1})^n\leq C_1^{n^2+n}.
}
\tag{11}
\]

The constants are independent of the source radius once it lies below $1/32$. This growth is compatible with the quadratic small-source suppression used in the compact-series theorem. In particular, the operator factor does not require a contour that depends on $n$ and does not produce a doubly exponential order bound.

## Multiplicative deformation and its charge

There is an explicit one-pair update of the operator factor:

\[
(\mathsf T_{w,q}F)[R]
=F\!\left[R(z)\frac{z-q}{z-w}\right].
\tag{12}
\]

These updates commute, and

\[
\mathfrak D[P_q/P_w]
=\big(\mathsf T_{w_1,q_1}\cdots\mathsf T_{w_n,q_n}\mathfrak D\big)[1].
\tag{13}
\]

They can be split into a source multiplication and a row division. Equations (2), (11), and (13) give a concrete bounded deformation on finite words of the actual row and source insertions. They may be combined with a separate treatment of the interactions in $M_\kappa$; no claim that those interactions have become one-particle factors is made here.

There is a topological constraint on using (13) as an ordinary functional Taylor expansion. On $\Gamma_\rho$,

\[
\frac1{2\pi i}\oint_{\Gamma_\rho}\frac{R'(u)}{R(u)}\,du=n,
\tag{14}
\]

because all $q$ zeros are inside and all $w$ poles are outside. Thus $R$ in the order-$n$ sector has nonzero winding, whereas the initial function $R=1$ has winding zero. A global single-valued $\log R$ on that circle is unavailable. An analytic translation argument around a zero logarithmic field must retain this discrete charge or move to a larger function space; treating $\log R$ as a small single-valued perturbation would lose it.

The resulting concrete object is a shifted Cauchy Fredholm determinant driven by the empirical rational function $P_q/P_w$. Its remaining coupling to $M_\kappa$ and the unbounded integration order still prevents an immediate stationary-profile asymptotic. The factorization removes one explicit two-determinant complication and supplies a fixed-contour operator suitable for further source-preserving resummation; it does not identify the Prähofer–Spohn kernel.
