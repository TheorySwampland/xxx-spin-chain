# Linear reconstruction from zero-rapidity carriers

Date: 2026-10-29. Status: analytic covariance bounds and a uniform-in-physical-time Hilbert-space reduction; not independently reviewed. No numerical calculation is used. No physical-time scaling limit for the carriers is assumed.

## Result

The physical spin fluctuation packet can be approximated arbitrarily accurately by an average of finitely many zero-rapidity boundary carriers at geometrically separated auxiliary scales. The error is controlled in tracial \(L^2\), so Hamiltonian unitarity preserves it at every physical time, including times of order \(\delta^{-3}\).

Fix \(\eta>0\), take \(n\) labels

\[
\xi_i=\eta2^{-i},\qquad y_i=0,
\qquad i=0,\ldots,n-1,
\]

and choose allowed auxiliary spins with \(\delta a_i\to\xi_i\). Put \(c_i=a_i^2-1/4\), and define the exactly normalized microscopic carrier

\[
q_{i,x}^{(\delta)}=\frac{3B_{a_i,0;x}^z}{2c_i}.
\]

Use the spatial orientation \(u=-\delta^2x\) of [the joint boundary law](joint-boundary-spin-law.md), and set

\[
X_\delta(f)=\delta\sum_x f(-\delta^2x)\sigma_x^z,
\qquad
Y_{\delta,n,\eta}(f)=\delta\sum_x f(-\delta^2x)
\frac1n\sum_{i=0}^{n-1}q_{i,x}^{(\delta)}.
\]

For every Schwartz function \(f\),

\[
\boxed{
\limsup_{\delta\downarrow0}
\|X_\delta(f)-Y_{\delta,n,\eta}(f)\|_2^2
\leq
\mathcal E_{n,\eta}(f)
:=\frac{31}{30n}\|f\|_2^2
+\frac{32\eta^4}{9n^2}\|f'\|_2^2.
}
\tag{1}
\]

Reflection of \(f\) gives the identical assertion with \(f(\delta^2x)\). The physical target is reflection even, so this orientation choice changes no conjecture.

In particular, fixed \(\eta\) suffices as \(n\to\infty\). The order of limits matters: every finite label family is fixed before \(\delta\to0\), so all its microscopic auxiliary spins diverge. No estimate uniform in a growing label family at fixed \(\delta\) is assumed.

## Continuum carrier and common input

At zero rapidity, the stationary joint spatial law is

\[
d\boldsymbol N_i
=\xi_i^{-1}(I-N_iN_i^{\mathsf T})\,d\boldsymbol W
-\xi_i^{-2}\boldsymbol N_i\,du,
\]

with the same three-component Brownian motion for every label. Write \(D_i=\xi_i^2\), and define the single-component carrier field

\[
A_i(u)=\frac{3N_i^z(u)}{2\xi_i}.
\]

Let \(W\) in covariance formulas denote the white-noise derivative of the common Brownian component, with spectral density one. Since
\(\mathbb E(I-N_iN_i^{\mathsf T})=2I/3\) and the conditional mean of \(N_i\) decays as \(e^{-(u-v)/D_i}\),

\[
\mathbb E[A_i(u)W(v)]
=\frac1{D_i}e^{-(u-v)/D_i}\mathbf1_{u\geq v}.
\]

Thus, with Fourier convention \(\widehat f(p)=\int e^{-ipu}f(u)\,du\), the cross spectrum is

\[
g_i(p)=\frac1{1+ipD_i}.
\tag{2}
\]

The joint angle law gives \(m_{ij}=\mathbb E(N_i\cdot N_j)\). The mixed spatial covariance then gives

\[
C_{ij}(p)=\frac{3m_{ij}}{4\xi_i\xi_j}
\left[\frac{D_i}{1+ipD_i}
+\frac{D_j}{1-ipD_j}\right].
\tag{3}
\]

For the residual fields \(A_i-W\), define

\[
E_{ij}(p)=C_{ij}(p)-g_i(p)-\overline{g_j(p)}+1,
\qquad
\overline E_n(p)=\frac1{n^2}\sum_{i,j}E_{ij}(p).
\tag{4}
\]

The last quantity is the nonnegative spectral density of \(n^{-1}\sum_iA_i-W\).

## Separation in auxiliary scale

For \(r=\min(\xi_i,\xi_j)/\max(\xi_i,\xi_j)\), the exact angle mean is

\[
m(r)=\frac{1+r^2}{2r}
-\frac{(1-r^2)^2}{4r^2}
\log\frac{1+r}{1-r},
\qquad m(1)=1.
\]

At zero spatial frequency,

\[
e(r):=E_{ij}(0)
=\frac34m(r)(r+r^{-1})-1.
\]

Expanding the logarithm gives

\[
m(r)=\frac{4r}{3}
-4\sum_{j\geq1}
\frac{r^{2j+1}}{(2j-1)(2j+1)(2j+3)},
\]

\[
e(r)=\frac45r^2
-\sum_{j\geq2}
\frac{12j\,r^{2j}}
{(2j-3)(2j-1)(2j+1)(2j+3)}.
\]

All coefficients in the last sum are positive and their sum is \(3/10\), since \(e(1)=1/2\). Therefore

\[
\boxed{\frac12r^2\leq e(r)\leq\frac45r^2\leq r^2.}
\tag{5}
\]

For the dyadic labels, \(r^2=4^{-|i-j|}\). Keeping the exact diagonal value \(1/2\),

\[
\overline E_n(0)
\leq\frac1{n^2}
\left[\frac n2+\frac85\sum_{h=1}^{n-1}(n-h)4^{-h}\right]
\leq\frac{31}{30n}.
\tag{6}
\]

This is the reduction of the shared carrier error under averaging. The carriers are not independent: their common component is precisely the input spin noise.

## Finite spatial frequency

The cancellation of the common input improves the finite-frequency estimate. Suppose \(D_i\geq D_j\), and set \(x=D_j/D_i=r^2\). If

\[
K_{ij}=\frac{3m_{ij}}{4\xi_i\xi_j},
\]

then \(K_{ij}(D_i+D_j)=1+e(r)\), and

\[
K_{ij}D_i-1=\frac{e-x}{1+x},\qquad
K_{ij}D_j-1=\frac{xe-1}{1+x}.
\]

Both are nonpositive by (5). Consequently

\[
\begin{aligned}
\operatorname{Re}E_{ij}(p)-e(r)
={}&\frac{x-e}{1+x}\frac{p^2D_i^2}{1+p^2D_i^2}\\
&+\frac{1-xe}{1+x}\frac{p^2D_j^2}{1+p^2D_j^2},
\end{aligned}
\]

and

\[
0\leq\operatorname{Re}E_{ij}(p)-e(r)
\leq2p^2D_iD_j.
\]

Imaginary parts cancel in the double average. Since \(\sum_iD_i\leq4\eta^2/3\),

\[
\boxed{
0\leq\overline E_n(p)
\leq\frac{31}{30n}+\frac{32p^2\eta^4}{9n^2}.
}
\tag{7}
\]

There is also an exact uniform bound. Define

\[
w_i=\frac1n-\frac{D_i}{n^2}\sum_jK_{ij}.
\]

Equation (5) implies \(0\leq D_iK_{ij}\leq1\), so \(w_i\geq0\). Direct summation gives

\[
\overline E_n(p)=1-2\sum_iw_i\operatorname{Re}g_i(p).
\]

Thus

\[
\overline E_n(0)\leq\overline E_n(p)\leq1.
\]

Parseval applied to (7) proves the continuum packet estimate

\[
\mathbb E\left|
\frac1n\sum_i\int f(u)A_i(u)\,du
-\int f(u)\,dW(u)
\right|^2
\leq\mathcal E_{n,\eta}(f).
\tag{8}
\]

In particular, the common physical noise is reconstructed linearly in \(L^2\) from the orientation family at decreasing positive auxiliary scales, with \(\eta\) fixed.

## Microscopic normalization and passage to packets

The estimate can be lifted using only exact second moments; higher joint moment convergence is not needed for this step. At zero rapidity, put

\[
r_i=1-a_i^{-2},\qquad c_i=a_i^2-\frac14.
\]

The one-gate boundary identity gives

\[
\boxed{
\tau\!\left(q_{i,x}^{(\delta)}\sigma_y^z\right)
=a_i^{-2}r_i^{y-x}\mathbf1_{y\geq x}.
}
\tag{9}
\]

In particular its sum over \(y-x\) is exactly one, not merely asymptotically one. This fixes the coefficient \(3/(2c_i)\).

Using spatial Fourier orientation \(u=-\delta^2x\), the exact lattice cross filter and carrier Gram are

\[
g_i^{(\delta)}(k)
=\frac1{a_i^2(1-r_i e^{-ik})},
\]

\[
C_{ij}^{(\delta)}(k)
=\frac{3\kappa_{a_i a_j}(0)}{4c_ic_j}
\left[\frac1{1-r_i e^{-ik}}
+\frac1{1-r_j e^{ik}}-1\right].
\tag{10}
\]

The mixed-spin kernel and its continuum limit are those established in [the joint boundary law](joint-boundary-spin-law.md). With \(k=\delta^2p\), equations (10) converge to (2)–(3) for each fixed finite label family.

There are uniform bounds adequate for dominated convergence:

\[
|g_i^{(\delta)}(k)|\leq1,
\]

\[
0\leq C_{ii}^{(\delta)}(k)
\leq C_{ii}^{(\delta)}(0)
=\frac{3(2a_i^2-1)}{4c_i}\leq\frac32.
\tag{11}
\]

Static spectral Cauchy–Schwarz bounds every cross entry by \(3/2\), and the averaged residual spectrum is bounded by
\((1+\sqrt{3/2})^2<5\). Poisson summation for the sampled Schwartz packet, followed by (10)–(11), therefore proves

\[
\lim_{\delta\downarrow0}
\|X_\delta(f)-Y_{\delta,n,\eta}(f)\|_2^2
=\int\frac{dp}{2\pi}|\widehat f(p)|^2\overline E_n(p).
\tag{12}
\]

Aliasing terms vanish by rapid Fourier decay and the uniform spectral bound. Equation (1) follows from (7). The same argument gives
\(\|X_\delta(f)\|_2\to\|f\|_2\) and
\(\limsup\|Y_{\delta,n,\eta}(f)\|_2\leq\sqrt{3/2}\|f\|_2\).

## Uniformity in physical time

Let \(U_tA=\alpha_t(A)\) in the tracial Hilbert space. It is unitary, so the approximation error is exactly preserved:

\[
\|U_tX_\delta(f)-U_tY_{\delta,n,\eta}(f)\|_2
=\|X_\delta(f)-Y_{\delta,n,\eta}(f)\|_2
\qquad(t\in\mathbb R).
\]

For any Schwartz \(f,g\), Cauchy–Schwarz gives

\[
\begin{aligned}
&\limsup_{\delta\downarrow0}\sup_{t\in\mathbb R}
\left|
\langle X_\delta(f),U_tX_\delta(g)\rangle
-\langle Y_{\delta,n,\eta}(f),U_tY_{\delta,n,\eta}(g)\rangle
\right|\\
&\qquad\leq
\sqrt{\mathcal E_{n,\eta}(f)}\,\|g\|_2
+\sqrt{\frac32}\,\|f\|_2\sqrt{\mathcal E_{n,\eta}(g)}.
\end{aligned}
\tag{13}
\]

The right side tends to zero as \(n\to\infty\) at fixed \(\eta\). The supremum includes arbitrary \(\delta\)-dependent physical times. In particular it includes the entire \(t=\delta^{-3}\tau\) window without any separate dynamical approximation estimate.

This is a covariance reduction, not an assertion that the carriers already have a known Hamiltonian-time limiting process. Their cross-label physical-time covariances remain necessary data.

## Boundary-matrix resolvent target

Let \(q_i^{(\delta)}(k)\) denote the translation-fiber vector of the normalized carrier in (9), using the same spatial orientation. Define its matrix resolvent at the microscopic Hamiltonian generator by

\[
\mathbf R_{ij}^{(\delta,n,\eta)}(k,\zeta)
=\left\langle q_i^{(\delta)}(k),
(\zeta-i\mathcal L(k))^{-1}q_j^{(\delta)}(k)\right\rangle,
\]

\[
\overline{\mathscr R}_{\delta,n,\eta}(p,z)
=\frac{\delta^3}{n^2}\sum_{i,j=0}^{n-1}
\mathbf R_{ij}^{(\delta,n,\eta)}(\delta^2p,\delta^3z).
\tag{14}
\]

At zero rapidity the carrier vectors have odd Pauli-weight parity. Hence this matrix at positive real \(\zeta\) is Hermitian positive, equal to its \(\zeta(\zeta^2+\mathcal L^2)^{-1}\) form. Its averaged diagonal expression is bounded by \(3/(2z)\). This is a matrix of the actual quantum dynamics, not the generator of the spatial diffusion.

For comparison, write the physical-spin resolvent as

\[
\mathscr R_\delta(p,z)=\delta^3R(\delta^2p,\delta^3z).
\]

Integrating (13) with weight \(e^{-z\tau}\), and using the uniform Fourier-alias bound, gives

\[
\begin{aligned}
&\limsup_{\delta\downarrow0}
\left|\int\frac{dp}{2\pi}
\overline{\widehat f(p)}\widehat g(p)
\left[\mathscr R_\delta(p,z)
-\overline{\mathscr R}_{\delta,n,\eta}(p,z)\right]\right|\\
&\quad\leq\frac1z
\left[
\sqrt{\mathcal E_{n,\eta}(f)}\,\|g\|_2
+\sqrt{\frac32}\,\|f\|_2\sqrt{\mathcal E_{n,\eta}(g)}
\right].
\end{aligned}
\tag{15}
\]

Consequently, for any fixed \(\eta>0\), the original conjecture is equivalent to the following boundary-matrix criterion. There must exist one constant \(\mathfrak a>0\) such that, for every Schwartz \(f\) and every \(z>0\),

\[
\boxed{
\lim_{n\to\infty}\limsup_{\delta\downarrow0}
\left|
\int\frac{dp}{2\pi}|\widehat f(p)|^2
\left[\overline{\mathscr R}_{\delta,n,\eta}(p,z)
-R_{\mathfrak a}^{\mathrm{KPZ}}(p,z)\right]
\right|=0,
}
\tag{16}
\]

\[
R_{\mathfrak a}^{\mathrm{KPZ}}(p,z)
=\int_0^\infty e^{-z\tau}
\widehat f_{\mathrm{KPZ}}(\mathfrak a p\tau^{2/3})\,d\tau.
\]

No limit of an individual matrix entry, or of the matrix at fixed \(n\), is required to state (16). The limsup formulation preserves exactly the error controlled in (15).

To justify equivalence, the forward implication follows from (15) and the physical averaged-resolvent criterion. Conversely, (16) and (15), followed by \(n\to\infty\), prove the physical limit against \(|\widehat f|^2\). Squares of Schwartz functions are dense among nonnegative \(L^1\) momentum tests, and polarization supplies complex tests. The uniform resolvent bounds extend the conclusion to the complete weak topology in the input.

## What the reconstruction changes

The bridge is now arbitrarily accurate and two-sided at the level of spin packets and their covariances. It no longer relies only on the earlier one-sided inequality from a single boundary spin. It also shows why keeping only one carrier or dropping cross-label matrix entries is insufficient: the shared input component resides throughout the matrix, and its reconstruction uses the separated label family.

What remains is dynamical. The spatial common-noise law determines the static error, while physical time still acts through the original Hamiltonian and the exact boundary time equations. Establishing (16), or showing a different limiting matrix average, would resolve the original profile question. Static reconstruction and unitarity alone do not evaluate that matrix average.
