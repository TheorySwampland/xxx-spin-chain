# The focusing Ablowitz–Ladik spectral law at the Cauchy endpoint

Date: 2026-10-29. Status: analytic finite-interval gauge and exact equilibrium Lyapunov exponent, not independently reviewed. No numerical computation was performed.

The focusing Ablowitz–Ladik transfer matrix has a particularly simple spectral description under the endpoint product law

\[
\mu_0(d\alpha)=\frac{d^2\alpha}{\pi(1+|\alpha|^2)^2}.
\]

Its determinant-one normalization is gauge equivalent, up to bounded endpoint factors, to a product of independent uniformly oriented spin matrices. Consequently its top Lyapunov exponent is exactly

\[
\boxed{
\gamma(\lambda)=r\coth(2r)-\frac12,
\qquad r=\log|\lambda|,
\qquad \gamma(\lambda)=0\text{ if }|\lambda|=1.
}
\tag{1}
\]

The value at \(r=0\) is the continuous extension. The construction is meaningful for nondecaying stationary data. It is a finite-interval transfer and ergodic matrix-product statement; no scattering boundary condition or defocusing CMV identification is used.

## Convention and time normalization

Angelopoulos–Killip–Visan use the focusing equation

\[
i\partial_t\alpha_n
=-(1+|\alpha_n|^2)(\alpha_{n+1}+\alpha_{n-1})+2\alpha_n
\tag{2}
\]

and the parallel-frame spin equation

\[
\partial_t\boldsymbol n_n
=-2\boldsymbol n_n\times
\left[
\frac{\boldsymbol n_{n+1}}{1+\boldsymbol n_n\cdot\boldsymbol n_{n+1}}
+\frac{\boldsymbol n_{n-1}}{1+\boldsymbol n_n\cdot\boldsymbol n_{n-1}}
\right].
\tag{3}
\]

These conventions are fixed by their equations (9), (11), (25)–(40), and Theorem 3.4 in [*Invariant measures for integrable spin chains and integrable discrete NLS*](https://arxiv.org/pdf/1807.08801).

For a spin flow with coefficient \(\kappa>0\) in place of \(-2\), the source time is \(t=-\kappa\tau/2\). Thus

\[
i\partial_\tau\alpha_n
=\frac\kappa2(1+|\alpha_n|^2)(\alpha_{n+1}+\alpha_{n-1})-\kappa\alpha_n.
\tag{4}
\]

In particular the centered carrier flow with coefficient \(\kappa=1/\xi\) has this normalization. The scalar change \(q_n=e^{-i\kappa\tau}\alpha_n\) removes the final on-site term. This scalar phase must be accounted for when changing Lax conventions.

## Focusing transfer and normalized time matrix

Set \(\rho_n=(1+|\alpha_n|^2)^{1/2}\). For \(\lambda\in\mathbb C\setminus\{0\}\), define

\[
L_n(\lambda)=
\begin{pmatrix}
\lambda&\alpha_n\\
-\overline\alpha_n&\lambda^{-1}
\end{pmatrix},
\qquad
\ell_n(\lambda)=\rho_n^{-1}L_n(\lambda).
\tag{5}
\]

The source-time matrix is

\[
A_n(\lambda)=i
\begin{pmatrix}
\lambda^2-1+\alpha_n\overline\alpha_{n-1}
&\lambda\alpha_n-\lambda^{-1}\alpha_{n-1}\\
\lambda^{-1}\overline\alpha_n-\lambda\overline\alpha_{n-1}
&1-\lambda^{-2}-\overline\alpha_n\alpha_{n-1}
\end{pmatrix}.
\tag{6}
\]

This pair and equation (2) appear with focusing sign \(\eta=1\) in equation (4) of [Coppini–Santini, *Modulation instability, periodic anomalous wave recurrence, and blow up in the Ablowitz–Ladik lattices*](https://doi.org/10.1088/1751-8121/ad0ce3). Their compatibility convention is

\[
\partial_t L_n=A_{n+1}L_n-L_nA_n.
\]

Since \(\det L_n=\rho_n^2\), the determinant-one time matrix is

\[
B_n(\lambda)=A_n(\lambda)-\frac12\operatorname{tr}A_n(\lambda)I,
\qquad
\partial_t\ell_n=B_{n+1}\ell_n-\ell_nB_n.
\tag{7}
\]

Indeed the determinant of the unnormalized compatibility equation gives
\(\partial_t\log\rho_n=\tfrac12\operatorname{tr}(A_{n+1}-A_n)\), exactly the scalar correction required in (7). For time \(\tau\) in (4), replace \(B_n\) by \(-\kappa B_n/2\).

For \(|\lambda|=1\), every \(\ell_n(\lambda)\) lies in \(\mathrm{SU}(2)\). This holds at every finite value of \(\alpha_n\), regardless of its size. The focusing sign in (5) is essential.

## Parallel frame and finite-interval spin gauge

Write

\[
U_n=\ell_n(1),\qquad
G_{n+1}=G_nU_n^{-1},\qquad
S_n=G_n\sigma_3G_n^{-1}=\boldsymbol n_n\cdot\boldsymbol\sigma,
\qquad G_n\in\mathrm{SU}(2).
\tag{8}
\]

The adjoint rotation of

\[
U_n^{-1}=\rho_n^{-1}
\begin{pmatrix}1&-\alpha_n\\\overline\alpha_n&1\end{pmatrix}
\]

sends \(e_3\) to

\[
\frac{(2\operatorname{Re}\alpha_n,-2\operatorname{Im}\alpha_n,1-|\alpha_n|^2)}
{1+|\alpha_n|^2}.
\tag{9}
\]

Thus (8) has exactly the parallel-frame convention of the cited source. Choose \(G_0\) once and use the recurrence in both directions; no antipodal edge is encountered when all \(\alpha_n\) are finite.

On a simply connected spectral domain excluding zero, select a branch of \(\log\lambda\). The elementary identity

\[
\ell_n(\lambda)
=\lambda^{\sigma_3/2}U_n\lambda^{\sigma_3/2}
\]

gives the exact gauge relation

\[
\boxed{
G_{n+1}\ell_n(\lambda)G_n^{-1}
=\lambda^{S_{n+1}/2}\lambda^{S_n/2}.
}
\tag{10}
\]

The sign change from changing the square-root branch occurs twice and cancels. Let
\(\Psi_{n+1}=\ell_n(\lambda)\Psi_n\), and put
\(\Phi_n=G_n\Psi_n\), \(\Xi_n=\lambda^{-S_n/2}\Phi_n\). Then (10) is equivalent to

\[
\boxed{
\Xi_{n+1}=D_n(\lambda)\Xi_n,
\qquad
D_n(\lambda)=\lambda^{S_n}=cI+sS_n,
\quad
c=\frac{\lambda+\lambda^{-1}}2,
\quad
s=\frac{\lambda-\lambda^{-1}}2.
}
\tag{11}
\]

Here \(\lambda^{S_n}\) is the globally single-valued Laurent matrix
\(\lambda P_{n,+}+\lambda^{-1}P_{n,-}\), where \(P_{n,\pm}=(I\pm S_n)/2\). In particular \(\det D_n=1\).

For any integers \(m<n\), write
\(P_{m,n}=\ell_{n-1}\cdots\ell_m\). The full finite-interval identity is

\[
\boxed{
G_nP_{m,n}G_m^{-1}
=\lambda^{S_n/2}
\bigl[D_{n-1}\cdots D_m\bigr]
\lambda^{-S_m/2}.
}
\tag{12}
\]

If \(r=\log|\lambda|\), the norms of either endpoint half factor and its inverse are \(e^{|r|/2}\). Since the frame matrices are unitary,

\[
\boxed{
\left|\log\|P_{m,n}\|-
\log\|D_{n-1}\cdots D_m\|\right|\leq |r|.
}
\tag{13}
\]

This estimate is independent of interval length and of the spin configuration. It gives a direct spectral comparison for the stationary infinite chain using only finite products.

## A time matrix written only in spins

For the spin equation with coefficient \(\kappa\), set

\[
d_n=1+\boldsymbol n_{n-1}\cdot\boldsymbol n_n,
\qquad
\boxed{
V_n(\lambda)=-i\kappa
\left[
s^2\frac{S_{n-1}+S_n}{d_n}
+\frac{sc}{2}\frac{[S_{n-1},S_n]}{d_n}
\right].
}
\tag{14}
\]

Then the local spin equation is exactly equivalent to

\[
\boxed{\partial_\tau D_n=V_{n+1}D_n-D_nV_n.}
\tag{15}
\]

For completeness, write \(S=S_n\), \(M=S_{n-1}\), and \(u=\boldsymbol n_n\cdot\boldsymbol n_{n-1}\). The Pauli identities give

\[
\frac{(M+S)S}{1+u}=I+\frac{[M,S]}{2(1+u)},
\qquad
\frac{[M,S]S}{1+u}
=2\left[\frac{M+S}{1+u}-S\right].
\]

Their reversed-order versions have the opposite commutator signs. Substituting (14) in the right side of (15), the vector-sum terms cancel. Using \(c^2-s^2=1\), the result is

\[
-\frac{i\kappa s}{2}
\left[S_n,
\frac{S_{n+1}}{d_{n+1}}+\frac{S_{n-1}}{d_n}\right]
=s\partial_\tau S_n,
\]

which proves (15) with the stated sign and time scale. The matrix (14) is anti-Hermitian on the unit circle and vanishes at \(\lambda=1\).

For a finite interval, (15) telescopes to a boundary-flux evolution of its transfer product. Its trace is not generally conserved with open endpoints. On a periodic spin configuration, the monodromy instead evolves by a commutator and its eigenvalues are conserved.

Under independent uniform spins, \(d_n\) is uniform on \([0,2]\). Since both \(|\boldsymbol n_{n-1}+\boldsymbol n_n|\) and \(|\boldsymbol n_{n-1}\times\boldsymbol n_n|\) are \(O(\sqrt{d_n})\) near an antipodal pair, \(V_n\) has every moment of order below two. Thus its local time integrability follows under a stationary flow by Fubini. This observation does not itself construct that flow or justify a new infinite-volume uniqueness theorem.

## Independent spins from the endpoint coefficient law

The density \(\mu_0\) is the pullback of uniform sphere measure by (9). If the coefficients \(\alpha_n\) are independent with this law, conditional on the preceding frame the new vector \(\boldsymbol n_{n+1}\) is uniform on the sphere. It is consequently independent of all preceding spins. An independent Haar initial frame makes the spin sequence stationary; fixing the initial frame changes only the initial spin and does not affect the asymptotic exponent.

Conversely, starting with independent uniform spins and a parallel frame produces independent \(\mu_0\) coefficients. This follows successively from the conditional uniform law in each rotated frame. A common initial frame phase changes the coefficient phases and leaves their product law invariant.

## Exact logarithmic growth

Fix \(\lambda\ne0\), and apply the product of the independent \(D_n\) to any deterministic nonzero vector \(v\). Normalize its direction after every multiplication. The current direction is determined by the preceding spins, while the next spin is independent and uniform.

For any unit vector \(w\),

\[
\|D_nw\|^2
=\langle w,|\lambda|^{2S_n}w\rangle
=\cosh(2r)+U_n\sinh(2r),
\tag{16}
\]

where \(U_n=\langle w,S_nw\rangle\) is uniform on \([-1,1]\), conditionally on the past. The conditional law is constant, so the successive variables \(U_n\), and hence the logarithmic increments, are independent. This argument is valid for every complex phase of \(\lambda\); that phase rotates the updated direction but does not change (16).

Each increment has absolute value at most \(|r|\). Its mean is

\[
\begin{aligned}
\mathbb E\log\|D_nw\|
&=\frac14\int_{-1}^1
\log[\cosh(2r)+u\sinh(2r)]\,du\\
&=r\coth(2r)-\frac12.
\end{aligned}
\tag{17}
\]

More generally, for one increment \(X_r=\log\|D_nw\|\), direct integration gives

\[
\log\mathbb E e^{pX_r}
=\log\left[\frac{2\sinh((p+2)r)}{(p+2)\sinh(2r)}\right],
\qquad
\operatorname{Var}X_r=\frac14-r^2\operatorname{csch}^2(2r).
\tag{17a}
\]

The formulas use continuous extensions at \(p=-2\) and \(r=0\). They hold for every real \(p\), since \(|X_r|\leq|r|\). Independence makes the logarithmic moment generating function of growth along a fixed vector exactly additive in the number of spin factors. These fixed-vector moments, especially at negative \(p\), must not be substituted for operator-norm moments.

The strong law therefore gives the same exponent for each fixed initial vector. Apply it to two fixed orthonormal basis vectors and use

\[
\max_j\|Pv_j\|\leq\|P\|
\leq\left(\sum_j\|Pv_j\|^2\right)^{1/2}
\]

to obtain the operator-norm exponent. Equations (12)–(13) prove (1) for the normalized focusing AL product. Its second singular exponent is \(-\gamma\), since every factor has determinant one. The conclusions hold almost surely for each fixed \(\lambda\); they do not assert a single exceptional set uniform over an uncountable spectral family.

The unnormalized product adds \(\sum\log\rho_n\). Under \(\mu_0\), \(X=|\alpha|^2\) has density \((1+X)^{-2}\), so

\[
\mathbb E\log\rho
=\frac12\int_0^\infty\frac{\log(1+x)}{(1+x)^2}\,dx
=\frac12.
\]

Hence its two exponents are

\[
\boxed{\gamma_+(L)=r\coth(2r),
\qquad \gamma_-(L)=1-r\coth(2r).}
\tag{18}
\]

On the unit circle the normalized product is exactly unitary, while the unnormalized product has both exponents equal to \(1/2\). The two normalizations must therefore not be interchanged in spectral interpretations.

## Brownian normalization and scope

Near the unit circle,

\[
\gamma(r)=\frac23r^2+O(r^4).
\]

For independent unit spins, take
\(\lambda_h=\exp[-i\sqrt3h/(2z)]\), \(z=y+i\xi\), and \(N\sim T/h^2\). The normalized partial sum \(\sqrt3h\sum\boldsymbol n_n\) converges to standard three-dimensional Brownian motion. The bounded matrix increments in (11) therefore give the linear stochastic cocycle

\[
dM_z=-\frac{i}{2z}\boldsymbol\sigma\cdot dW\,M_z
-\frac{3}{8z^2}M_z\,du.
\]

The factor \(\sqrt3\) compensates the covariance \(\mathbb E[n^\alpha n^\beta]=\delta_{\alpha\beta}/3\). The discrete exponent obeys

\[
N\gamma(\lambda_h)\longrightarrow
\frac{T\xi^2}{2|z|^4},
\]

matching the [stochastic spin Lax](stochastic-spin-lax.md) exponent. This is a spatial weak-step limit and normalization check. It does not transfer physical-time dynamics, identify an infinite-volume scattering measure, or determine a KPZ two-point profile.
