# Ultraviolet fluctuation of the charge generator

Date: 2026-10-29. Status: direct Wiener-chaos derivation, not independently reviewed. No numerical computation was performed.

The explicit second-chaos contribution in [the local charge kernel](giant-local-charge-kernel.md) has a Gaussian ultraviolet limit after multiplication by its small label. The limit is a spatial derivative of a new white noise, independent of every fixed packet of the original spatial white noise. This is a statement about the equal-time generator observable. It does not produce white noise in physical time or identify a limiting time evolution.

## Observable and limit

Let $W=(W^1,W^2,W^3)$ be standard real spatial white noise on $\mathbb R$. For a real Schwartz test $\varphi$, define

\[
B_\xi^\alpha(\varphi)
=\frac{2}{3\xi^4}
\sum_{b,c}\epsilon_{\alpha bc}
\int_{u<v}e^{-(v-u)/\xi^2}
[\varphi(v)-\varphi(u)]\,dW^b(u)dW^c(v),
\]

\[
F_\xi^\alpha(\varphi)=\xi B_\xi^\alpha(\varphi),\qquad \xi>0.
\tag{1}
\]

For every finite collection of components and tests, jointly with every fixed finite family of packets of $W$,

\[
\boxed{
F_\xi^\alpha(\varphi)
\ \Longrightarrow
\frac{\sqrt2}{3}\int\varphi'(u)\,d\widetilde W^\alpha(u),
\qquad \xi\downarrow0,
}
\tag{2}
\]

where the three components of $\widetilde W$ are independent standard white noises, independent of $W$. The limiting variables may be realized on a product extension of the original probability space. The sign convention for the distributional derivative is immaterial to the stated law.

## Symmetric kernel and covariance

Put $\mathcal H=L^2(\mathbb R;\mathbb R^3)$, with isonormal process $W(g)$. In the convention $\operatorname{Var}I_2(f)=2\|f\|_{\mathcal H^{\otimes2}}^2$, equation (1) is $I_2(f_\xi^{\alpha,\varphi})$ with symmetric kernel

\[
\boxed{
f_\xi^{\alpha,\varphi}((u,b),(v,c))
=\frac{e^{-|v-u|/\xi^2}}{3\xi^3}
[\varphi(v)-\varphi(u)]\epsilon_{\alpha bc}.
}
\tag{3}
\]

Swapping $(u,b)$ and $(v,c)$ reverses both antisymmetric factors. The integral over the two ordered half-planes supplies the coefficient in (1).

Contracting the component indices gives the exact covariance

\[
\mathbb E[F_\xi^\alpha(\varphi)F_\xi^\beta(\psi)]
=\delta_{\alpha\beta}\frac8{9\xi^6}
\int_0^\infty e^{-2s/\xi^2}
\langle\varphi(\cdot+s)-\varphi,
\psi(\cdot+s)-\psi\rangle\,ds.
\tag{4}
\]

Fourier transformation evaluates the $s$ integral. Its multiplier is

\[
\frac8{9\xi^6}
\int_0^\infty e^{-2s/\xi^2}2(1-\cos ks)\,ds
=\frac29\frac{k^2}{1+\xi^4k^2/4}.
\]

Consequently,

\[
\boxed{
\mathbb E[F_\xi^\alpha(\varphi)F_\xi^\beta(\psi)]
=\delta_{\alpha\beta}\frac29
\left\langle\varphi',
\left(I-\frac{\xi^4}{4}\partial_u^2\right)^{-1}
\psi'\right\rangle.
}
\tag{5}
\]

The covariance converges to $\delta_{\alpha\beta}(2/9)\langle\varphi',\psi'\rangle$. Its error is bounded by

\[
\frac{\xi^4}{18}\|\varphi''\|_2\|\psi''\|_2.
\tag{6}
\]

In particular $\operatorname{Var}F_\xi^\alpha(\varphi)\leq(2/9)\|\varphi'\|_2^2$ uniformly.

## Vanishing operator norm

Let $A_\xi^{\alpha,\varphi}$ be the selfadjoint Hilbert–Schmidt operator on $\mathcal H$ with kernel (3). The matrix $(\epsilon_{\alpha bc})_{bc}$ has operator norm one. Since $|\varphi(v)-\varphi(u)|\leq\|\varphi'\|_\infty|v-u|$, the Schur bound gives

\[
\boxed{
\|A_\xi^{\alpha,\varphi}\|_{\rm op}
\leq\frac{2\xi}{3}\|\varphi'\|_\infty,
\qquad
\|A_\xi^{\alpha,\varphi}\|_{\rm HS}^2
\leq\frac19\|\varphi'\|_2^2.
}
\tag{7}
\]

For every fixed finite real linear combination of the observables, the combined kernel therefore has operator norm $O(\xi)$ and bounded Hilbert–Schmidt norm.

Here is a direct Gaussian-limit argument. If the eigenvalues of a real symmetric Hilbert–Schmidt kernel $A$ are $(\lambda_j)$, then

\[
I_2(A)=\sum_j\lambda_j(Z_j^2-1)
\]

in $L^2$, for independent standard Gaussians $Z_j$. Its cumulants are

\[
\kappa_r(I_2(A))
=2^{r-1}(r-1)!\operatorname{Tr}(A^r),\qquad r\geq2.
\tag{8}
\]

For $r\geq3$,

\[
|\operatorname{Tr}(A_\xi^r)|
\leq\|A_\xi\|_{\rm op}^{r-2}\|A_\xi\|_{\rm HS}^2
=O(\xi^{r-2}).
\tag{9}
\]

Equivalently, expanding the exact characteristic function of each $\lambda_j(Z_j^2-1)$ shows

\[
\log\mathbb E e^{iI_2(A_\xi)}
=-\operatorname{Tr}(A_\xi^2)+O(\|A_\xi\|_{\rm op}\|A_\xi\|_{\rm HS}^2).
\tag{10}
\]

For small $\xi$ the logarithmic series converges absolutely, so (10), (5), and the linear-combination argument prove joint Gaussian convergence. No moment-determinacy assumption is required. As a quantitative check, the fourth cumulant of one component satisfies

\[
0\leq\kappa_4(F_\xi^\alpha(\varphi))
\leq\frac{64}{27}\xi^2
\|\varphi'\|_\infty^2\|\varphi'\|_2^2.
\tag{11}
\]

## Independence from the original noise

Fix $g\in\mathcal H$ and a combined kernel $A_\xi$. In its eigenbasis, completing the square in each Gaussian coordinate gives

\[
\mathbb E e^{iI_2(A_\xi)+iW(g)}
=\mathbb E e^{iI_2(A_\xi)}
\exp\!\left[-\frac12
\langle g,(I-2iA_\xi)^{-1}g\rangle\right].
\tag{12}
\]

This identity follows first for finite-rank kernels and passes to the Hilbert–Schmidt limit. Since $A_\xi$ is selfadjoint,

\[
\|(I-2iA_\xi)^{-1}-I\|_{m op}
\leq2\|A_\xi\|_{m op}=O(\xi).
\tag{13}
\]

The second factor of (12) thus tends to $\exp(-\|g\|_2^2/2)$, proving independence in (2) for any fixed finite packet family by taking linear combinations of its packets. By approximation with bounded Gaussian cylinder functions, this also yields stable convergence relative to $\sigma(W)$: a bounded observable of the original noise factors from every bounded continuous test of the limiting finite vector.

## Consequence and limitation

If $\|\varphi'\|_2>0$, the limiting Gaussian in (2) is nondegenerate. Therefore, for every fixed $K<\infty$,

\[
\boxed{
\mathbb P\{|B_\xi^\alpha(\varphi)|\leq K\}\longrightarrow0.
}
\tag{14}
\]

Indeed, after multiplication by $\xi$, the event lies in an interval shrinking to a point at which the Gaussian law has no atom. This is stronger than divergence of the variance alone.

This projected contribution is an ultraviolet fluctuation with correlation length $\xi^2$. Its normalized limit is independent of all fixed resolved packets of $W$. At finite $\xi$ it is exactly orthogonal to every first-chaos observable, so it cannot be a linear translation or spin-rotation derivative of the original field in $L^2$. The calculation does not assert a Gaussian limit for the full generator. Nor does it supply correlations at distinct physical times, a stochastic forcing term for the physical dynamics, or the stationary KPZ profile.
