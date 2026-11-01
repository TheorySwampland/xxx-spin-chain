# The positive harmonic content of the compensated source force

Date: 2026-11-01. Status: exact complementary-force calculation for the selected stationary Ishimori chain, not independently reviewed. No numerical computation was performed.

The compensated source in [the current-drift calculation](transported-current-drift.md) has an explicit part of its generator outside the entire translated source span. It lies in the fresh left spin's spherical harmonics of degree at least three. Each harmonic has a positive evaluated Gram kernel, and their total generator energy diverges logarithmically. Deterministic spectral-label averaging at one cut cannot remove this sector while retaining a nonzero source.

This is a local source-domain obstruction, not an obstruction to the hydrodynamic limit. Adjacent spatial martingale components can cancel in a long-wave packet; [the compensated-source current calculation](compensated-source-current.md) retains precisely that cancellation. The calculation here identifies an explicit part of the positive spectral information omitted by a closure based only on the static Gram and signed first temporal moment.

## Reverse martingale component

Use the notation of [the transported source](transported-current-drift.md). In particular,

\[
V_j(\lambda)=n_j+\zeta R_\lambda(n_j)V_{j+1}(\lambda),
\qquad
W_j(\lambda)=n_j+\zeta[R_\lambda(n_j)-\rho_\lambda I]V_{j+1}(\lambda),
\tag{1}
\]

where $0<\zeta<1$, $R_\lambda(n)$ is rotation through $-\theta_\lambda$ about $n$,

\[
\theta_\lambda=\pi-2\arctan\lambda,
\quad c_\lambda=1+\lambda^2,
\quad \rho_\lambda=1-\frac4{3c_\lambda}.
\]

Let $\mathcal F_j=\sigma(n_l:l\geq j)$ and define the reverse martingale difference

\[
\mathsf D_jF=\mathbb E[F\mid\mathcal F_j]-\mathbb E[F\mid\mathcal F_{j+1}].
\]

The source obeys $\mathsf D_jW_j=W_j$. Its generator is an $L^q$ vector for every $q<2$, so its conditional expectations are defined even when it is not in $L^2$.

At the bond immediately to the left of $j$, write

\[
a=n_{j-1},\quad n=n_j,\quad d=1+a\cdot n,
\quad G=\frac{a\times n}{d},
\quad A=\frac{a+n}{d}=n+n\times G.
\tag{2}
\]

The time connection and its spectral-derivative current from [the covariant time law](transported-source-time-law.md) are

\[
b_\lambda=\frac\kappa{c_\lambda}(A-\lambda G),
\qquad
\mathcal J_\lambda=\frac\kappa{c_\lambda}
[(\lambda^2-1)G-2\lambda A].
\tag{3}
\]

The only part of $\mathsf AV_j$ that depends on $a$ is $-2b_\lambda\times V_j-\mathcal J_\lambda$. The derivative of $V_{j+1}$ does not depend on $a$, so this is also the entire left-spin dependence of $\mathsf AW_j$. Conditional on $\mathcal F_j$, $a$ is uniform, $\mathbb E G=0$, and $\mathbb E A=n$. It follows that

\[
\boxed{
\mathcal B_{j,\lambda}:=\mathsf D_{j-1}\mathsf AW_j(\lambda)
=\frac\kappa{c_\lambda}
\left[-2(n\times G-\lambda G)\times V_j
-(\lambda^2-1)G+2\lambda n\times G\right].
}
\tag{4}
\]

This formula is exact away from the probability-zero antipodal set. It is linear in the fresh tangent current $G$, with coefficients depending only on the future $\mathcal F_j$.

For its positive covariance, put

\[
Y_\lambda=V_j(\lambda)-n,
\quad h_\lambda=n\cdot Y_\lambda,
\quad w_\lambda=Y_\lambda-h_\lambda n,
\quad J_nx=n\times x.
\]

Then (4) is equivalently

\[
\boxed{
\mathcal B_{j,\lambda}
=-\kappa G+\frac{2\kappa}{c_\lambda}
\left[n\bigl((G+\lambda J_nG)\cdot w_\lambda\bigr)
-h_\lambda(G+\lambda J_nG)\right].
}
\tag{5}
\]

The first term is the physical left-bond torque. The future correction has zero conditional mean when only $n$ is retained.

## Exact positive kernel

For two real labels, define

\[
\rho_{\lambda\mu}
=\frac{1+2\cos(\theta_\lambda-\theta_\mu)}3,
\qquad D_{\lambda\mu}=1-\zeta^2\rho_{\lambda\mu}.
\]

The common tail is independent of $n$ and has covariance $I/(3D_{\lambda\mu})$. Therefore

\[
\mathbb E[Y_\lambda Y_\mu^T\mid n]
=\frac{\zeta^2}{3D_{\lambda\mu}}
R_\lambda(n)R_\mu(n)^T.
\tag{6}
\]

For every deterministic unit tangent $e\perp n$, direct planar rotation gives

\[
(e+\lambda J_ne)\cdot
R_\lambda(n)R_\mu(n)^T(e+\mu J_ne)
=1+\lambda\mu.
\tag{7}
\]

For example, represent the tangent plane by complex numbers. Its left side is the real part of $(1-i\lambda)e^{-i(\theta_\lambda-\theta_\mu)}(1+i\mu)$, which reduces to the real part of $(\lambda-i)(\mu+i)$.

The tangent and normal terms in (5) are orthogonal. Their two quadratic expectations, using (6) and (7), are equal. Thus, conditional on $n,G$ and averaged over the future tail,

\[
\boxed{
\mathbb E[\mathcal B_{j,\lambda}\cdot\mathcal B_{j,\mu}\mid n,G]
=\kappa^2|G|^2\mathcal K^-_{\lambda\mu},
\qquad
\mathcal K^-_{\lambda\mu}
=1+\frac{8\zeta^2(1+\lambda\mu)}
{3D_{\lambda\mu}c_\lambda c_\mu}.
}
\tag{8}
\]

The conditional formula is understood as integrating the tail beyond $n_j$ while holding the displayed fresh bond fixed. Global rotation makes the corresponding single-component covariance one third of (8).

Since $d$ is uniform on $[0,2]$ and $|G|^2=2/d-1$, the truncated left-force energy is evaluated exactly:

\[
\boxed{
\mathbb E\left[
\mathbf1_{\{d\geq\epsilon\}}
\mathcal B_{j,\lambda}\cdot\mathcal B_{j,\mu}\right]
=\kappa^2\left[\log(2/\epsilon)-1+\epsilon/2\right]
\mathcal K^-_{\lambda\mu},
\qquad 0<\epsilon<2.
}
\tag{9}
\]

This is a positive source-force Gram, not a signed weak generator form.

The static source kernel is

\[
\Gamma_{\lambda\mu}
=1+\frac{\zeta^2(\rho_{\lambda\mu}-\rho_\lambda\rho_\mu)}{D_{\lambda\mu}}.
\]

The elementary identity

\[
\rho_{\lambda\mu}-\rho_\lambda\rho_\mu
=\frac{8(1+3\lambda\mu)}{9c_\lambda c_\mu}
\]

gives

\[
\boxed{
\mathcal K^-_{\lambda\mu}
=\Gamma_{\lambda\mu}
+\frac{16\zeta^2}{9D_{\lambda\mu}c_\lambda c_\mu}.
}
\tag{10}
\]

The additional kernel is positive semidefinite. Indeed $D_{\lambda\mu}^{-1}$ is the Gram kernel of the actual $V$ tails, and the factors $c_\lambda^{-1}c_\mu^{-1}$ preserve positivity. In particular $\mathcal K^-\geq\Gamma$ as quadratic forms for every finite label family, and for convergent compactly supported label integrals.

## Fresh-spin harmonic content

There is a more explicit version of the logarithmic divergence. Keep $n$ and the future fixed, write $x=a\cdot n$, and let $P_l$ be the Legendre polynomial. The vector function

\[
\phi_l(a;n)=(a\times n)P_l'(x),\qquad l\geq1,
\]

has spherical-harmonic degree $l$ in the fresh spin $a$. Different degrees are orthogonal. Its uniform-sphere squared norm is

\[
\|\phi_l\|_2^2=\frac{l(l+1)}{2l+1}.
\]

Although $G$ is not square integrable, its pairing with every bounded harmonic is well defined. Integration by parts gives

\[
\langle G,\phi_l\rangle
=\frac12\int_{-1}^{1}(1-x)P_l'(x)\,dx
=(-1)^{l+1}.
\]

Therefore the degree-$l$ projection is

\[
\boxed{
G^{[l]}=
(-1)^{l+1}\frac{2l+1}{l(l+1)}\phi_l,
\qquad
\|G^{[l]}\|_2^2=\frac{2l+1}{l(l+1)}.
}
\tag{11}
\]

No convergence of an unbounded harmonic series is needed here; each finite-degree projection is defined separately. Equation (4) is linear in $G$ with coefficients independent of $a$, so it preserves harmonic degree. Substituting (11) into the covariance calculation yields

\[
\boxed{
\mathbb E[\mathcal B_{j,\lambda}^{[l]}
\cdot\mathcal B_{j,\mu}^{[l']}]
=\delta_{ll'}\kappa^2
\frac{2l+1}{l(l+1)}\mathcal K^-_{\lambda\mu}.
}
\tag{12}
\]

In particular the energy of the first $L$ degrees is

\[
\kappa^2(H_L+H_{L+1}-1)\mathcal K^-_{\lambda\mu},
\tag{13}
\]

where $H_L=\sum_{l=1}^Ll^{-1}$. Its leading divergence is $2\kappa^2\mathcal K^-\log L$.

## Explicit source complement

At its own fresh site, every $W_j(\lambda)$ is a polynomial of degree at most two in $n_j$. This follows directly from (1), since a three-dimensional rotation about $n_j$ is quadratic in that axis. Thus its only fresh-site harmonic degrees are one and two.

Consequently $\mathcal B_{j,\lambda}^{[l]}$ for $l\geq3$ is orthogonal to every $W_{j-1}(\mu)$. It is also orthogonal to sources at every other site: a later source is independent of the fresh spin $n_{j-1}$, while an earlier source has zero conditional mean given the future containing this force. Hence these finite harmonic components lie outside the closed physical Hilbert-space span of all translated $W(\mu)$ sources.

For a finite label combination $W_{j,f}=\sum_a f_aW_j(\lambda_a)$, define $\mathcal B_{j,f}$ in the same way. Equations (10)–(13) imply

\[
\boxed{
\left\|\sum_{l=1}^{L}\mathcal B_{j,f}^{[l]}\right\|_2^2
\geq\kappa^2(H_L+H_{L+1}-1)\|W_{j,f}\|_2^2.
}
\tag{14}
\]

The same lower bound for the explicit complementary sector $3\leq l\leq L$ has the coefficient $H_L+H_{L+1}-1-7/3$. The value $7/3$ is the sum of the first two harmonic weights.

Every nonzero such $W_{j,f}$ is therefore outside the $L^2$ generator domain: otherwise its conditional generator component would have finite squared norm, contradicting (14). Since $P_1W_{j,f}=(\sum_a f_a)n_j$, any mixture with unit physical-spin projection has $\|W_{j,f}\|_2^2\geq1$, and its divergence cannot be removed by a choice of deterministic label coefficients. Compactly supported label smearing obeys the same statement when the source and its $L^q$ generator integral converge; the finite-degree inequalities pass by that convergence.

## Scaling and limitation

For $\lambda=\Lambda/\delta$, $\mu=M/\delta$, and $\zeta=e^{-\nu\delta^2}$, the difference kernel in (10) is $O(\delta^2)$ on fixed nonzero label sets, whereas

\[
\Gamma_{\lambda\mu},\ \mathcal K^-_{\lambda\mu}
\longrightarrow
\frac{2\nu+\tfrac43(\Lambda^{-2}+M^{-2})}
{2\nu+\tfrac43(\Lambda^{-1}-M^{-1})^2}.
\tag{15}
\]

Thus the local positive force kernel retains an order-one source norm while the signed full weak temporal form in the current-drift note has order $\delta^3$ at momentum $\delta^2p$. Their different behavior is explicit. A small signed frequency moment does not control this complementary harmonic sector.

The result does not say that a spatially extended packet has the sum of these local force norms. In the reverse martingale component anchored at a given site, derivatives of three neighboring $W$ sources contribute and can cancel before any norm is taken. The [exact anchored current decomposition](compensated-source-current.md) must be used for that question. Nor does an infinite second temporal moment prevent a tight low-frequency limit: ultraviolet spectral weight can have vanishing mass and divergent energy. The required next estimate concerns the positive resolvent or time-regularized energy of the combined source, including the sector (12), rather than its signed compression alone.
