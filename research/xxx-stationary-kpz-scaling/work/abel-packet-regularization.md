# Positive Abel regularization of the growing spin source

Date: 2026-11-01. Status: analytic source and positive-response estimate, uniform in auxiliary spin; not independently reviewed. No numerical computation was performed.

The instantaneous cutoff mismatch in [the packet-generator theorem](packet-generator-cutoff.md) can be removed from the actual spin source at a controlled positive cost. This statement uses the full quantum or selected classical time group. It is valid on the polynomial prefix regime $N/a^{26}\to\infty$, as well as on other auxiliary-size sequences.

Let $\mathcal A$ denote either accelerated generator, $Z=Z_{a,N}(f)$ or $Z_{\infty,N}(f)$ its susceptibility-normalized spin packet, and

\[
Q_\eta=\eta(\eta-\mathcal A)^{-1},\qquad
Z_{\eta,m}=Q_\eta^mZ,
\qquad m\in\mathbb N.
\tag{1}
\]

For the explicit choices

\[
\eta_N=\frac{\log N}{N},\qquad
m_N=\max\{1,\lfloor(\log N)^{1/8}\rfloor\},
\tag{2}
\]

the source error tends to zero, while the filtered source belongs to the domains of all temporal derivatives through the growing order $m_N$. At the target frequency $z_N=z_0N^{-3/2}$, its positive spin-resolvent response differs from the original by at most

\[
\boxed{C_{f,z_0}\,[N(\log N)^{15/8}]^{-1}.}
\tag{3}
\]

The positive response of $\mathcal A(z_N-\mathcal A)^{-1}Z$ loses at most $C_f(\log N)^{-3/8}$. These are actual error bounds for discarding the temporal high-frequency part, uniformly in $a$, not an assertion that the remaining quantum and classical responses already agree.

## Uniform source preservation from continuity

The quantum [integrated-current bound](uniform-quantum-current.md) and its [classical counterpart](regularized-current-resolvent.md), followed by packet summation by parts, give

\[
\|[e^{t\mathcal A}-I]Z\|_2^2
\leq\frac{C_f}{N}(1+t)\sqrt{\log(e+t)},
\qquad t\geq0.
\tag{4}
\]

The constant is independent of $a$. The harmless $1+t$ covers bounded times without imposing a false finite classical instantaneous-current variance.

Write $H=-i\mathcal A$ and let $\mu_Z$ be its finite positive spectral measure in $Z$. Define

\[
\rho_\eta(Z)=\|(I-Q_\eta)Z\|_2^2
=\int\frac{\omega^2}{\eta^2+\omega^2}\,\mu_Z(d\omega).
\tag{5}
\]

The exact unitary-group identity

\[
\rho_\eta(Z)
=\frac\eta2\int_0^\infty e^{-\eta t}
\|[e^{t\mathcal A}-I]Z\|_2^2\,dt
\]

and (4) prove, for $0<\eta\leq1$,

\[
\boxed{\rho_\eta(Z)\leq
\frac{C_f}{N\eta}\sqrt{\log(e+\eta^{-1})}.}
\tag{6}
\]

On the quantum side, the finite-spin improvement replaces the logarithm by $\log(e+\min(a,\eta^{-1}))$, up to an absolute constant. The common estimate (6) suffices below. In particular it requires no comparison of the two instantaneous generator laws.

Since $Q_\eta$ is a contraction and commutes with the time group,

\[
\boxed{
\|Z-Z_{\eta,m}\|_2\leq m\sqrt{\rho_\eta(Z)},
\qquad
\sup_{t\in\mathbb R}
\|e^{t\mathcal A}(Z-Z_{\eta,m})\|_2
=\|Z-Z_{\eta,m}\|_2.
}
\tag{7}
\]

Thus this source replacement remains valid at every observation time, including the growing KPZ clock. It does not involve differentiating the unregularized classical packet in $L^2$.

## A growing number of controlled temporal derivatives

Spectral calculus shows that $Z_{\eta,m}\in D(\mathcal A^m)$. For every $1\leq j\leq m$,

\[
\begin{aligned}
\|\mathcal A^jZ_{\eta,m}\|_2^2
&=\int\omega^{2j}
\left(\frac{\eta^2}{\eta^2+\omega^2}\right)^m
\mu_Z(d\omega)\\
&\leq\eta^{2j}\rho_\eta(Z).
\end{aligned}
\tag{8}
\]

The last inequality is the elementary bound $x^j/(1+x)^m\leq x/(1+x)$ for $x\geq0$ and $1\leq j\leq m$. Its constant does not grow with $m$ or $j$. For the choices (2), equations (6)–(8) therefore give

\[
\boxed{
\|Z-Z_{\eta_N,m_N}\|_2^2\leq C_f(\log N)^{-1/4},
\qquad
\|\mathcal A^jZ_{\eta_N,m_N}\|_2^2
\leq C_f\eta_N^{2j}(\log N)^{-1/2},
\quad1\leq j\leq m_N.
}
\tag{9}
\]

Each $Q_\eta$ is an exponential average of the actual stationary automorphisms, and is contractive in every finite tracial or classical $L^p$. The original normalized packets have uniformly bounded moments of every fixed order. Consequently the filtered packets retain those bounds. Their one-time spectral laws converge to the same centered Gaussian law of variance $\|f\|_2^2$, quantum mechanically and classically: the original independent-spin packet central limit applies uniformly in $a$, and (9), interpolation, and bounded spectral tests transfer it to the filtered source. This statement does not identify multitime covariance.

## Positive response error at any target frequency

Define the two nonnegative forms

\[
\mathsf S_z(Z)=z\operatorname{Re}\langle Z,(z-\mathcal A)^{-1}Z\rangle
=\int\frac{z^2}{z^2+\omega^2}\,\mu_Z(d\omega),
\]

\[
\mathsf D_z(Z)=\|\mathcal A(z-\mathcal A)^{-1}Z\|_2^2
=\int\frac{\omega^2}{z^2+\omega^2}\,\mu_Z(d\omega).
\tag{10}
\]

Their sum is $\|Z\|_2^2$. Let $q_\eta(\omega)=\eta^2/(\eta^2+\omega^2)$. Since the filtered spectral measure is $q_\eta^m\mu_Z$ and $0\leq1-q_\eta^m\leq m(1-q_\eta)$, one has exactly

\[
\boxed{
0\leq\mathsf D_z(Z)-\mathsf D_z(Z_{\eta,m})
\leq m\rho_\eta(Z).
}
\tag{11}
\]

This error is uniform over every $z>0$, including the target $z\asymp N^{-3/2}$. It retains the same positive current response on the filtered source.

For the spin-resolvent form there is a stronger same-generator gain:

\[
\sup_{\omega\in\mathbb R}
\frac{z^2\omega^2}{(z^2+\omega^2)(\eta^2+\omega^2)}
=\left(\frac z{z+\eta}\right)^2.
\]

Therefore

\[
\boxed{
0\leq\mathsf S_z(Z)-\mathsf S_z(Z_{\eta,m})
\leq m\left(\frac z{z+\eta}\right)^2\|Z\|_2^2.
}
\tag{12}
\]

Unlike (11), equation (12) needs neither a current estimate nor an instantaneous derivative domain. The two filters act on the same exact temporal generator; the squared frequency ratio does not follow for an unrelated commuting-flow filter.

At (2) and $z=z_0N^{-3/2}$, equations (11)–(12) become

\[
\boxed{
\begin{aligned}
0\leq\mathsf D_z(Z)-\mathsf D_z(Z_{\eta_N,m_N})
&\leq C_f(\log N)^{-3/8},\\
0\leq\mathsf S_z(Z)-\mathsf S_z(Z_{\eta_N,m_N})
&\leq\frac{C_{f,z_0}}{N(\log N)^{15/8}}.
\end{aligned}
}
\tag{13}
\]

All constants are independent of auxiliary size. The assertion concerns the full spin source and actual quantum or classical dynamics, including the quantum higher-rank sectors.

## Quantum/classical comparison of the removed part

Use superscripts $a$ and $\infty$ for the two models, each with its own exact generator and its own filter (1). Subtracting the two positive bounds in (13) proves

\[
\boxed{
\begin{aligned}
&\left|\bigl[\mathsf S_z^a(Z_{a,N})-\mathsf S_z^\infty(Z_{\infty,N})\bigr]
-\bigl[\mathsf S_z^a(Z_{a,N;\eta_N,m_N})
-\mathsf S_z^\infty(Z_{\infty,N;\eta_N,m_N})\bigr]\right|\\
&\hspace{25mm}\leq\frac{C_{f,z_0}}{N(\log N)^{15/8}}.
\end{aligned}
}
\tag{14}
\]

The analogous difference of the $\mathsf D_z$ forms has error at most $C_f(\log N)^{-3/8}$. These positive error estimates apply, for example, on $N=a^{27}$ or any other sequence satisfying the polynomial prefix theorem. Thus the instantaneous generator mismatch does not force a discrepancy from the frequency part removed by this specified regularization.

The retained forms in (14) are not evaluated here. A separate [strong Abel-current comparison](abel-current-source-comparison.md) proves actual quantum/classical matching of the regularized packet generator, uniformly over packet width, on a sufficiently slow Abel diagonal compatible with $N=a^{27}$. Its proof uses mixed product-harmonic tests and the actual current-integral second-moment limit in a common Hilbert space.

The derivative control (9) is on the mesoscopic frequency $\eta_N=(\log N)/N$; it does not give uniform graph bounds for $N^{3/2}\mathcal A$, whose target frequency is smaller. The actual quantum/classical difference at frequencies of order $N^{-3/2}$ remains the dynamical problem. This result supplies a source-preserving regularization, a growing temporal derivative domain, and a vanishing positive removal error without inferring long-time matching from the stationary generator central limit theorem.
