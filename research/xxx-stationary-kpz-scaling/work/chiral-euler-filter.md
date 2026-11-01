# The chiral Euler filter as a spatial multiplier

Date: 2026-11-01. Status: analytic spectral consequence of the selected chiral Euler theorem, not independently reviewed. No numerical computation was performed.

The chiral Abel filter at frequency $\eta=\alpha/N$ has an explicit action on length-$N$ physical spin packets. It becomes the spatial multiplier $\alpha/(\alpha-2ip)$, uniformly through arbitrary common Ishimori evolution. Consequently the sharp source-preserving window is $N\eta_N\to\infty$, with no logarithm in that condition. At a fixed finite $N\eta_N\to\alpha$, the lost positive spin contact is explicit and nonzero for every nonzero Schwartz packet.

Use unit clocks throughout. With a common coefficient $\kappa$ in the two generators, replace $\eta$ by $\eta/\kappa$ in every scaling condition and multiplier below.

## An integrable Euler error

Let

\[
Z_N(f)=\sqrt{\frac3N}\sum_jf(j/N)n_j^z,
\qquad r_N=[\log(e+N)]^{-1/8}.
\]

The proof of [the continuous chiral Euler theorem](chiral-euler-iteration.md) gives the useful all-time upper bound

\[
\boxed{
\|G_B(Nt)Z_N(f)-Z_N(f(\cdot+2t))\|_2
\leq C_f(1+|t|)r_N,
\qquad t\in\mathbb R,
}
\tag{1}
\]

for all sufficiently large $N$. Indeed its discrete corrector telescope, phase error and profile-velocity error grow at most linearly in $|t|$, while the endpoint corrector is independent of $t$. On the same step $\epsilon=N^{-1}$, the radial Trotter error is bounded by

\[
C_fN^{-1/6}\bigl(|t|\log(e+N)+\sqrt{|t|}+N^{-1}\bigr)^{1/3},
\]

which is at most $C_f(1+|t|)r_N$. Thus (1) is a bound from the actual proof, not an integration of unspecified compact-time constants. The universal packet norm bound can also be used when its right side is large.

All comparisons here are unchanged after a common $G_A(s)$, for any $s\in\mathbb R$, because the selected groups and spatial translations commute and $G_A(s)$ is an isometry.

## Fixed Euler-frequency Abel filter

Define

\[
Q_\eta=\eta(\eta-B)^{-1}
=\int_0^\infty e^{-u}G_B(u/\eta)\,du.
\]

For $\alpha>0$, define the profile operator

\[
\boxed{
(\mathcal K_\alpha f)(x)
=\alpha\int_0^\infty e^{-\alpha t}f(x+2t)\,dt.
}
\tag{2}
\]

It preserves the Schwartz class and contracts $L^2(\mathbb R)$. With the unitary Fourier convention $\widehat f(p)=(2\pi)^{-1/2}\int e^{-ipx}f(x)\,dx$,

\[
\boxed{
\widehat{\mathcal K_\alpha f}(p)
=\frac\alpha{\alpha-2ip}\widehat f(p).
}
\tag{3}
\]

Integrating (1) against $\alpha e^{-\alpha t}dt$ proves the strong source comparison

\[
\boxed{
\|Q_{\alpha/N}Z_N(f)-Z_N(\mathcal K_\alpha f)\|_2
\leq C_f(1+\alpha^{-1})r_N.
}
\tag{4}
\]

The integral of translated packets is exactly the packet of (2), by linearity and the uniform sampled norm of a translated Schwartz profile. No assertion about the ordinary singular current's $L^2$ domain is used.

The corresponding adjoint filter has the multiplier $\alpha/(\alpha+2ip)$ and the same estimate with translations to the left. In particular the positive filter $Q_{\alpha/N}^*Q_{\alpha/N}$ becomes $\alpha^2/(\alpha^2+4p^2)$ on these sources.

## Explicit positive contact at a fixed width

Since the iid packet inner product tends to the continuum profile inner product, (4) gives

\[
\boxed{
\begin{aligned}
\lim_{N\to\infty}\|Q_{\alpha/N}Z_N(f)\|_2^2
&=\int_{\mathbb R}\frac{\alpha^2}{\alpha^2+4p^2}|\widehat f(p)|^2\,dp,\\
\lim_{N\to\infty}\|(I-Q_{\alpha/N})Z_N(f)\|_2^2
&=\int_{\mathbb R}\frac{4p^2}{\alpha^2+4p^2}|\widehat f(p)|^2\,dp.
\end{aligned}
}
\tag{5}
\]

These are the retained and lost positive contact. Their sum is $\|f\|_2^2$, consistently with the exact Abel identity $Q_\eta^*Q_\eta+(I-Q_\eta)^*(I-Q_\eta)=I$. For every nonzero Schwartz $f$ and finite $\alpha>0$, the second integral is strictly positive. It is not legitimate to treat a fixed Euler-scale width as preserving the full physical source.

The mixed contact is likewise evaluated:

\[
\lim_{N\to\infty}\langle Z_N(f),Q_{\alpha/N}Z_N(g)\rangle
=\int\overline{\widehat f(p)}
\frac\alpha{\alpha-2ip}\widehat g(p)\,dp.
\tag{6}
\]

The conclusions persist if $N\eta_N\to\alpha\in(0,\infty)$, by the same Abel integral and the continuity of profile translation.

## The sharp source-preserving window

Put $b_N=N\eta_N$. For $b_N\geq1$, split the Abel integral at $u=b_N$. On its first part the scaled chiral time $u/b_N$ lies in $[0,1]$, so the compact-time Euler bound applies with a constant independent of $b_N$. The profile translation changes the packet by at most $C_fu/b_N$. The remaining Abel tail is bounded using stationarity. Therefore

\[
\boxed{
\|(I-Q_{\eta_N})Z_N(f)\|_2
\leq C_f\left[r_N+b_N^{-1}+e^{-b_N}\right],
\qquad b_N\geq1.
}
\tag{7}
\]

Thus $N\eta_N\to\infty$ preserves the source, with the displayed quantitative error.

For a nonzero fixed Schwartz profile this condition is also necessary. If $b_N\leq M$ along a subsequence, the spectral multiplier of $(I-Q_{\eta_N})^*(I-Q_{\eta_N})$ dominates that at $\eta=M/N$. Equation (5) bounds the limiting loss below by the strictly positive integral with $\alpha=M$. Hence the source error cannot tend to zero on that subsequence.

At the other endpoint, $b_N\to0$ gives $\|Q_{\eta_N}Z_N(f)\|_2\to0$. For each fixed $a>0$, eventually $b_N\leq a$, and positivity bounds its squared norm by that of $Q_{a/N}Z_N(f)$. Use (5), then let $a\downarrow0$. There is no atom at $p=0$ for an $L^2$ profile.

## Uniform Ishimori covariance and resolvent replacement

For fixed $\alpha>0$ and Schwartz $f,g$, (4) implies

\[
\boxed{
\sup_{s\in\mathbb R}
\left|\langle Q_{\alpha/N}Z_N(f),G_A(s)Q_{\alpha/N}Z_N(g)\rangle
-\langle Z_N(\mathcal K_\alpha f),
G_A(s)Z_N(\mathcal K_\alpha g)\rangle\right|
\leq C_{f,g,\alpha}r_N.
}
\tag{8}
\]

The same estimate holds with $G_A(s)$ replaced by $z(z-A)^{-1}$, uniformly for every $z>0$. In particular it covers $s\asymp N^{3/2}$ and $z\asymp N^{-3/2}$. This identifies the filtered physical source on the critical time scale without identifying the remaining Ishimori response.

When $b_N\to\infty$, the stronger positive comparison from [the commuting current gauge](commuting-flow-current-gauge.md) remains available. If $d_{N,f}=\|(I-Q_{\eta_N})Z_N(f)\|_2^2$, then

\[
\begin{aligned}
&\left|\langle Z_N(f),G_A(s)Z_N(g)\rangle
-\langle Q_{\eta_N}Z_N(f),G_A(s)Q_{\eta_N}Z_N(g)\rangle\right|\\
&\hspace{3em}\leq\sqrt{d_{N,f}d_{N,g}},
\qquad
d_{N,f}\leq C_f[r_N+b_N^{-1}+e^{-b_N}]^2.
\end{aligned}
\tag{9}
\]

For $f=g$, the normalized real positive $A$-resolvent loss lies between zero and $d_{N,f}$. The bound is uniform in the Ishimori time and resolvent frequency.

## Other bounded chiral spectral tests

Let $H_B=-iB$. For a bounded spectral test with representation

\[
\varphi(\omega)=\int e^{it\omega}\,\rho(dt),
\qquad \int(1+|t|)\,|\rho|(dt)<\infty,
\]

equation (1) gives a strong comparison with the spatial multiplier $\varphi(2p)$. For instance, if $\rho$ has compact support, define

\[
f_\varphi(x)=\int f(x+2t)\,\rho(dt),
\qquad \widehat{f_\varphi}(p)=\varphi(2p)\widehat f(p).
\]

Then

\[
\boxed{
\|\varphi(NH_B)Z_N(f)-Z_N(f_\varphi)\|_2
\leq C_f r_N\int(1+|t|)\,|\rho|(dt).
}
\tag{10}
\]

It again holds after any common $G_A(s)$. At the level of matrix elements, every bounded continuous $\varphi$ obeys the qualitative limit

\[
\boxed{
\lim_{N\to\infty}
\langle Z_N(f),\varphi(NH_B)Z_N(g)\rangle
=\int\overline{\widehat f(p)}\varphi(2p)\widehat g(p)\,dp.
}
\tag{11}
\]

Indeed the Euler theorem gives convergence of all the corresponding characteristic functions. Their limit is continuous at zero and has the full limiting packet mass. Weak convergence of the positive diagonal spectral measures follows; polarization gives the mixed measures and (11). A strong source statement for a general bounded continuous multiplier can be formulated by $L^2$ profile approximation, without assigning pointwise samples to an arbitrary $L^2$ representative.

These formulas collapse the Euler-scale chiral frequency of the physical spin source onto its spatial momentum. They do not identify its cubic Ishimori frequency distribution, give a finite variance to an unsmoothed singular current, or remove the temporal Wilson line from the critical twist relation.
