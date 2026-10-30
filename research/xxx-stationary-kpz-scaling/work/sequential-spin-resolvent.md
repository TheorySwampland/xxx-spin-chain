# A controlled spin source for the sequential-chain resolvent

Date: 2026-10-29. Status: exact spatial source reconstruction and quantitative Hilbert-space reduction, not independently reviewed outside this exploration. No numerical computation was performed.

## Result

The physical Gaussian spin field can be reconstructed from the spatial paths of two adjacent sequential carriers at one fixed positive label. A smooth cutoff of the reconstruction's collinearity singularity and a finite spatial mesh give bounded carrier-cylinder sources \(S_h(f)\) with

\[
\boxed{
\|W(f)-S_h(f)\|_{L^2(\gamma)}
\leq C_\xi\left[h^{1/10}\|f\|_2+h\|f'\|_2\right].
}
\tag{1}
\]

The constants do not grow with the support length of \(f\). The source uses only the adjacent chain coordinates \(n_0,n_1\) at finitely many spatial cuts. Smooth carrier-polynomial approximation can be added after fixing the mesh, with an arbitrarily small additional error.

The [closed regularized time flow](regularized-rapidity-flow.md) is unitary, so (1) controls the physical spin two-point function uniformly over **all** regularized times, not only on a compact time interval. It also controls the normalized resolvent \(zR(z)\) uniformly as \(z\downarrow0\). This provides a controlled source for the exact logarithmic-chain representation of the regularized dynamics.

The result does not replace the physical spin correlation by an ordinary single-site chain-spin correlation. Its source contains spatial increments and an Itô compensation. Nor does it truncate the auxiliary-index dynamics: that remains the infinite logarithmic Heisenberg chain, with the correlated spatial law described below.

## Sequential carrier field

Fix \(\xi>0\), set \(T=\mathcal T_{\xi,0}\), and define

\[
n_j(u)=N_{\xi,0}(T^jW;u),\qquad j\in\mathbb Z.
\]

At every fixed spatial cut \(u\), the variables \((n_j(u))_{j\in\mathbb Z}\) are independent uniform sphere spins. Repeated Burke factorization proves this finite-dimensional statement, and invertibility of \(T\) extends it to both index directions.

The [sequential reconstruction](sequential-carrier-reconstruction.md) proves that this cut chain is an autonomous factor of the regularized time flow. Its equation is the logarithmic nearest-neighbor spin equation recorded in [the sequential Ishimori note](sequential-ishimori-flow.md):

\[
\mathsf A_\xi n_j
=\frac1\xi n_j\times
\left[
\frac{n_{j-1}}{1+n_{j-1}\cdot n_j}
+\frac{n_{j+1}}{1+n_j\cdot n_{j+1}}
\right].
\tag{2}
\]

It holds in the established fractional-moment domain. No separate uniqueness assertion for arbitrary infinite-chain classical solutions is needed: the Koopman factor fixes the stationary flow under consideration.

Spatial cuts are correlated. Their joint law is given constructively by the Burke cascade. For a finite index window, begin with independent uniform spins at one cut and a Brownian input at its left index; then use

\[
dn_j=\frac{P_{n_j}}\xi,dW_j-\frac{n_j}{\xi^2}du,
\qquad
dW_{j+1}=O_{n_j}dW_j+\frac{2n_j}\xi du,
\]

\[
P_n=I-nn^{\mathsf T},\qquad O_n=2nn^{\mathsf T}-I.
\tag{3}
\]

These finite stationary spatial laws are consistent when indices are added or discarded. They specify the joint spatial field on which the pointwise-in-\(u\) chain time flow acts. Replacing different spatial cuts by independent copies would change the physical source law.

## Two adjacent paths and the physical input

Write \(n=n_0\), \(m=n_1\), and \(X=(n,m)\in S^2\times S^2\). In the original input filtration, (3) gives the closed spatial SDE

\[
\boxed{
\begin{aligned}
dn&=\frac{P_n}\xi dW-\frac n{\xi^2}du,\\
dm&=\frac{P_mO_n}\xi dW
+\frac{2P_mn-m}{\xi^2}du.
\end{aligned}}
\tag{4}
\]

The coefficients are smooth and bounded on the compact product of spheres. Its invariant law is product uniform measure. Set

\[
\mathcal A(X)=\frac1\xi
\begin{pmatrix}P_n\\P_mO_n\end{pmatrix},
\qquad
b(X)=\frac1{\xi^2}
\begin{pmatrix}-n\\2P_mn-m\end{pmatrix}.
\]

The noise Gram is

\[
G(X)=\mathcal A^{\mathsf T}\mathcal A
=\frac{P_n+O_nP_mO_n}{\xi^2}.
\tag{5}
\]

If \(z=n\cdot m\), its eigenvalues are \(2/\xi^2\), \((1+z)/\xi^2\), and \((1-z)/\xi^2\). Thus it is invertible away from collinearity. With

\[
H(X)=G(X)^{-1}\mathcal A(X)^{\mathsf T},
\]

one has the exact Itô source identity

\[
\boxed{dW=H(X)[dX-b(X)du].}
\tag{6}
\]

The adjacent angle has stationary density \(1/2\) on \((-1,1)\), drift \((1+z)(1-3z)/\xi^2\), and variance \(2(1-z)(1+z)^2/\xi^2\). Its scale distances to both endpoints are infinite, so a stationary path does not reach collinearity on a compact interval. Alternatively, the cutoff construction below defines (6) directly as an \(L^2\) limit and needs no inverse moment assumption.

The mean of \(\operatorname{tr}G^{-1}\) diverges. This does not invalidate (6), because the covariance of the combined integrator cancels the inverse exactly:

\[
H\mathcal A=I,
\qquad H\mathcal A\mathcal A^{\mathsf T}H^{\mathsf T}=I.
\]

For comparison with a radial phase, let \(A_0=\int n\cdot dW\). Then (4) also gives

\[
dA_0=
\frac{\xi[(n-zm)\cdot dm-z(m-zn)\cdot dn]}{1-z^2}
-\frac2\xi du,
\qquad
dW=\xi P_n\,dn+n\,dA_0.
\tag{7}
\]

The deterministic term in (7) is the Itô correction. Dropping it or substituting an ordinary chain-spin covariance would change the physical source.

## Collinearity cutoff with a sharp norm error

Let \(0<\varepsilon<1/4\), and choose a smooth function \(\chi_\varepsilon(X)\) that is zero when \(1-z^2\leq\varepsilon\), one when \(1-z^2\geq2\varepsilon\), and between zero and one elsewhere. Put

\[
H_\varepsilon=\chi_\varepsilon H.
\]

This is a globally smooth matrix coefficient on the sphere product, extended by zero near collinearity. Coarse but sufficient bounds are

\[
\|H_\varepsilon\|_\infty\leq C_\xi\varepsilon^{-1},
\qquad
\operatorname{Lip}(H_\varepsilon)
\leq C_\xi\varepsilon^{-2}.
\tag{8}
\]

For a deterministic smooth vector test \(f\), define

\[
S_\varepsilon(f)
=\int f(u)^{\mathsf T}H_\varepsilon(X_u)
[dX_u-b(X_u)du]
=\int\chi_\varepsilon(X_u)f(u)\cdot dW_u.
\]

Itô isometry and the uniform angle law give

\[
\begin{aligned}
\|W(f)-S_\varepsilon(f)\|_2^2
&=\int|f(u)|^2
\mathbb E(1-\chi_\varepsilon)^2du\\
&\leq2\varepsilon\|f\|_2^2.
\end{aligned}
\tag{9}
\]

The bound depends on the probability of a collinear angle at a typical cut, not on the probability of hitting a cutoff somewhere along a long path. This avoids a logarithmic loss and avoids any factor proportional to the total observation length.

## Finite spatial mesh

Let \(u_r=rh\), with \(0<h\leq1\), and use cell averages

\[
f_r=\frac1h\int_{u_r}^{u_{r+1}}f(u)du.
\]

Let \(P_h^{\rm sp}\) be the explicitly defined spatial Markov semigroup of (4), and put

\[
\beta_h(X)=P_h^{\rm sp}\operatorname{id}(X)-X
=\mathbb E_X(X_h-X_0).
\]

Define the bounded finite-grid carrier cylinder

\[
\boxed{
S_{\varepsilon,h}(f)
=\sum_r f_r^{\mathsf T}H_\varepsilon(X_{u_r})
[X_{u_{r+1}}-X_{u_r}-\beta_h(X_{u_r})].
}
\tag{10}
\]

Only cells meeting the support of \(f\) are included. The exact conditional increment \(\beta_h\) is used rather than its first Euler approximation. This keeps every summand centered and makes errors in disjoint cells orthogonal.

Here is the norm estimate. Write

\[
X_{u_{r+1}}-X_{u_r}-\beta_h(X_{u_r})
=\int_{u_r}^{u_{r+1}}\mathcal A(X_u)dW_u+\eta_r,
\]

where

\[
\eta_r=\int_{u_r}^{u_{r+1}}
[b(X_u)-\mathbb E(b(X_u)\mid X_{u_r})]du.
\]

Smooth bounded coefficients give
\(\|\eta_r\|_2\leq C_\xi h^{3/2}\).
It is a martingale difference across cells, as is its product with the predictable coefficient in (10). Thus the total compensated-drift error has norm at most
\(C_\xi\varepsilon^{-1}h\|f\|_2\).

For the stochastic part, use

\[
\begin{aligned}
f(u)^{\mathsf T}\chi_\varepsilon(X_u)
-f_r^{\mathsf T}H_\varepsilon(X_{u_r})\mathcal A(X_u)
={}&[f(u)-f_r]^{\mathsf T}\chi_\varepsilon(X_u)\\
&+f_r^{\mathsf T}[H_\varepsilon(X_u)-H_\varepsilon(X_{u_r})]
\mathcal A(X_u).
\end{aligned}
\]

The state increment has mean square \(O_\xi(h)\). Itô isometry, (8),
\(\|f-f_{\rm step}\|_2\leq h\|f'\|_2\), and
\(\sum_rh|f_r|^2\leq\|f\|_2^2\) consequently give

\[
\boxed{
\|W(f)-S_{\varepsilon,h}(f)\|_2
\leq C_\xi\left[
(\sqrt\varepsilon+\varepsilon^{-2}\sqrt h)\|f\|_2
+h\|f'\|_2\right].
}
\tag{11}
\]

The lower-order compensated-drift error has been absorbed in the displayed bound. Choosing \(\varepsilon=h^{1/5}\) proves (1), with
\(S_h=S_{h^{1/5},h}\).

For each fixed mesh and cutoff, (10) is a bounded smooth function of finitely many carrier values. It can be approximated uniformly by carrier polynomials. Thus the physical packet belongs to the \(L^2\) closure of explicit finite-grid cylinders of just two adjacent sequential paths, with the quantitative error (1) before the optional polynomial approximation.

The construction was written for compactly supported smooth profiles. Schwartz profiles follow by compact truncation in the \(L^2\) and derivative \(L^2\) norms appearing in (11); that truncation also has a time-uniform error by unitarity.

## Uniform control of the entire time correlation

Let \(G_\xi(\tau)\) be the regularized time group, and write

\[
e_h(f)=C_\xi[h^{1/10}\|f\|_2+h\|f'\|_2].
\]

Unitarity gives, for every \(\tau\in\mathbb R\),

\[
\boxed{
\begin{aligned}
&\left|\langle W(f),G_\xi(\tau)W(g)\rangle
-\langle S_h(f),G_\xi(\tau)S_h(g)\rangle\right|\\
&\qquad\leq e_h(f)\|g\|_2
+[\|f\|_2+e_h(f)]e_h(g).
\end{aligned}}
\tag{12}
\]

No time-growth estimate appears on the right. This is a source approximation under the exact time flow, not a finite-time Taylor approximation.

For its generator \(\mathsf A_\xi\) and \(\operatorname{Re}z>0\), the resolvent bound gives the corresponding estimate

\[
\boxed{
\begin{aligned}
&\left|\langle W(f),(z-\mathsf A_\xi)^{-1}W(g)\rangle
-\langle S_h(f),(z-\mathsf A_\xi)^{-1}S_h(g)\rangle\right|\\
&\qquad\leq
\frac{e_h(f)\|g\|_2+[\|f\|_2+e_h(f)]e_h(g)}{\operatorname{Re}z}.
\end{aligned}}
\tag{13}
\]

For real \(z>0\), the error in the normalized resolvent \(zR(z)\) is uniform down to zero frequency. The same statements hold for any clock multiplier because the time evolution remains unitary.

The source control is also uniform under the critical large-space packet dilation. If \(f_\lambda(u)=\lambda f(\lambda^2u)\), then

\[
\|f_\lambda\|_2=\|f\|_2,
\qquad
\|f_\lambda'\|_2=\lambda^2\|f'\|_2.
\tag{14}
\]

Thus (12)–(13) remain uniform for \(0<\lambda\leq1\), even though the packet support grows. The number of spatial grid points grows, but the Hilbert-space residual does not. This permits taking a long-time, small-momentum limit first at fixed source mesh, and removing the mesh afterward with a controlled error.

## Exact chain-field representation and its remaining memory

The entire spatial sequential-carrier field is measurable from \(W\), and (6) reconstructs \(W\) from that field. Hence their probability algebras agree modulo null sets. Under this identification, the regularized group acts by the autonomous logarithmic chain flow (2) at every spatial cut, while the initial joint law across cuts is the Burke cascade (3).

Equations (10)–(13) therefore represent the physical spin resolvent as the limit of explicit adjacent-site, finite-spatial-grid source correlations in that chain field. They do not identify it with \(\mathbb E[n_0(\tau)\cdot n_j(0)]\) under a single independent-spin chain. The spatial increments and compensation in (10), and the correlations between different cuts, remain part of the source.

No completeness theorem for the input-past noise at one fixed cut is required. The separate [inverse-Darboux contraction](sequential-carrier-reconstruction.md) gives exponential finite-chain approximations of every positive-label carrier at that cut. It deliberately does not identify the full input-past sigma-field with the one-cut spin chain. The two-path source above bypasses that unresolved filtration question.

The auxiliary-index dynamics is still infinite. A source depending on sites zero and one evolves under (2) through both neighboring directions. The singular interaction prevents assuming a deterministic uniform propagation bound in that index. Obtaining a useful finite-index dynamical truncation or estimating its boundary memory remains a genuine long-time problem.

## A legitimate variational domain

The infinite instantaneous current variance does not prevent a resolvent variational principle for the physical packet. Write \(\mathsf H_\xi=-i\mathsf A_\xi\). For real \(z>0\),

\[
\boxed{
\operatorname{Re}\langle F,(z-\mathsf A_\xi)^{-1}F\rangle
=\sup_{g\in D(\mathsf H_\xi)}
\left[2\operatorname{Re}\langle F,g\rangle
-z\|g\|_2^2-z^{-1}\|\mathsf H_\xi g\|_2^2\right].
}
\tag{15}
\]

This follows from the positive operator
\(zI+z^{-1}\mathsf H_\xi^2\), and requires only \(F\in L^2\). It never inserts the nonexistent vector \(\mathsf H_\xi W(f)\).

The source in (15) can be replaced by (10) with the uniform resolvent error (13). A concrete admissible trial core is obtained by convolving bounded finite-grid carrier cylinders with a smooth compact-frequency kernel in the regularized time group, as in [the Stone-core construction](regularized-rapidity-flow.md#spectral-phase-and-a-dense-hilbert-space-core). Completeness of the spatial chain field makes that regularized cylinder family dense. This supplies an explicit source and domain for a future memory or variational calculation; it does not estimate the remaining dynamical denominator in (15).

## Scope

The new estimate is the support-independent source error (1), and consequently the all-time and low-frequency controls (12)–(14). It turns the physical spin cyclic problem into a precisely weighted observable problem for the stationary logarithmic chain field, without replacing the source by a chain spin or discarding a residual noise factor.

No decay exponent or KPZ profile follows yet. The unresolved step is dynamical: estimate the temporal chain-field resolvent for these explicit sources, or control a finite-index projection and its boundary memory. The microscopic fundamental-to-giant comparison remains separate from that regularized-flow problem.
