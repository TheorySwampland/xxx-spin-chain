# A positive power for the perpendicular current

Date: 2026-11-01. Status: positive-power theorem for the selected stationary chiral flow, obtained from cutoff-uniform pulse and tracking estimates; not independently reviewed. No numerical computation was performed.

The ordinary chiral Abel average of the Ishimori point current has a positive-power $L^2$ decay rate. The proof also gives a stronger absolute-source tail estimate: the Abel average of the magnitude of the high-amplitude current has a uniform power tail in its amplitude cutoff. This absolute estimate permits arbitrary bounded matrix coefficients inside the time integral.

The cutoff degree is uniform before the power exponents are chosen. The result therefore goes beyond substituting a power horizon into the earlier polynomial-shell theorem. It remains a classical point-current statement, without a claim about translation-summed susceptibility or the stationary KPZ profile.

## Compatible power scales

Work in unit clocks, and let

\[
g_j=\frac{n_j\times n_{j+1}}{1+n_j\cdot n_{j+1}},
\qquad G_j=|g_j|,
\qquad Q_\eta^B f=\eta\int_0^\infty e^{-\eta t}G_B(t)f\,dt.
\tag{1}
\]

The integral is first defined in $L^p$, $1<p<2$, or as a positive $L^1$ integral for nonnegative sources. A fixed nonunit clock changes constants and replaces $\eta$ by the corresponding dimensionless frequency.

The [power-cutoff pulse estimate](power-cutoff-pulse.md) proves a common source and pulse degree $m=64$ directly from the coordinate formulas. The [power-window tracking theorem](power-window-defect-tracking.md) proves an absolute finite local degree $D$, fixed independently of every power exponent and of the number of transfers. Choose

\[
0<a<\frac1{12(20+18D)},
\]

\[
\boxed{
k_0=a/4096,\qquad \beta=3k_0,\qquad
d_0=a,\quad f=2a,\quad k=16a,\quad \rho=3a/2.
}
\tag{2}
\]

The pulse domain uses the original margin $b_0=\epsilon^{k_0}$ and horizon $h_\epsilon=\epsilon^{1-a}$. The finer margin $\epsilon^k$, tracking window $O(\epsilon^{-f})$, and angular discard $\epsilon^{d_0}$ are used only in the proof of the return estimate. They do not change the pulse source.

The strict inequalities in the tracking theorem give, for the actual first-return roof of the same original pulse domain,

\[
\boxed{
\nu_n(\tau_n<\epsilon_n^{1-a})
\leq C\epsilon_n^{1+\rho},
\qquad \epsilon_n=2^{-n},\qquad \rho>a.
}
\tag{3}
\]

This bound includes original nonstrip and grazing entries, the slow-boundary collar, initial fine-gap defects, and later remote first failures through their actual flux. It uses the actual open-window spectral marker rather than periodic dynamics. In particular the fine cutoff contributes no factor to the original pulse degree $64k_0$.

## Absolute high-amplitude source

For a shell $E_n=\{\epsilon_n^{-1}\leq G_j<2\epsilon_n^{-1}\}$, apply the stationary pulse decomposition to the nonnegative source $G_j\mathbf1_{E_n}$. Its pulse uses precisely the same age rule and domain as the vector current. The pulse's integrated mark is its absolute impulse, so every positive roof estimate applies without modification.

The squared remainder norm on shell $n$ is bounded by

\[
C\left[
\epsilon_n^{k_0}
+\epsilon_n^{a-64k_0}
+\epsilon_n^{1-a-64k_0}
\right].
\tag{4}
\]

The first term is the original bad-exterior source. The other two terms are the backward residence bound for the late-age source, including the component that never has a finite past entry.

For the pulse, diagonal energy is at most $C\epsilon_n^{1-64k_0}\log(e/\epsilon_n)$. Split the inverse-roof energy at $h_n=\epsilon_n^{1-a}$. The long-roof contribution is bounded by the diagonal energy divided by $h_n$; on the short-roof event use $A_n^2/\tau_n\leq4\epsilon_n^{-1-a}$ and (3). Hence

\[
\int\frac{A_n^2}{\tau_n}\,d\nu_n
\leq C\left[
\epsilon_n^{a-64k_0}\log(e/\epsilon_n)
+\epsilon_n^{\rho-a}
\right].
\tag{5}
\]

The positive return inequality and the initial-overhang bound therefore give, uniformly in $0<\eta\leq1$,

\[
\begin{aligned}
\|Q_\eta^B p_n^{\rm abs}\|_2^2\leq C\big[
&\epsilon_n^{a-64k_0}\log(e/\epsilon_n)
+\epsilon_n^{\rho-a}\\
&+\epsilon_n^{1-64k_0}\log(e/\epsilon_n)
+\epsilon_n^{2-a-64k_0}\big].
\end{aligned}
\tag{6}
\]

No sign cancellation is used in (4)–(6). Under (2), all exponents other than $k_0$ are strictly larger than $k_0$. Logs can be absorbed in that strict gap. With

\[
\boxed{\theta=k_0/2=a/8192>0,}
\tag{7}
\]

each shell's total averaged nonnegative source has $L^2$ norm at most $C\epsilon_n^\theta$. Summing the geometric shell tail proves

\[
\boxed{
\sup_{0<\eta\leq1}
\left\|Q_\eta^B\left(G_j\mathbf1_{\{G_j>R\}}\right)\right\|_2
\leq C R^{-\theta},\qquad R\geq R_0.
}
\tag{8}
\]

For a cutoff inside a dyadic shell, positivity bounds it by the adjacent complete shell tail. Monotone convergence identifies the sum with the actual positive time integral. Constants can be increased to cover every $R\geq1$. Spatial stationarity makes them uniform in $j$.

In particular

\[
\boxed{
\sup_{0<\eta\leq1}\|Q_\eta^BG_j\|_2<\infty.
}
\tag{9}
\]

This follows by adding the bounded source below one fixed cutoff to (8). The nonzero mean of $G_j$ prevents a decay-to-zero conclusion for (9); only the signed vector current has the decay below.

There is also uniform higher integrability. Set $Z_\eta=Q_\eta^BG_j$. The low-source part is at most $R$, so $Z_\eta>2R$ forces its high-source part to exceed $R$. Markov's inequality and (8) give

\[
\sup_{0<\eta\leq1}\mathbb P(Z_\eta>2R)
\leq C R^{-2-2\theta}.
\]

Layer integration therefore proves

\[
\boxed{
\sup_{0<\eta\leq1}\|Q_\eta^BG_j\|_{2+\delta}<\infty,
\qquad 0<\delta<2\theta.
}
\tag{9a}
\]

At the endpoint the displayed tail proves a weak $L^{2+2\theta}$ bound; a strong endpoint moment is not asserted. The same strong moments hold for $Q_\eta^Bg_j$ by pointwise domination.

## Bounded matrix coefficient

Let $K_t(\omega)$ be any measurable matrix or linear map with operator norm at most one. It need not be independent of the spins or adapted to a time filtration. Pointwise triangle inequality gives

\[
\left|
\eta\int_0^\infty e^{-\eta t}K_t(\omega)
G_B(t)\left(g_j\mathbf1_{\{G_j>R\}}\right)(\omega)\,dt
\right|
\leq Q_\eta^B\left(G_j\mathbf1_{\{G_j>R\}}\right)(\omega).
\]

Consequently the $L^2$ norm of the left side is at most $CR^{-\theta}$, uniformly in $\eta\leq1$ and in the chosen coefficient. This includes an arbitrary bounded configuration-dependent source coefficient and a retained unitary frame inside the integral. The argument bounds the high-amplitude contribution; it does not evaluate the remaining low-amplitude frame dynamics.

## Positive-power Abel decay

Put $F_\eta=Q_\eta^Bg_j$ and $H_{\eta,R}=Q_\eta^B(g_j\mathbf1_{\{G_j>R\}})$. Positivity and (8) imply $\|H_{\eta,R}\|_2\leq CR^{-\theta}$. The complementary source has magnitude at most $R$, so its Abel average is pointwise bounded by $R$. On $|F_\eta|>2R$, one therefore has $|F_\eta|\leq2|H_{\eta,R}|$. For $1<p<2$,

\[
\boxed{
\|F_\eta\|_2^2
\leq(2R)^{2-p}\|F_\eta\|_p^p+CR^{-2\theta}.
}
\tag{10}
\]

The previously proved [ordinary-current estimate](quantitative-cross-current.md) is

\[
\|F_\eta\|_p
\leq C_p\eta^{\xi_p}\log(e/\eta)^{1/4},
\qquad \xi_p=\frac{2-p}{28-10p}.
\tag{11}
\]

Balancing the two terms in (10), with

\[
R=\eta^{-p\xi_p/(2-p+2\theta)}
[\log(e/\eta)]^{-p/[4(2-p+2\theta)]},
\]

proves

\[
\boxed{
\|Q_\eta^Bg_j\|_2
\leq C_p\eta^{\gamma_p}
[\log(e/\eta)]^{\lambda_p},
\quad
\gamma_p=\frac{p\xi_p\theta}{2-p+2\theta}>0,
\quad
\lambda_p=\frac{p\theta}{4(2-p+2\theta)}.
}
\tag{12}
\]

In particular $p=3/2$ gives

\[
\boxed{
\gamma_{3/2}=\frac{3\theta}{26(1+4\theta)},
\qquad
\lambda_{3/2}=\frac{3\theta}{4(1+4\theta)}.
}
\tag{13}
\]

Any strictly smaller exponent than $\gamma_p$ is a pure power bound, with its logarithm absorbed in the constant. For example (13) gives an explicit choice

\[
\boxed{
\|Q_\eta^Bg_j\|_2\leq C\eta^{\gamma_0},
\qquad
\gamma_0=\frac{3\theta}{52(1+4\theta)}>0,
\qquad0<\eta\leq1.
}
\tag{14}
\]

Here $\theta$ is determined by a fixed finite algebraic degree in the local dynamics. It is independent of $\eta$; the proof does not send a cutoff exponent to zero as $\eta$ decreases.

## Optimization of the interpolation exponent

The best exponent supplied by (10)–(11), for this fixed tail exponent $\theta$, is obtained by putting $x=2-p$ and maximizing

\[
\gamma(x)=\frac{\theta(2-x)x}{(8+10x)(x+2\theta)},
\qquad0<x<1.
\]

Its unique interior maximizer solves

\[
(28+20\theta)x^2+32\theta x-32\theta=0.
\]

Thus

\[
\boxed{
x_*=
\frac{2\sqrt{14\theta(1+\theta)}-4\theta}{7+5\theta},
\qquad p_*=2-x_*,
\qquad \gamma_* =\gamma(x_*).
}
\tag{15}
\]

The bound (12) holds at this fixed $p_*$, and every smaller pure exponent is admissible. As $\theta\downarrow0$, $\gamma_*\sim\theta/4$. This optimizes the interpolation step, not the underlying dynamical exponent; the deliberately small scale hierarchy (2) has not been optimized.

## Ordinary time average

The same power applies to the Cesàro average. With $Y=Q_{1/T}^Bg_j$, integrate the $L^p$ resolvent equation $g_j=Y-TBY$ to obtain

\[
\left\|\frac1T\int_0^T G_B(t)g_j\,dt\right\|_2
\leq3\|Y\|_2.
\]

The right side is finite by (8)–(9), so this identity also identifies the actual current integral in $L^2$. In particular

\[
\boxed{
\left\|\frac1T\int_0^T G_B(t)g_j\,dt\right\|_2
\leq C T^{-\gamma_0},\qquad T\geq1,
}
\tag{16}
\]

with the refined exponent and logarithm from (12) available as well. The new input is the cutoff-uniform return theorem and the absolute high-source estimate, not a change of the stationary current or an assumed cancellation between successive pulses.
