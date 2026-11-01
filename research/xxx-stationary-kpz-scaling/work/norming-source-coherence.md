# A divergent coherent norming-source Gram

Date: 2026-11-01. Status: analytic finite-volume lower bound and thermodynamic obstruction, not independently reviewed. No numerical computation was performed.

The direct-sum source weight evaluated in [the thermodynamic norming-source calculation](thermodynamic-norming-source.md) does not admit the proposed uniform cross-pole bound for a smooth spectral band. For every fixed nonzero smooth compactly supported filter, the squared norm of the coherent physical-space sum grows at least as the square root of the ring length. Its direct-sum mass stays finite. The obstruction follows by projecting onto an initial spin segment; the projected sum is an explicit transported-axis integral.

This rules out one trial construction for the spin resolvent. It is not an obstruction to a differently normalized or projected spectral source, a nonzero-momentum construction, or the KPZ conjecture.

## Source and statement

Use the real poles and positive rank-one matrices of [the Potapov ensemble](potapov-spin-ensemble.md):

\[
R_a=\frac{w_a}{2}(I+\boldsymbol m_a\cdot\boldsymbol\sigma),
\qquad
\alpha_a=1-\frac{2(1+\lambda_a^2)}{Lw_a}.
\tag{1}
\]

For a fixed complex \(f\in C_c^\infty(\mathbb R)\), define the coherent vector and its axial component by

\[
\boldsymbol F_{L,f}=\sum_{a=1}^{L}f(\lambda_a)\alpha_a\boldsymbol m_a,
\qquad F_{L,f}=\boldsymbol F_{L,f}^z.
\tag{2}
\]

The thermodynamic source law gives

\[
\sum_a\|f(\lambda_a)\alpha_am_a^z\|_2^2
\longrightarrow
M_f:=\frac1{9\pi}\int_{\mathbb R}\frac{|f(\lambda)|^2}{1+\lambda^2}\,d\lambda.
\tag{3}
\]

The coherent sum instead obeys

\[
\boxed{
\liminf_{L\to\infty}L^{-1/2}\|F_{L,f}\|_2^2
\geq\frac{M_f}{\sqrt{3\pi}}.
}
\tag{4}
\]

In particular, no constant independent of \(L\) can bound the left side of

\[
\left\|\sum_a f(\lambda_a)\alpha_am_a^z\right\|_2^2
\leq C\sum_a\|f(\lambda_a)\alpha_am_a^z\|_2^2
\tag{5}
\]

for any fixed nonzero such filter. Equation (4) is a lower bound; an exact leading asymptotic for the coherent norm is not asserted.

## Conditional transported-axis source

Put

\[
\theta(\lambda)=\pi-2\arctan\lambda,
\qquad
C_\theta(n)=\cos(\theta/2)I-i\sin(\theta/2)n\cdot\sigma,
\]

\[
U_j=C_\theta(n_{j-1})\cdots C_\theta(n_0),
\qquad
X_j\cdot\sigma=U_j^\dagger(n_j\cdot\sigma)U_j,
\qquad
Y_N=\sum_{j=0}^{N-1}X_j.
\tag{6}
\]

At each deterministic \(\lambda\), the transported axes are iid uniform sphere variables. The product also has the ordered representation

\[
U_L=C_\theta(X_0)\cdots C_\theta(X_{L-1}).
\tag{7}
\]

Let \(\mathcal A_N=\sigma(n_0,\ldots,n_{N-1})\). Conditional on \(\mathcal A_N\), the axes \(X_N,\ldots,X_{L-1}\) remain iid uniform at each deterministic parameter. Their product is the independent right suffix in (7).

Fix a compact parameter set \(K\). The compact-group moment-density estimate proved in the thermodynamic source note applies to a suffix of length \(M=L-N\). If \(V=C_\theta(X_N)\cdots C_\theta(X_{L-1})\) and \(Y^{\rm tail}=\sum_{j=N}^{L-1}X_j\), then its zeroth, first and second moment measures have Haar densities, uniformly on \(K\),

\[
\begin{aligned}
\frac{\mathbb P(V\in dg)}{dg}&=1+O_K(M^3\rho_K^M),\\
\frac{\mathbb E[Y^{{\rm tail},\alpha}\mathbf1_{V\in dg}]}{dg}
&=O_K(M^3\rho_K^M),\\
\frac{\mathbb E[Y^{{\rm tail},\alpha}Y^{{\rm tail},\beta}
\mathbf1_{V\in dg}]}{dg}
&=\frac M3\delta_{\alpha\beta}+O_K(M^3\rho_K^M),
\end{aligned}
\tag{8}
\]

for some \(\rho_K<1\), after increasing constants and \(\rho_K\) if needed. Left multiplication by the fixed prefix in (7) preserves Haar measure and these uniform bounds. In (8), powers multiplying the exponential are immaterial; the estimate is used only when \(M\) is a fixed positive fraction of \(L\).

The resulting conditional-source formula is

\[
\boxed{
\mathbb E[\boldsymbol F_{L,f}\mid\mathcal A_N]
=\int\frac{f(\lambda)}{3\pi(1+\lambda^2)}
\big[1-\cos(L\theta(\lambda))\big]Y_N(\lambda)\,d\lambda
 +\mathcal E_{L,N},
}
\tag{9}
\]

where, for \(\operatorname{supp}f\subset K\),

\[
\|\mathcal E_{L,N}\|_\infty
\leq C_f L^5\rho_K^{L-N}.
\tag{10}
\]

The particular polynomial in (10) is a conservative bound.

## Derivation of the conditional formula

At deterministic \(\lambda\), let \(r\) be the unit Bloch vector of an eigenline of
\(F_L(z_\lambda)=e^{iL\theta/2}U_L\), and let \(\varphi_r\) be that eigenphase. The spectral derivative and the pole residue give

\[
\varphi_r'=-\frac{L-r\cdot Y_L}{1+\lambda^2},
\qquad
\alpha_a=\frac{\boldsymbol m_a\cdot Y_L(\lambda_a)}L.
\tag{11}
\]

Consequently the eigenphase crossing formula, retaining its Jacobian, is the exact vector identity

\[
\boldsymbol F_{L,f}
=\int\frac{f(\lambda)}{1+\lambda^2}
\sum_{r}
\left[(r\cdot Y_L)r-\frac{(r\cdot Y_L)^2}{L}r\right]
\delta_{2\pi}(\varphi_r-\pi)\,d\lambda.
\tag{12}
\]

It can first be understood with a smoothed periodic delta and then obtained by the ordinary one-dimensional crossing change of variables. Almost surely the poles are simple. The density estimates in (8) justify taking the conditional expectation and removing the smoothing.

Write \(Y_L=Y_N+Y^{\rm tail}\). Equation (8) leaves \((r\cdot Y_N)r\) as the leading first term. In the second term it leaves

\[
\frac1L\left[(r\cdot Y_N)^2+\frac M3\right]r.
\tag{13}
\]

For Haar \(U_L\), an eigenaxis has uniform direction. Its first and third spherical moments vanish, so (13) integrates to zero. The spherical second moment in the first term gives \(Y_N/3\). Finally, the two eigenphases of a Haar \(\mathrm{SU}(2)\) matrix, shifted by \(L\theta/2\), have combined crossing density

\[
\sum_r\int\delta_{2\pi}(\varphi_r-\pi)\,dg
=\frac{1-\cos(L\theta)}{\pi}.
\tag{14}
\]

Equations (12)–(14) prove (9). The factor \(1-\cos(L\theta)\) retains the determinant phase; it has not been replaced by a pointwise spectral-density limit.

## Removing the determinant oscillation with a long prefix

For every physical spin configuration, each component of \(Y_N\), as a function of \(\theta\), is a trigonometric polynomial of degree at most \(N-1\). Indeed the adjoint action of each factor \(C_\theta(n_j)\) is a rotation with entries of degree one, and the transported axis at site \(j\) contains \(j\) such rotations. Also \(|Y_N|\leq N\), so each of its Fourier coefficients has absolute value at most \(N\).

Under \(\lambda=\cot(\theta/2)\), the smooth compact support of \(f\) makes
\(f(\cot(\theta/2))\) smooth and zero near \(0\) and \(2\pi\). The oscillatory term in (9) is therefore a sum of at most \(2N-1\) Fourier coefficients of this fixed smooth function, at frequencies whose absolute value is at least \(L-N+1\). For each integer \(r\geq1\),

\[
\left\|
\int\frac{f(\lambda)}{3\pi(1+\lambda^2)}
\cos(L\theta(\lambda))Y_N(\lambda)\,d\lambda
\right\|_\infty
\leq C_{f,r}N^2(L-N+1)^{-r}.
\tag{15}
\]

Fix \(0<\eta<1\) and take \(N=\lfloor(1-\eta)L\rfloor\). Equations (9), (10), and (15) give

\[
\mathbb E[F_{L,f}\mid\mathcal A_N]
=Z_N(h)+o(1)\quad\text{in }L^\infty,
\qquad
Z_N(h)=\int h(\lambda)Y_N^z(\lambda)\,d\lambda,
\qquad
h(\lambda)=\frac{f(\lambda)}{3\pi(1+\lambda^2)}.
\tag{16}
\]

The error can be made smaller than every inverse power of \(L\). This also justifies using a prefix proportional to the ring length, rather than taking a fixed-prefix limit only.

## Coherence lower bound

The exact deterministic-parameter covariance from the thermodynamic source note is

\[
\mathbb E[Y_N^z(\lambda)Y_N^z(\mu)]
=\frac13\sum_{j=0}^{N-1}\rho(\lambda,\mu)^j,
\qquad
\rho(\lambda,\mu)=\frac{1+2\cos[\theta(\lambda)-\theta(\mu)]}{3}.
\tag{17}
\]

Its diagonal Gaussian asymptotic gives

\[
N^{-1/2}\|Z_N(h)\|_2^2
\longrightarrow
\sqrt{\frac\pi3}\int(1+\lambda^2)|h(\lambda)|^2\,d\lambda
=\frac{M_f}{\sqrt{3\pi}}.
\tag{18}
\]

Conditional expectation is an orthogonal projection. Thus (16)–(18) imply

\[
\liminf_{L\to\infty}L^{-1/2}\|F_{L,f}\|_2^2
\geq\sqrt{1-\eta}\,\frac{M_f}{\sqrt{3\pi}}.
\tag{19}
\]

Since this holds for every fixed \(\eta>0\), letting \(\eta\downarrow0\) proves (4).

The spin overlap itself remains finite. The one-pole conditional projection identity gives

\[
\langle n_0^z,F_{L,f}\rangle
=\frac13\mathbb E\sum_a f(\lambda_a)\alpha_a^2
\longrightarrow
\frac1{9\pi}\int\frac{f(\lambda)}{1+\lambda^2}\,d\lambda.
\tag{20}
\]

For any fixed filter with nonzero limiting contact, the elementary variational ratio \(|\langle n_0^z,F_{L,f}\rangle|^2/\|F_{L,f}\|_2^2\) therefore tends to zero at least as fast as \(L^{-1/2}\). A slow direct-sum temporal measure alone cannot remedy this static loss in the unmodified coherent trial.

The same conclusion holds after optimizing any fixed finite collection of smooth filters. If \(\mathcal V_L=\operatorname{span}\{F_{L,f_1},\ldots,F_{L,f_d}\}\) with \(f_1,\ldots,f_d\) fixed, then

\[
\boxed{\|P_{\mathcal V_L}n_0^z\|_2^2=O(L^{-1/2}).}
\tag{20a}
\]

To see this, discard linear dependencies among the filters. Polarizing (18) shows that the conditional Gram matrix divided by \(\sqrt L\) converges to a positive-definite multiple of \(\int\overline{f_i}f_j/(1+\lambda^2)\,d\lambda\). The full Gram matrix dominates it in positive-matrix order. Its smallest eigenvalue is therefore at least \(c\sqrt L\), whereas all contacts in (20) remain bounded. The usual inverse-Gram formula for orthogonal projection gives (20a). No assertion about an increasing number of filters is contained in this argument.

## Remaining route

The obstruction concerns the sum in (2), at a fixed cut and with a fixed smooth spectral filter. It does not analyze all filters depending on \(L\), the inverse of the complete random-pole Gram operator, or a source orthogonalized against the transported-axis sector. A physical momentum projection also couples different cuts and requires a separate estimate.

The next useful spectral construction must account for this coherent transported-axis component before using the positive one-pole temporal estimates. The exact cut transport is

\[
R_{a,j+1}=D_j(i\lambda_a)R_{a,j}D_j(i\lambda_a)^\dagger,
\qquad
D_j(i\lambda)=P_j+\frac{i\lambda-1}{i\lambda+1}Q_j.
\tag{21}
\]

It follows by moving the rightmost factor of the cut monodromy to the left. The matrix \(D_j(i\lambda)\) is unitary. This retains the spatial phase needed by a future nonzero-momentum trial, but gives no current or spin-resolvent estimate by itself.

A subsequent construction replaces the conserved spatially averaged amplitude $\alpha_a$ by the local density $a_{a,j}=n_j\cdot m_{a,j}$. The [norming-frame theorem](norming-frame-reconstruction.md) proves that its bounded spectral average reconstructs the physical spin strongly. The [local-density current law](norming-density-current.md) retains the extra continuity current and torque introduced by this replacement. Thus the obstruction above remains valid for the original source, while a different source now repairs its static contact loss; the new source's long-time covariance is still unknown.
