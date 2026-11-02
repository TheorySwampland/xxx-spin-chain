# A linear bath scale for the actual current average

Date: 2026-11-01. Status: exact scalar-channel estimate and finite-spin Hilbert-analytic bound, not independently reviewed. No numerical computation was performed.

The actual difference current admits a positive point-$L^2$ averaging bound with bath parameter $c\geq2a$. The bound retains a logarithmic loss in the averaging length. It is uniform at order $1/n$ on every fixed exponential window $n\leq e^{Ka}$, and therefore on polynomial windows. The proof uses the exact single-carrier channel and the finite-$a$ rapidity covariance; it does not assert an improved norm gap on the full retained rank-one algebra.

Write $T_{n,c}=n^{-1}\sum_{r=0}^{n-1}\theta_c^r$, and use $j_{D_a}=j_H-j_{K_a}$ with $K_a=Q_a(0)/(2a^3\gamma_a)$ and $\gamma_a=(4a^2-1)/(3a^2)$. Then, for each current component and also for their vector sum,

\[
\boxed{
\|T_{n,c}j_{D_a,x}\|_2^2
\leq\frac Cn\left[1+\frac{\log^2(en)}{a^2}\right],
\qquad a\geq1,\quad c\geq2a,\quad n\geq1.
}
\tag{1}
\]

All constants are absolute. These are point norms in the physical tracial Hilbert space. No spatial susceptibility sum is included.

## Exact single-carrier gap at a linear bath size

For one retained carrier $(a,\lambda)$ and a fresh zero-rapidity bath $c$, the exact conditional channel from [the retained-algebra construction](retained-carrier-channel.md) acts on the target rank-one space by the scalar

\[
\eta_{a,c}(\lambda)
=1-\frac{\kappa_{ac}(\lambda)}{c_a},
\qquad c_a=a^2-\frac14.
\tag{2}
\]

Indeed total-spin conservation gives the target vector pairing $c_a-\kappa_{ac}(\lambda)$. The target rank-one space has multiplicity one, so this pairing determines its full compression.

Pairing the nodes of the [positive Racah kernel](mixed-spin-kernel.md), with $d=-a+1,-a+2,\ldots,a-1$, gives

\[
\kappa_{ac}(0)=\frac43c_a
-\frac1{4a}\sum_d\frac{(a^2-d^2)^2}{c^2-d^2}.
\tag{3}
\]

The elementary finite sum is $\sum_d(a^2-d^2)^2=a(16a^4-1)/15\leq4a^3c_a/3$. Therefore, for $c\geq2a$,

\[
\frac{11}{9}\leq\frac{\kappa_{ac}(0)}{c_a}\leq\frac43.
\]

Each positive Racah summand at real $\lambda$ is reduced by at most
$(c-a+1)^2/[(c-a+1)^2+\lambda^2]$ relative to its value at zero. Since $c-a+1\geq2$, this factor is at least $4/5$ for $|\lambda|\leq1$. Hence

\[
\boxed{
-\frac13\leq\eta_{a,c}(\lambda)\leq\frac1{45},
\qquad |\lambda|\leq1,\quad c\geq2a.
}
\tag{4}
\]

The exact repeated-interaction identity then supplies, for every integer $r\geq0$,

\[
\langle B_{a,\lambda;x}^\alpha,
\theta_c^rB_{a,\lambda;x}^\alpha\rangle_2
=\chi_a\eta_{a,c}(\lambda)^r,
\qquad \chi_a=c_a/3.
\]

Summing the Cesàro covariance gives the uniform real-rapidity bound

\[
\boxed{
\|T_{n,c}B_{a,\lambda;x}^\alpha\|_2
\leq Ca/\sqrt n,
\qquad |\lambda|\leq1,\quad c\geq2a.
}
\tag{5}
\]

Differentiating the scalar function in (2) would not control the two-source rapidity derivative. The next step treats the actual Hilbert vector instead.

## A finite-spin Hilbert-analytic strip

The exact equal-size covariance is

\[
\begin{aligned}
\langle B_{a,\lambda;x}^\alpha,B_{a,\mu;x}^\alpha\rangle_2
&=K_a(\lambda-\mu),\\
K_a(v)&=\sum_{\ell=1}^{2a-1}
\frac{w_{a,\ell}}{\ell^2+v^2},
\qquad w_{a,\ell}=\frac{\ell^3(4a^2-\ell^2)}{12a^2}>0.
\end{aligned}
\tag{6}
\]

Its Fourier measure is

\[
d\mu_a(p)=\sum_{\ell=1}^{2a-1}
\frac{w_{a,\ell}}{2\ell}e^{-\ell|p|}\,dp.
\]

The map $B_{a,\lambda;x}^\alpha\mapsto e^{ip\lambda}$ is an isometry on their closed linear span. It defines a Hilbert-valued holomorphic continuation $B_{a,z;x}^\alpha$ for $|\operatorname{Im}z|<1/2$. For $z=u+iv$ and $|v|\leq1/4$,

\[
\boxed{
\|B_{a,z;x}^\alpha\|_2^2
=K_a(2iv)\leq\frac43K_a(0)=\frac43\chi_a\leq Ca^2.
}
\tag{7}
\]

This continuation is a finite-$a$ Hilbert-space statement in the unscaled rapidity. It is neither a pointwise holomorphic stationary projective carrier nor a unitary boundary transformation at complex rapidity. Under the classical scaling $\lambda=ay$, the strip in $y$ shrinks like $a^{-1}$. Thus it does not contradict the [obstruction to classical stationary projective holomorphy](stochastic-spin-lax.md#obstruction-to-stationary-holomorphy).

## A logarithmic derivative estimate

Let $F_n(z)=T_{n,c}B_{a,z;x}^\alpha$. Since $T_{n,c}$ is a Hilbert-space contraction, (7) bounds $F_n$ by $Ca$ on the strip, while (5) bounds it by $Ca/\sqrt n$ on the real interval $[-1,1]$. These two bounds imply

\[
\boxed{
\|T_{n,c}\partial_\lambda B_{a,\lambda;x}^\alpha|_0\|_2
\leq Ca\log(en)/\sqrt n.
}
\tag{8}
\]

To prove it, fix a Bernstein ellipse around $[-1,1]$ contained in $|\operatorname{Im}z|<1/4$, with parameter $\varrho>1$ independent of every model parameter. The degree-$M$ Chebyshev truncation $P_M$ of the Hilbert-valued $F_n$ has uniform interval error at most $Ca\varrho^{-M}$. Since $|T_j'(0)|\leq j$, its derivative error at zero is at most $CaM\varrho^{-M}$. Bernstein's interior polynomial inequality, applied to each Hilbert-space dual functional, gives

\[
\|P_M'(0)\|_2
\leq M\sup_{-1\leq u\leq1}\|P_M(u)\|_2.
\]

Take $M$ of order $\log(en)$ so that $\varrho^{-M}\leq n^{-1/2}$. The two errors and the polynomial bound prove (8). The derivative is the established physical-$L^2$ rapidity derivative, by uniqueness of the analytic continuation from the real line.

Ordinary contraction also bounds the squared derivative norm by its exact unfiltered value

\[
t_a=\frac13\left(2H_{2a-1}-1+\frac1{2a}\right).
\]

Consequently the useful combined bound is

\[
\boxed{
\|T_{n,c}\partial_\lambda B_{a,\lambda;x}^\alpha|_0\|_2^2
\leq\min\left\{t_a,\frac{Ca^2\log^2(en)}n\right\}.
}
\tag{9}
\]

## Passage to the actual difference current

The [exact current identity](mixed-current-source-gram.md) is

\[
j_{K_a,x}^\alpha
=\frac1{2a^2\gamma_a}\theta_{a,0}^{-1}
\left(\left.\partial_\lambda B_{a,\lambda;x+1}^\alpha\right|_0\right).
\tag{10}
\]

The inverse transformation is tracially unitary and commutes with $T_{n,c}$. Equations (8)–(10) therefore control the corrected-charge current directly.

For the physical current $j_H^\alpha$, the exact two-physical-spin compression has eigenvalue

\[
\alpha_c=-\frac13+\frac1{3c^2},\qquad |\alpha_c|\leq\frac13,
\qquad c\geq1.
\tag{11}
\]

One finite check uses the coefficient $\mathsf O_c$ in [the quantum relative-source identity](quantum-relative-source.md): the current's compression coefficient is
$\operatorname{tr}_c(\mathsf O_c^{xx}\mathsf O_c^{yy}-(\mathsf O_c^{xy})^2)$.
Expanding the anticommutators, using $[C^x,C^y]=iC^z$ and the spin Casimir, gives (11). The two-site time-reversal-even rank-one operator space consists only of the current vector, so no other multiplicity is omitted. Exact conditional compression then gives covariance $(1/8)\alpha_c^r$ for one component. Thus $\|T_{n,c}j_H^\alpha\|_2\leq C/\sqrt n$ for every $c\geq1$.

The triangle inequality proves (1), and the sharper form retaining (9) is

\[
\boxed{
\|T_{n,c}j_{D_a,x}\|_2^2
\leq\frac Cn+
C\min\left\{
\frac{\log(e+a)}{a^4},
\frac{\log^2(en)}{a^2n}\right\},
\qquad c\geq2a.
}
\tag{12}
\]

The estimate uses no operator-norm bound on the rapidity derivative. It preserves the exact cancellation $j_{D_1}=0$, although the displayed upper bound is not optimized at that endpoint.

## Abel average and positive point Poisson response

For $0<\rho<1$ put $\epsilon=1-\rho$ and

\[
T_{\rho,c}=\epsilon(I-\rho\theta_c)^{-1}.
\]

The exact scalar channel gives

\[
\|T_{\rho,c}B_{a,\lambda}^\alpha\|_2^2
=\chi_a\frac{1-\rho}{1+\rho}
\frac{1+\rho\eta_{a,c}(\lambda)}
{1-\rho\eta_{a,c}(\lambda)}
\leq Ca^2\epsilon
\]

on $|\lambda|\leq1$, while the complex-strip bound remains $Ca$. The same Chebyshev proof gives the derivative bound $Ca\sqrt\epsilon\log(e/\epsilon)$. Hence

\[
\boxed{
\|T_{\rho,c}j_{D_a,x}\|_2^2
\leq C\epsilon\left[1+\frac{\log^2(e/\epsilon)}{a^2}\right],
\qquad c\geq2a.
}
\tag{13}
\]

Define the point Poisson response of the unitary $\theta_c$ in this current by

\[
\mathscr P^{\rm pt}_{a,c}(\rho)
=\operatorname{Re}\left\langle j_{D_a,x},
\frac{I+\rho\theta_c}{I-\rho\theta_c}j_{D_a,x}\right\rangle_2.
\]

It is nonnegative by the unitary spectral theorem, and equals $(1+\rho)\|T_{\rho,c}j_{D_a,x}\|_2^2/(1-\rho)$. Therefore

\[
\boxed{
0\leq\mathscr P^{\rm pt}_{a,c}(\rho)
\leq C\left[1+\frac{\log^2(e/\epsilon)}{a^2}\right],
\qquad c\geq2a.
}
\tag{14}
\]

For every fixed $K$, this response is bounded by $C_K$ whenever $\epsilon\geq e^{-Ka}$. The logarithmic loss is retained outside that window. The exact derivative-norm cap also gives the optional bound $C\epsilon+C\min\{\log(e+a)/a^4,\epsilon\log^2(e/\epsilon)/a^2\}$ in (13).

## Why the analytic derivative step retains a logarithm

The diagonal carrier estimate and strip analyticity alone cannot remove this loss. On $\mathcal H=L^2(\mathbb T,d\omega/(2\pi))$, let $U$ multiply by $e^{i\omega}$ and set

\[
v_\lambda(\omega)
=\exp\!\left[i\lambda\log|1-e^{i\omega}|\right].
\]

For every real $\lambda$, $|v_\lambda|=1$ almost everywhere, so $\langle v_\lambda,U^rv_\lambda\rangle=\delta_{r0}$. The family extends holomorphically as a Hilbert vector to $|\operatorname{Im}\lambda|<1/2$ and is uniformly bounded on the closed strip of width $1/4$. Nevertheless $v'_0=i\log|1-e^{i\omega}|$ has a logarithmically singular spectral density. Direct rescaling of the Fejér and Poisson kernels gives

\[
\left\|\frac1n\sum_{r<n}U^rv'_0\right\|_2^2
\sim\frac{\log^2 n}{n},
\qquad
\operatorname{Re}\left\langle v'_0,
\frac{I+\rho U}{I-\rho U}v'_0\right\rangle
\sim\log^2\frac1{1-\rho}.
\tag{15}
\]

Indeed the normalized kernels concentrate at $\omega\asymp n^{-1}$ and $\omega\asymp1-\rho$, respectively; their rescaled kernels have finite first and second logarithmic moments. This is an obstruction to strengthening the analytic method from its stated inputs, not a quantum-spin counterexample. A loss-free derivative bound would require additional mixed-rapidity source information.

These estimates show that a quadratic bath is not required for this actual-current point average on the stated windows. They do not prove a linear-bath norm gap for arbitrary retained multiplicities, do not sum the remote spatial current contacts, and do not establish the susceptibility Poisson response in [the selected-scale criterion](selected-current-poisson.md).
