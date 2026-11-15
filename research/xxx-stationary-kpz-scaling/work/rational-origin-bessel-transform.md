# Rational origin Bessel transform

Date: 2026-11-15. Status: an exact operation on each complete marked-origin block and a real-time bound for that operation, not independently reviewed. No numerical simulation or quadrature was performed. The stationary KPZ limit remains unresolved.

The dynamical failure of static holomorphic-kernel invariance admits an explicit all-time operation. After the integrated contact cancellation of [the holomorphic-row theorem](rational-holomorphic-row-delay.md), the $k$ marked row origins are integrated by minors of the ordinary free lattice Schrödinger propagator. The spectator amplitude still contains the actual first determinant, rational source factors, both source families and every unmarked row. No free-particle replacement of the XXX correlation is made.

The operation supplies its exact time-degree threshold, a factorial leading coefficient, a convergent Schur expansion, and a weighted real-time bound. The analytic radius of the actual spectator amplitude is the precise remaining obstruction to using an unweighted unitary estimate on the full source.

## Complete origin block

At original integration order $n$, replace the common second kernel by $G+\lambda H$ as in the holomorphic-row theorem. Fix a set of $k\geq1$ marked rows, all using the same jointly holomorphic kernel $H$. Their complete contact contributions integrate to zero separately in every source sector. In particular, at an unshifted contact $w=a$, the original numerator supplies one factor $a-b$ for every shifted source, and the second determinant supplies the other; both powers of the mixed denominator cancel. The marked contours may therefore be contracted inside every source circle.

Hold all unmarked row and source variables on their prescribed contours, temporarily treating them as spectators. The product of the first and marked second determinants is alternating twice in the marked coordinates. Thus the marked-row block has the exact form

\[
\oint\prod_{j=1}^{k}\frac{dw_j}{2\pi i}\,
\Delta(w)^2\,\mathcal R(w;\text{spectator})
\prod_{j=1}^{k}b_{M,t}(w_j),
\tag{1}
\]

where

\[
b_{M,t}(w)=\left(\frac{w}{w-1}\right)^M
\exp\!\left[-\frac{it}{2w(w-1)}\right],\qquad M\geq0.
\]

Here $\mathcal R$ is defined by dividing the **complete original rational prefactor and the two determinants** by $\Delta(w)^2$. It is symmetric and holomorphic in the contracted marked polydisk. It retains its exact dependence on the counting parameter and on all spectators. The phases of the source and unmarked row variables, their original measures, and the original factorial and occupation normalization remain outside (1). If $G,H$ do not depend on time, neither does $\mathcal R$.

Introduce the local momentum coordinate

\[
x=h(w)=\frac{w}{w-1},\qquad
w=\frac{x}{x-1},\qquad
\frac1{2w(w-1)}=\frac{x+x^{-1}-2}{2}.
\tag{2}
\]

This change is performed only near the marked origins; it does not move any original contour to the physical vertical line. Since

\[
\Delta(w)^2\prod_jdw_j
=(-1)^k\Delta(x)^2\prod_j(1-x_j)^{-2k}dx_j,
\]

put

\[
A(x;\text{spectator})
=(-1)^k\prod_j(1-x_j)^{-2k}
\mathcal R\!\left(\frac{x_1}{x_1-1},\ldots,
\frac{x_k}{x_k-1};\text{spectator}\right).
\tag{3}
\]

The block (1) is exactly the linear operation

\[
\boxed{
\mathfrak B_{k,M,t}[A]
=e^{ikt}\oint\prod_{j=1}^{k}\frac{dx_j}{2\pi i}\,
\Delta(x)^2 A(x)
\prod_{j=1}^{k}x_j^M
\exp\!\left[-\frac{it}{2}(x_j+x_j^{-1})\right].
}
\tag{4}
\]

Its small circles may be chosen uniformly while the spectators remain on their compact, separated contours. The transformation has retained the original integration order $n$ and marked-row count $k$.

## Exact propagator minor

For real $t$, define the convolution operator $U_t$ on $\ell^2(\mathbb Z)$ by the Fourier multiplier $e^{-it\cos\theta}$. Equivalently,

\[
U_t(p,q)=(-i)^{p-q}J_{p-q}(t),
\qquad
e^{-it(x+x^{-1})/2}
=\sum_{r\in\mathbb Z}(-i)^rJ_r(t)x^r.
\tag{5}
\]

The second identity can also serve as the definition of the integer-order Bessel functions here; it follows by multiplying the two exponential series. The Fourier multiplier has modulus one for real $t$, so $U_t$ is unitary. Its entries are not probabilities.

Expand the symmetric holomorphic amplitude in Schur polynomials,

\[
A(x)=\sum_{\lambda:\,\ell(\lambda)\leq k}a_\lambda s_\lambda(x).
\tag{6}
\]

Pad every partition $\lambda$ with zeros to length $k$. For $i,j=0,\ldots,k-1$, set

\[
p_i=i,\qquad q_j(\lambda)=-M-1-j-\lambda_{k-j},
\qquad D=k(M+k).
\tag{7}
\]

Then the exact result is

\[
\boxed{
\mathfrak B_{k,M,t}[A]
=k!e^{ikt}\sum_{\lambda:\,\ell(\lambda)\leq k}
a_\lambda\,
\det\big[U_t(p_i,q_j(\lambda))\big]_{i,j=0}^{k-1}.
}
\tag{8}
\]

To verify it, write

\[
s_\lambda(x)\Delta(x)^2
=\det[x_r^i]_{r,\,i=0}^{k-1}
\det[x_r^{j+\lambda_{k-j}}]_{r,\,j=0}^{k-1}.
\]

Expanding the two determinants and integrating each variable gives $k!$ times the determinant of the moments

\[
\oint\frac{dx}{2\pi i}\,x^{M+i+j+\lambda_{k-j}}
e^{-it(x+x^{-1})/2}
=(-i)^{M+i+j+\lambda_{k-j}+1}
J_{M+i+j+\lambda_{k-j}+1}(t),
\]

which are exactly the entries in (8). This derivation uses the actual rational spectator amplitude through its coefficients $a_\lambda$; it does not average or discard that amplitude.

## Exact onset

The propagator minor in (8) starts at time degree $D+|\lambda|$. Its leading coefficient is nonzero:

\[
\begin{aligned}
&\det[U_t(p_i,q_j(\lambda))]\\
&\quad=(-1)^{k(k-1)/2}
\left(-\frac i2\right)^{D+|\lambda|}
\frac{\prod_{1\leq i<j\leq k}(\lambda_i-\lambda_j+j-i)}
{\prod_{i=1}^{k}(M+\lambda_i+2k-i)!}
\,t^{D+|\lambda|}
+O(t^{D+|\lambda|+2}).
\end{aligned}
\tag{9}
\]

For a direct proof, use the leading term of each Bessel series and evaluate the factorial determinant. If $x_j=M+j+\lambda_{k-j}+1$, multiply its column $j$ by $(x_j+k-1)!$. The resulting entries are monic polynomials of degrees $k-1-i$. Their reversed-degree Vandermonde gives (9).

In particular,

\[
[t^D]\mathfrak B_{k,M,t}[A]
=(-1)^{k(k-1)/2}k!\left(-\frac i2\right)^D
\frac{\prod_{j=0}^{k-1}j!}{\prod_{j=0}^{k-1}(M+k+j)!}\,A(0).
\tag{10}
\]

The outside spectator phases cannot lower this degree. Formula (10) refines the vanishing theorem by giving the exact confluent-amplitude operation at its first allowed degree. Its later spectator and source integrals may still cancel.

## Weighted real-time estimate

Suppose $A$ is holomorphic on a neighborhood of the closed polydisk $|x_j|\leq R$, with $0<R<1$, and let $M_A(R)$ be its supremum there. The operation satisfies the all-real-time estimate

\[
\boxed{
|\mathfrak B_{k,M,t}[A]|
\leq k!M_A(R)R^{k(M+k)}
\exp\!\left[\frac{k|t|}{2}(R^{-1}-R)\right].
}
\tag{11}
\]

This bound keeps the oscillatory regular part of the phase. It is stronger than estimating each of the two exponentials in (4) separately by its absolute maximum and then bounding the two Vandermondes pointwise.

For a proof, Schur orthogonality on the torus gives

\[
\sum_\lambda|a_\lambda|^2R^{2|\lambda|}\leq M_A(R)^2.
\tag{12}
\]

No representation-theoretic input is needed for (12): multiply each Schur polynomial by $\Delta(e^{i\theta})$, use its alternating determinant, and integrate distinct Fourier monomials. The normalized measure is $|\Delta(e^{i\theta})|^2d^k\theta/[k!(2\pi)^k]$.

Define the bounded weighted convolution operator

\[
V_R(p,q)=R^{-(p-q)}U_t(p,q).
\]

Its Fourier multiplier is

\[
\exp\!\left[-\frac{it}{2}
\left(R^{-1}e^{i\theta}+R e^{-i\theta}\right)\right],
\]

so $\|V_R\|\leq\exp[|t|(R^{-1}-R)/2]$. The partitions in (7) parametrize all $k$-element subsets of $\{q\leq-M-1\}$. Moreover,

\[
R^{-|\lambda|}\det[U_t(p_i,q_j(\lambda))]
=R^D\det[V_R(p_i,q_j(\lambda))].
\]

Cauchy–Binet applied first to finite source intervals and then increased to the half-line yields

\[
\sum_\lambda R^{-2|\lambda|}
|\det[U_t(p_i,q_j(\lambda))]|^2
\leq R^{2D}\|V_R\|^{2k}.
\tag{13}
\]

Cauchy–Schwarz with (12) proves (11), and also proves absolute convergence of (8).

There is a controlled finite version. If $0<R_0<R_1<1$ lie in the analytic domain of $A$, deleting the terms $|\lambda|\geq L$ in (8) has error at most

\[
\boxed{
k!M_A(R_1)\left(\frac{R_0}{R_1}\right)^L
R_0^D\exp\!\left[\frac{k|t|}{2}(R_0^{-1}-R_0)\right].
}
\tag{14}
\]

This follows by the same argument, extracting $(R_0/R_1)^L$ from the tail. Equations (8) and (14) are an explicit closed evaluation and truncation operation on an analytic marked-row block, without replacing the remaining source integrations.

## Actual source limitation

For the physical regular addition

\[
H(w,q)=\frac12\left[\frac1{w-q-1}+\frac1{w-q+1}\right],
\]

the amplitude in (3) is rational in the marked coordinates before the remaining integrations. Its nearest possible singularities include the unshifted first-determinant contacts $w=a$, or $x=h(a)$, lying on the source scale. The contact theorem permits their **integrated** cancellation; it does not make the rational amplitude $A$ pointwise holomorphic through them.

Consequently (11) applies with a fixed small $R$ inside all source bands. The unweighted bound $|\det U_t|\leq1$ cannot alone control (8), because the Schur coefficients of that amplitude need not be square summable at radius one. Using $R=1$ would require a new source-integrated analytic continuation or cancellation theorem. It is not supplied by the unitarity of the auxiliary propagator.

At the actual admissible small radius, the exponent in (11) is

\[
k\left[-(M+k)\log(1/R)+\frac{|t|}{2}(R^{-1}-R)\right].
\]

It controls a sufficiently distant or sufficiently high marked-row sector, but it need not decrease in the target window $M\asymp t^{2/3}$. The other source and unmarked-row phases also remain to be integrated. No uniform decay estimate for the complete KPZ-scale spin source follows from (11).

The result therefore supplies an exact dynamic operation beyond a formal origin-residue statement, and locates the next necessary cancellation sharply: control the complete spectator amplitude across its source-contact singularities, or retain those contacts in a resummed operation whose effective analytic radius approaches the physical momentum circle.
