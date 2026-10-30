# A selected-scale Poisson criterion for the difference current

Date: 2026-10-30. Status: exact conditional resolvent reduction, not independently reviewed. No numerical computation was performed.

The corner comparison needs a current estimate only on its selected auxiliary, momentum and iteration scales. An exponential iteration average makes this requirement an explicitly positive Poisson response. The criterion can also be imposed after momentum integration, in the same weak topology as the requested two-point limit. No upper bound for that response is proved here.

## Exact exponential gauge

Use the convention of [the Fejér reduction](difference-current-fejer.md). Fix $b=2$, let $\Psi=\tau_{-5}\theta_b$, put $D_a=H-Q_a/(2a^3\gamma_a)$, and write $J_a(k)=j_{D_a}(k)$. The fixed height $h(k)$ satisfies

\[
\mathcal D_a h(k)=(I-\Psi(k))J_a(k),
\qquad \mathcal D_a=i[D_a,\cdot].
\tag{1}
\]

The flow and $\Psi$ commute. For $0<\rho<1$, define

\[
J_{a,\rho}(k)=(1-\rho)(I-\rho\Psi(k))^{-1}J_a(k),
\qquad
b_\rho(k)=\rho(I-\rho\Psi(k))^{-1}h(k).
\tag{2}
\]

The geometric series converges in the graph norm in (1), at every fixed parameter. Hence

\[
\boxed{J_a-J_{a,\rho}=\mathcal D_a b_\rho.}
\tag{3}
\]

The primitive is independent of $a$. Let

\[
b_n=\frac1n\sum_{r=0}^{n-2}(n-1-r)\Psi^r h,
\qquad b_1=0.
\]

Its exact convex-mixture representation is

\[
\boxed{
b_\rho=\sum_{n\geq1}p_n(\rho)b_n,
\qquad p_n(\rho)=(1-\rho)^2n\rho^{n-1},
\qquad \sum_{n\geq1}p_n(\rho)=1.
}
\tag{4}
\]

Indeed, the coefficient of $\Psi^r h$ in the sum is
$(1-\rho)^2\sum_{n\geq r+2}(n-1-r)\rho^{n-1}=\rho^{r+1}$.
The [proved triangular estimate](fixed-carrier-current-bound.md) and convexity of squared Hilbert norm therefore give, with $\varepsilon=1-\rho$,

\[
\boxed{
\|b_\rho(k)\|^2
\leq C\left(\varepsilon^{-5/3}+|k|^2\varepsilon^{-2}\right).
}
\tag{5}
\]

Here one uses $\sum_n p_n n^q\leq C_q\varepsilon^{-q}$ for $q=5/3,2$. The constant is fixed by $b$, and is independent of the target charge $a$.

## Positive current response

Let $\mu_{a,k}$ be the finite positive spectral measure of the unitary $\Psi(k)$ in $J_a(k)$. Define

\[
\begin{aligned}
\mathscr P_a(k,\rho)
&=\operatorname{Re}\langle J_a(k),
(I+\rho\Psi(k))(I-\rho\Psi(k))^{-1}J_a(k)\rangle\\
&=\int_{-\pi}^{\pi}
\frac{1-\rho^2}{|1-\rho e^{i\vartheta}|^2}
\,\mu_{a,k}(d\vartheta)\geq0.
\end{aligned}
\tag{6}
\]

No absolute continuity or symmetry of $\mu_{a,k}$ is needed. Direct spectral calculus gives

\[
\boxed{
\|J_{a,\rho}(k)\|^2
=\frac{1-\rho}{1+\rho}\mathscr P_a(k,\rho).
}
\tag{7}
\]

Thus a bound on (6) controls the actual averaged current without cancellation at zeros of a finite averaging kernel. A uniform bound on (6) near $\rho=1$ is comparable to an all-iteration Fejér bound; requiring it only on a specified sequence is a different, weaker task than proving such a uniform statement.

## The physical critical scale

Let $R_{D_a}(k,s)$ be the normalized spin resolvent under the difference flow, with microscopic Laplace parameter $s>0$. The positive current variational inequality and (3) give

\[
0\leq1-s\operatorname{Re}R_{D_a}(k,s)
\leq4|e^{-ik}-1|^2
\left[\|b_\rho(k)\|^2+s^{-2}\|J_{a,\rho}(k)\|^2\right].
\tag{8}
\]

Choose a diagonal $a=a_\delta$ already satisfying the quantum-to-classical matching condition of [the conditional profile theorem](kpz-profile-reduction.md), and set

\[
k=\delta^2p,\qquad s=\delta^3z,\qquad
\varepsilon_\delta=1-\rho_\delta=\frac{\delta^2}{L_\delta}.
\tag{9}
\]

For fixed $P,z>0$, equations (5), (7), and (8) imply uniformly for $|p|\leq P$,

\[
\boxed{
1-\delta^3z\operatorname{Re}R_{D_{a_\delta}}(\delta^2p,\delta^3z)
\leq C_{P,z}\left[
\delta^{2/3}L_\delta^{5/3}
+\delta^4L_\delta^2
+\frac{\mathscr P_{a_\delta}(\delta^2p,\rho_\delta)}{L_\delta}
\right].
}
\tag{10}
\]

Consequently a sufficient selected-scale condition is

\[
1\ll L_\delta\ll\delta^{-2/5},
\qquad
\sup_{|p|\leq P}
\mathscr P_{a_\delta}(\delta^2p,1-\delta^2/L_\delta)
=o(L_\delta)
\tag{11}
\]

for every finite $P$. The resolvent comparison then follows by the exact commuting-flow inequality. Neither a bound for every iteration number nor a limit taken at fixed $a$ is required. The same diagonal must satisfy both (11) and the separate quantum-to-classical matching.

## Momentum integration is sufficient

Uniformity in $p$ in (11) can be relaxed. Take a Schwartz packet $g$ whose Fourier transform is smooth and compactly supported in $[-P,P]$. In its direct-integral norm the left side of (10) is integrated against $|\widehat g(p)|^2dp/(2\pi)$. Retaining the factor $p^2$ from $|e^{-i\delta^2p}-1|^2\leq\delta^4p^2$ shows that it suffices to prove

\[
\boxed{
\frac1{L_\delta}\int_{-P}^{P}
p^2|\widehat g(p)|^2
\mathscr P_{a_\delta}(\delta^2p,1-\delta^2/L_\delta)\,dp
\longrightarrow0.
}
\tag{12}
\]

The two primitive terms still vanish when $L_\delta\ll\delta^{-2/5}$. Packets with compact Fourier support form a dense subset of the physical one-spin packet space. The normalized resolvents and the difference-flow defect operator have uniformly bounded norm, so approximation extends the conclusion to every Schwartz packet; no bound on the unaveraged current response outside the compact momentum set is needed. Polarization and the commuting-flow comparison then give the bilinear corner hypothesis.

Equation (12) is a positive averaged target suited to the original weak topology. The logarithmic obstruction to a global Fejér constant in [the discrete-current-map note](discrete-current-map.md) does not provide this upper bound. The exact source cancellation and static charge contacts likewise do not determine its value.

## A restriction on using a late kinetic regime

The proved primitive term in (10) restricts the effective iteration length $n_\delta=\varepsilon_\delta^{-1}$ to $n_\delta\ll\delta^{-12/5}$. If a proposed current estimate is only available for $n_\delta\gg a_\delta^4$, these two sufficient requirements can overlap only when

\[
a_\delta=o(\delta^{-3/5}),
\qquad\text{equivalently}\qquad
\xi_\delta=\delta a_\delta=o(\delta^{2/5}).
\tag{13}
\]

The $a^4$ crossover itself remains a conditional kinetic prediction. Equation (13) is only the arithmetic of combining that proposed regime with the present primitive bound. It neither proves incompatibility of every possible matching diagonal nor gives a lower bound on the actual difference-flow defect. It explains why a late-scale current estimate would still need an appropriate uniform quantum-to-classical comparison or a better primitive estimate.
