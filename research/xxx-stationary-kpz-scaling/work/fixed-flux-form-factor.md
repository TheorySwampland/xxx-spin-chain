# A determinant source after fixed-flux curvature

Date: 2026-11-01. Status: exact finite-volume determinant reduction and aggregate normalization, not independently reviewed. No numerical computation was performed.

The counting-field curvature of the fixed-flux source can be evaluated with ordinary longitudinal form factors. On a regular Bethe chart, each off-diagonal form factor is one rational determinant with one column replaced. No derivatives of the Bethe roots or of their normalization are needed. The complete infinite-temperature sum of its positive weight is also fixed exactly at every nonzero lattice momentum.

The determinant is an evaluation tool for the positive pair sum in [the fixed-flux curvature note](fixed-flux-curvature.md). It does not estimate how that weight is distributed in energy. Singular root charts are handled only by finite-volume projector continuation; no uniform thermodynamic continuation or Fredholm limit is asserted.

## Rational scalar product at a fixed base flux

Keep the ring length $m$ and the nonzero flux $\phi$ of [the complete spectral source](fixed-flux-source.md) fixed. Write the untwisted monodromy as $T(u)$ and use

\[
T_0(u)=\operatorname{diag}(1,\kappa_0)T(u),
\qquad \kappa_0=e^{-2i\phi},
\qquad T_\kappa(u)=A(u)+\kappa D_0(u).
\tag{1}
\]

The physical transfer is $e^{i\phi}T_1(u)$. For a physical increment $\eta$, the relative parameter is $\kappa=e^{-2i\eta}$, with an additional scalar $e^{i\eta}$. That scalar has no off-diagonal source derivative. In the homogeneous chain set

\[
a(u)=(u+i)^m,\qquad d_0(u)=\kappa_0u^m,
\qquad t(u,v)=\frac{i}{(u-v)(u-v+i)}.
\tag{2}
\]

For an $N$-root set $\boldsymbol\lambda$, define

\[
\tau_\kappa(u\mid\boldsymbol\lambda)
=a(u)\prod_{a=1}^N\frac{\lambda_a-u+i}{\lambda_a-u}
+\kappa d_0(u)\prod_{a=1}^N\frac{\lambda_a-u-i}{\lambda_a-u},
\]

\[
Y_\kappa(u\mid\boldsymbol\lambda)
=a(u)\prod_a(\lambda_a-u+i)
+\kappa d_0(u)\prod_a(\lambda_a-u-i).
\tag{3}
\]

An admissible, distinct-root on-shell set obeys $Y_\kappa(\lambda_j\mid\boldsymbol\lambda)=0$. The auxiliary scalar in the physical transfer cancels from all eigenvalue ratios below.

Let $R_{\boldsymbol\lambda}$ and $L_{\boldsymbol\lambda}$ be the algebraic right and left Bethe vectors formed from the off-diagonal entries of $T_0$. Let $\boldsymbol\mu(\kappa)$ be on shell for $T_\kappa$, while $\boldsymbol\lambda$ is fixed and on shell for $T_1$. Introduce the matrix with rows indexed by the fixed roots and columns by the moving roots,

\[
\begin{aligned}
\Omega_{jk}(\kappa)
={}&a(\lambda_j)t(\mu_k,\lambda_j)
       \prod_a(\mu_a-\lambda_j+i)\\
&-\kappa d_0(\lambda_j)t(\lambda_j,\mu_k)
       \prod_a(\mu_a-\lambda_j-i).
\end{aligned}
\tag{4}
\]

On a regular chart the scalar product is

\[
\boxed{
L_{\boldsymbol\mu(\kappa)}R_{\boldsymbol\lambda}
=p(\boldsymbol\mu(\kappa),\boldsymbol\lambda)
  \det\Omega(\kappa),
\quad
p(\boldsymbol\mu,\boldsymbol\lambda)
=\frac{\prod_a d_0(\mu_a)}
{\prod_{a>b}(\mu_a-\mu_b)(\lambda_b-\lambda_a)}.
}
\tag{5}
\]

This is the rational limit of the twisted scalar-product identity in [Kitanine–Maillet–Slavnov–Terras, Proposition 3.1 and equations (3.10)–(3.14)](https://arxiv.org/pdf/hep-th/0406190). The matrix in (4) is transposed relative to their scalar-product convention. Multiplying the lower row of the monodromy by $\kappa_0$ replaces $d$ by $d_0$ and multiplies every algebraic left vector in this sector by the same scalar; normalized projector matrix elements are unchanged.

The regular-chart qualification requires nonzero Bethe vectors and norms, distinct roots, and absence of the displayed denominator singularities. It is not an assertion that every eigenstate at homogeneous fixed flux has such roots.

## One column contains the entire source derivative

Suppose the two base root sets are different. Define

\[
v_k(\kappa)=
\frac{\prod_a(\mu_k(\kappa)-\lambda_a)}
{\prod_{a\ne k}(\mu_k(\kappa)-\mu_a(\kappa))},
\qquad
w_j=a(\lambda_j)\prod_a(\lambda_a-\lambda_j+i).
\tag{6}
\]

The following identity is exact:

\[
\boxed{\Omega(\kappa)v(\kappa)=(1-\kappa)w.}
\tag{7}
\]

Here is a direct rational verification. Put $Q_\lambda(u)=\prod_a(u-\lambda_a)$ and $Q_\mu(u)=\prod_a(u-\mu_a)$. Their partial-fraction identity is

\[
\frac{Q_\lambda(u)}{Q_\mu(u)}
=1+\sum_k\frac{v_k}{u-\mu_k}.
\]

At $u=\lambda_j$, the ratio on the left is zero. Taking its differences between $\lambda_j$ and $\lambda_j\mp i$ evaluates the two sums containing $t$ in (4). Their sum is

\[
a(\lambda_j)\prod_a(\lambda_a-\lambda_j+i)
+\kappa d_0(\lambda_j)\prod_a(\lambda_a-\lambda_j-i)
=Y_\kappa(\lambda_j\mid\boldsymbol\lambda).
\]

The base Bethe equation $Y_1=0$ gives (7). This calculation uses no derivative of the moving roots.

Choose an index $\ell$ with $v_\ell(1)\ne0$. Such an index exists for two different regular sets. Let $\Omega^{[\ell\leftarrow w]}$ denote the matrix obtained by replacing column $\ell$ with $w$. Replacing that column instead with $\Omega v/v_\ell$ leaves the determinant unchanged, so

\[
\det\Omega(\kappa)
=\frac{1-\kappa}{v_\ell(\kappa)}
\det\Omega(\kappa)^{[\ell\leftarrow w]}.
\]

Consequently, with $\boldsymbol\mu=\boldsymbol\mu(1)$,

\[
\boxed{
D_{\mu\lambda}:=
\left.\frac{d}{d\kappa}
 L_{\boldsymbol\mu(\kappa)}R_{\boldsymbol\lambda}
\right|_{\kappa=1}
=-\frac{p(\boldsymbol\mu,\boldsymbol\lambda)}{v_\ell(1)}
\det\Omega(1)^{[\ell\leftarrow w]}.
}
\tag{8}
\]

All derivatives of $p$, $v$, and the other columns multiply $1-\kappa$ and disappear. The same holds for the derivative of any scalar normalization of the moving eigenvector, since its base overlap with the different state is zero. The column cancellation is the rational version of [the same paper's Appendix B, equations (B.7)–(B.10)](https://arxiv.org/pdf/hep-th/0406190); (7) proves the cancellation in the present flux convention.

## The regular-point Ward factor

Let $a_\lambda,a_\mu$ be the eigenvalues of the physical twisted shift $A_\phi$ and set

\[
r=\frac{a_\mu}{a_\lambda}
=\frac{\tau_1(0\mid\boldsymbol\mu)}
{\tau_1(0\mid\boldsymbol\lambda)}.
\tag{9}
\]

The relative regular-point operator obeys

\[
U_\kappa=
\left[I+(\kappa-1)\frac{I-\sigma_1^z}{2}\right]A_\phi.
\]

Differentiate its left-eigenvector equation at $\kappa=1$ and pair with the different right eigenvector. The eigenvalue derivative multiplies the zero base overlap. This gives

\[
\boxed{
L_\mu\sigma_j^zR_\lambda
=2r^{j-1}(1-r)D_{\mu\lambda},
\qquad
L_\mu Q_{[1,n]}R_\lambda
=2(1-r^n)D_{\mu\lambda}.
}
\tag{10}
\]

The second equality follows by summing the first. These are polynomial Ward factors; no division by $1-r$ is made in (10). A shifted interval contributes only a unit-modulus power of $r$.

The same-charge ratios satisfy $r^m=1$. If $r=1$ and the two joint eigenstates differ, the local spin form factor vanishes: twisted translation makes it independent of $j$, while its sum is the off-diagonal matrix element of $Q_{\rm tot}$. The diagonal form factor is $q/m$ in charge sector $Q_{\rm tot}=q$. Thus neither equal-energy degeneracy nor equal regular-point eigenvalue requires dividing a zero numerator by a zero gap.

Put $\mathcal N_\lambda=L_\lambda R_\lambda$. On the complete orthogonal physical spectrum, the normalized transition weight is

\[
\begin{aligned}
W_{\mu\lambda}
&:=\operatorname{Tr}(P_\mu\sigma_1^zP_\lambda\sigma_1^z)\\
&=4|1-r|^2\,
\frac{D_{\mu\lambda}D_{\lambda\mu}}
{\mathcal N_\mu\mathcal N_\lambda}
\geq0,\qquad r\ne1.
\end{aligned}
\tag{11}
\]

The algebraic left vectors need not individually be the Hermitian adjoints of the right vectors. Equation (11) uses their invariant projector ratios, rather than taking an unjustified absolute square of an unnormalized algebraic determinant. Equivalently, normalize analytic eigenvector branches physically along the unitary-twist curve; the last ratio is then the squared modulus of their off-diagonal $\kappa$-overlap derivative.

## Exact aggregate normalization at every momentum

This normalization requires no Bethe-root chart. Let $P_\alpha$ be the complete joint projectors and write $r_{\gamma\alpha}=a_\gamma/a_\alpha$. Since $\sigma_1^z$ preserves charge, a nonzero weight has $r_{\gamma\alpha}=e^{ik}$ for some $k\in(2\pi/m)\mathbb Z$. Define

\[
\nu_m(k)=2^{-m}
\sum_{\alpha,\gamma:\ r_{\gamma\alpha}=e^{ik}}
\operatorname{Tr}(P_\gamma\sigma_1^zP_\alpha\sigma_1^z).
\tag{12}
\]

The discrete Fourier transform of these nonnegative weights is the static covariance

\[
\sum_k e^{ikj}\nu_m(k)
=\tau_m(\sigma_{j+1}^z\sigma_1^z)
=\mathbf1_{j=0\ {\rm mod}\ m}.
\]

Therefore

\[
\boxed{\nu_m(k)=\frac1m\quad\text{at every lattice momentum}.}
\tag{13}
\]

At $k=0$ this is exactly the diagonal charge contribution: $2^{-m}\sum_\alpha(q_\alpha/m)^2=1/m$. At every $k\ne0$, equations (8), (11), and (13) give the positive determinant sum rule

\[
\boxed{
2^{-m}\sum_{r_{\gamma\alpha}=e^{ik}}
\frac{D_{\gamma\alpha}D_{\alpha\gamma}}
{\mathcal N_\gamma\mathcal N_\alpha}
=\frac1{4m|1-e^{ik}|^2}.
}
\tag{14}
\]

This evaluates the complete thermal sum of the overlap-derivative weight at fixed momentum, while retaining all magnetization sectors. Summing (14) over nonzero $k$ gives $(m^2-1)/(48m)$, using $\sum_{j=1}^{m-1}\csc^2(\pi j/m)=(m^2-1)/3$. Its growth is the explicit long-wave singularity of the derivative metric, not an absolute-sum divergence of the physical spin source. Multiplication by the Ward factor in (11) cancels it exactly.

Likewise, for $0\leq n\leq m$,

\[
\boxed{
2^{-m}\sum_{\alpha,\gamma:\ r_{\gamma\alpha}\ne1}
4|1-r_{\gamma\alpha}^{\,n}|^2
\frac{D_{\gamma\alpha}D_{\alpha\gamma}}
{\mathcal N_\gamma\mathcal N_\alpha}
=n-\frac{n^2}{m}.
}
\tag{15}
\]

This follows either from discrete Parseval for $\sum_{j=0}^{n-1}e^{ikj}$ or directly by subtracting the conserved charge projection from the interval-spin norm. The energy-dependent positive factor needed for the curvature or Laplace transform is additional data; (14) does not determine it.

## Singular charts and the master-equation boundary

For singular homogeneous roots, the determinant is used through its normalized projector matrix element. One may first introduce generic distinct inhomogeneities, use the corresponding regular scalar-product and local inverse-problem formulas, and then return to the homogeneous point. On a fixed finite-dimensional space, the isolated rank-one joint projectors at the final flux have continuous local continuations obtained from a separating transfer-algebra element. The complete finite sum and the physical matrix elements therefore have unambiguous limits. Individual bare factors in (8), or their absolute values before normalization, need not have such limits. The completeness input remains the projector theorem in [the fixed-flux source](fixed-flux-source.md), rather than an assumption that ordinary ratio-form roots stay regular.

The dynamical master equation in [Kitanine–Maillet–Slavnov–Terras, equations (3.2), (3.8), and (5.1)](https://arxiv.org/pdf/hep-th/0407108) resums one intermediate twisted spectrum into a multiple contour integral. Its operator contains $T_\kappa^n e^{itH_\kappa}T^{-n}e^{-itH}$; it is not the fixed-$H$ interval echo. Its finite eigenstate identity applies to admissible reference states, while its displayed thermodynamic formula uses a ground-state density. Consequently neither that thermal replacement nor a direct identification of the two generating operators is justified here.

The controlled step is narrower: curvature leaves a positive pair source, its regular-chart weight is the explicit no-root-velocity determinant (8)–(11), and its complete momentum marginal is exactly (13)–(15). A thermodynamic estimate must still control the conditional energy distribution of that positive source on the required shrinking momentum and frequency scales.

The [canonical regulator](fixed-flux-canonical-regulator.md) permits this determinant target to be restricted to a single half-filled trace on growing even rings with $m(t)/t\to\infty$. It also specifies one such box sequence for the scaled Laplace target. This is a controlled ensemble reduction for that regulator, not a claim that a fixed finite-ring magnetization sector can replace the thermodynamic trace in arbitrary orders of limits.
