# A conditional reduction to the selected Ishimori profile

Date: 2026-10-29. Status: synthesis of proved reductions and two explicitly unproved hypotheses, not independently reviewed. No numerical computation was performed.

The original XXX assertion follows from two concrete statements: a scalar resolvent comparison between the fundamental Hamiltonian and a selected giant-charge diagonal, and the stationary spin profile of the selected logarithmic index chain. The second statement concerns the actual index-spin two-point function; the [continuum packet reconstruction](continuum-spin-chain-packet.md) now justifies that observable identification at long wavelength.

Neither hypothesis is proved here. The purpose of this note is to give a complete implication with the order of limits and normalization fixed. In the conventions below, an index-chain KPZ length constant \(b\) gives the physical constant \(a=b/\sqrt[3]{3}\).

## Microscopic packet and calibrated family

For \(f\in\mathcal S(\mathbb R)\), use the Pauli packet

\[
X_\delta(f)=\delta\sum_{x\in\mathbb Z}f(\delta^2x)\sigma_x^z,
\qquad
\|X_\delta(f)\|_2^2\longrightarrow\|f\|_{L^2}^2.
\tag{1}
\]

Pauli normalization gives precisely the factor four in the input's spin correlation. Let the microscopic positive-sign Hamiltonian family be

\[
H_{\delta,a}^{\rm reg}
=\frac{Q_a(0)}{2\xi_\delta^3\gamma_a},
\qquad
\xi_\delta=\delta a,
\qquad
\gamma_a=\frac{4a^2-1}{3a^2}.
\tag{2}
\]

The allowed shifted auxiliary sizes are \(a=s+1/2\). At \(a=1\), \(Q_1(0)=2H\) and \(\gamma_1=1\), so (2) is exactly \(\delta^{-3}H\). For finite \(a\), these symbols denote the established infinite-volume charge derivations and their unitary groups, not bounded extensive operators.

For \(z>0\), write

\[
\begin{aligned}
\mathcal R_{\delta,H}(f,g;z)
&=\int_0^\infty e^{-zT}
\tau\!\left[X_\delta(f)^*\alpha_{T\delta^{-3}}X_\delta(g)\right]dT,\\
\mathcal R_{\delta,a}(f,g;z)
&=\int_0^\infty e^{-zT}
\tau\!\left[X_\delta(f)^*\alpha_T^{H_{\delta,a}^{\rm reg}}X_\delta(g)\right]dT.
\end{aligned}
\tag{3}
\]

Both forms are bounded by \(z^{-1}\|X_\delta(f)\|_2\|X_\delta(g)\|_2\). The [exact resolvent criterion](resolvent-criterion.md) identifies the required limiting forms with the original Schwartz-tested assertion; no microscopic moment convergence is required.

## What fixed-label matching already supplies

Let \(G_\xi\) be the centered rapidity Koopman group on the physical Gaussian noise, with the convention in [the stationary quantum tangent theorem](stationary-quantum-tangent.md). At every fixed \(\xi>0\), that theorem and the [finite-spin calibration](boundary-charge-dispersion.md) prove

\[
\mathcal R_{\delta,a}(f,g;z)
\longrightarrow
\mathcal R_\xi^{\rm reg}(f,g;z)
:=\int_0^\infty e^{-zT}
\mathbb E\!\left[
\overline{W(f)}\,G_\xi\!\left(-\frac{3T}{8\xi^2}\right)W(g)
\right]dT
\tag{4}
\]

whenever \(\delta a\to\xi\). The convergence is proved before the small-label limit.

There exists a choice of allowed \(a=a(\delta)\) for all sufficiently small \(\delta\), with

\[
a(\delta)\longrightarrow\infty,
\qquad
\xi_\delta=\delta a(\delta)\longrightarrow0,
\tag{5}
\]

such that

\[
\mathcal R_{\delta,a(\delta)}(f,g;z)
-\mathcal R_{\xi_\delta}^{\rm reg}(f,g;z)
\longrightarrow0
\tag{6}
\]

for all Schwartz packets and positive \(z\). This is the slow-diagonal selection in [the temporal-flow note](regularized-time-lax.md). To obtain it, choose a decreasing sequence of fixed labels, apply (4) to the first finitely many members of a countable dense packet/frequency family, and then lower the microscopic spacing threshold at each stage. Auxiliary rounding is included in the fixed-label limit. Strong continuity of Brownian dilation and of the group handles the small rounding change of the limiting label. The resolvent norm bound extends the conclusion from the dense family.

The choice can be made for every small \(\delta\), rather than only a subsequence. The original selection argument supplies no rate. A subsequent [spatial-channel comparison](spatial-channel-comparison.md), combined with [growing-time cut-chain matching](growing-spin-classical-comparison.md), now gives an explicit sufficient choice. Put

\[
N_\delta^{\rm target}=[\log\log\log(1/\delta)]^{1/16},
\qquad
a_\delta=\operatorname{round}_{\{1,3/2,2,\ldots\}}
\sqrt{\frac{3}{4\delta^2N_\delta^{\rm target}}+\frac14}.
\tag{6a}
\]

Use the actual index length $N_\delta=\delta^{-2}/(4\chi_{a_\delta})$, where $\chi_a=(a^2-1/4)/3$. This length is asymptotic to $N_\delta^{\rm target}$, and (5)–(6) hold for every sufficiently small $\delta$. The estimates establish physical-source reconstruction as well as the calibrated charge clock on this path. The iterated logarithm is only a conservative sufficient choice; it is not a transport prediction. Neither the original selection nor this quantitative construction proves the following comparison with the fundamental Hamiltonian.

**Corner hypothesis.** For one diagonal satisfying (5)–(6),

\[
\boxed{
\mathcal R_{\delta,H}(f,g;z)
-\mathcal R_{\delta,a(\delta)}(f,g;z)
\longrightarrow0
}
\tag{7}
\]

for every \(f,g\in\mathcal S\) and \(z>0\).

The uniform dressed-energy match and the centered initial-current form are established input to (7). They do not prove (7). The divergence of the cylinder generators also does not disprove this scalar resolvent comparison.

Separate pointwise results at fixed auxiliary size and fixed positive label need not admit a common diagonal. In particular, proving freezing for each fixed \(a\) would not by itself establish (7) on the diagonal selected in (6). Its parameter dependence has to be controlled on one compatible path.

## Selected index chain and its profile hypothesis

At \(\xi=1\), define the sequential cut variables

\[
n_j(u)=N_{1,0}\!\left(\mathcal T_{1,0}^{,j}W;u\right),
\qquad j\in\mathbb Z.
\]

Their one-cut law is product uniform measure on \((S^2)^{\mathbb Z}\). Under the actual group \(G_1(t)\), their trajectories satisfy

\[
\boxed{
\dot n_j
=n_j\times\left[
\frac{n_{j+1}}{1+n_j\cdot n_{j+1}}
+\frac{n_{j-1}}{1+n_{j-1}\cdot n_j}
\right].
}
\tag{8}
\]

The [sequential-flow construction](sequential-ishimori-flow.md) fixes this stationary realization and proves the necessary noncollision statement. The [carrier reconstruction](sequential-carrier-reconstruction.md) makes the bilateral cut algebra reducing for the time group, so this realization is a deterministic measure-preserving flow of the initial iid index configuration. No uniqueness claim among all infinite-chain solutions at the critical Gibbs endpoint is needed below.

Let

\[
c_{\rm I}(r,t)=3\mathbb E[n_r^z(u,t)n_0^z(u,0)].
\tag{9}
\]

Spatial stationarity makes this independent of \(u\). The factor three normalizes the one-cut variance \(1/3\). Compression of the commuting index shift and time group onto the span of \(n_j^z\) gives a Fourier multiplier of modulus at most one. This is sufficient for packet and Schwartz-test limits, without assuming summability or nonnegativity of \(c_{\rm I}\). Spin reversal gives the corresponding even-time two-point function.

**Index-profile hypothesis.** There is a single \(b\in(0,\infty)\) such that, for every complex Schwartz test,

\[
\boxed{
\sum_{r\in\mathbb Z}c_{\rm I}(r,t)
\varphi\!\left(\frac{r}{bt^{2/3}}\right)
\longrightarrow
\int_{\mathbb R}f_{\rm KPZ}(u)\varphi(u)\,du
\qquad(t\to+\infty).
}
\tag{10}
\]

The function \(f_{\rm KPZ}\) is exactly the variance-one profile in the authoritative input. Equation (10) is an unproved hypothesis about this selected chain, not an inference from its integrability or its Ablowitz–Ladik coordinates. The primary classical-spin literature reports strong numerical evidence for the related stationary profile, rather than a microscopic limit theorem; see [Das–Kulkarni–Spohn–Dhar](https://arxiv.org/abs/1906.02760) and [Krajnik–Prosen](https://arxiv.org/abs/1909.03799).

The [critical ring theorem](critical-ring-limit.md) now gives an exact finite-periodic realization of this hypothesis. At each fixed time and spatial scale, its Schwartz-tested spin correlation is the thermodynamic limit of the periodic iid-spin correlation. Thus (10) is equivalently the ordered large-volume-then-large-time asymptotic of the explicit [periodic spin spectral measure](periodic-spin-spectral-measure.md) or [Potapov stationary integral](potapov-spin-ensemble.md). Identifying the periodic thermodynamic limit with the selected flow no longer requires an additional hypothesis. No convergence rate uniform in growing time is asserted.

## Why the physical observable reduces to this spin profile

The transformation index \(j\) is not the original spatial coordinate. Their relation at long wavelength is a theorem, not a relabeling. The [continuum Euler result](continuum-carrier-drift.md) gives the mean discrete-transform velocity

\[
v_\xi=\frac{4\xi^2}{3}.
\tag{11}
\]

The [packet reconstruction](continuum-spin-chain-packet.md) uses the exact cut-current variance and the continuity Ward identity to prove that, at \(\xi=1\),

\[
W(f_\eta)
-2\sum_{j\in\mathbb Z} f_\eta(-v_1j)n_j^z(0)
\longrightarrow0\quad\hbox{in }L^2,
\qquad
f_\eta(u)=\eta f(\eta^2u),
\quad \eta\downarrow0.
\tag{12}
\]

Here \(v_1=4/3\). The minus sign is required by the backward spatial coordinate: positive transformation indices probe the input past. Both sides have limiting squared norm \(\|f\|_2^2\). Applying the time group preserves the error in (12), so this reconstruction is uniform over all time parameters, including any diverging time sequence. It extends to the normalized two-point Schwartz topology by the bounded Fourier multipliers.

The exact Brownian dilation gives

\[
G_\xi\!\left(-\frac{3T}{8\xi^2}\right)
\quad\longleftrightarrow\quad
G_1\!\left(-\frac{3T}{8\xi^3}\right)
\quad\text{on the packets }f_\xi.
\tag{13}
\]

Equation (12) therefore converts the small-label regularized correlation to the index-chain correlation at index wavelength \((v_1\xi^2)^{-1}\) and time \(-3T/(8\xi^3)\). The physical length associated with the hypothesized index scale is

\[
\begin{aligned}
v_\xi\,b\left(\frac{3T}{8\xi^3}\right)^{2/3}
&=b\frac43\left(\frac38\right)^{2/3}T^{2/3}\\
&=\frac b{\sqrt[3]{3}}T^{2/3}.
\end{aligned}
\tag{14}
\]

Negative time causes no change to the two-point scaling by the stated symmetry. The spatial reflection in (12) leaves the even target profile unchanged. Thus (10) implies the desired regularized continuum covariance and Laplace-resolvent limits, with \(a=b/\sqrt[3]{3}\). Dominated convergence in \(T\) uses the packet norm bound; no second-moment convergence is introduced.

## Conditional implication for the original question

Assume (7) and (10). The triangle inequality, the selected-diagonal matching (6), and the regularized limit derived from (12)–(14) identify the limiting form \(\mathcal R_{\delta,H}\) for every packet pair and \(z>0\). Density extends packet products to the momentum-averaged tests of [the exact resolvent criterion](resolvent-criterion.md). That criterion then returns the original physical-time Schwartz limit.

Consequently,

\[
\boxed{
\text{corner hypothesis (7) and index-profile hypothesis (10)}
\Longrightarrow
\text{the input assertion with }a=b/\sqrt[3]{3}.
}
\tag{15}
\]

Both hypotheses are substantive. The derived microscopic moment bounds and finite-momentum deficits do not imply either of them.

## A sufficient spectral test for the corner

The charges commute. Let \(L_{\delta,H}\) and \(L_{\delta,a}\) be their self-adjoint Liouvillians in the convention \(e^{iTL}\), and put

\[
\Delta_{\delta,a}=L_{\delta,H}-L_{\delta,a}.
\]

For a packet \(X=X_\delta(g)\), define the nonnegative defect

\[
\rho_{\delta,a}(g;z)
=\|X\|_2^2-z\operatorname{Re}
\langle X,(z-i\Delta_{\delta,a})^{-1}X\rangle.
\tag{16}
\]

Commutativity, Cauchy–Schwarz in the Laplace time integral, and unitarity give the exact estimate

\[
\boxed{
z\left|\mathcal R_{\delta,H}(f,g;z)
-\mathcal R_{\delta,a}(f,g;z)\right|
\leq\sqrt2\,\|X_\delta(f)\|_2
\sqrt{\rho_{\delta,a}(g;z)}.
}
\tag{17}
\]

Hence freezing of the difference flow in the sense \(\rho_{\delta,a(\delta)}\to0\) proves (7). The [joint-charge resolvent note](joint-charge-resolvent.md) expresses this defect through the actual difference-current response, and [the current Schur formulation](commuting-current-resolvent.md) isolates a positive finite-carrier remainder. Signed initial-current overlaps alone do not bound that positive remainder. This is a specific remaining dynamical estimate, rather than a generator-norm approximation being silently assumed.

## A quantitative sufficient current condition

The [moving-current reduction](difference-current-fejer.md) makes one sufficient estimate particularly explicit. Fix probe size \(b=2\), whose integer Euler drift is \(v_b=5\), and write

\[
\Psi=\tau_{-5}\theta_b,
\qquad
D_a=H-\frac{Q_a}{2a^3\gamma_a}.
\]

Let \(j_{D_a}(k)\) be its full spin-current fiber, and define

\[
J_{a,n}(k)=\frac1n\sum_{r=0}^{n-1}\Psi(k)^rj_{D_a}(k).
\tag{18}
\]

The corrected height \(h_b\) is independent of \(a\) and has the exact difference-current gauge. The [fixed-carrier estimate](fixed-carrier-current-bound.md), using [parity of the emitted source](parity-source-contraction.md), proves for its triangular primitive

\[
\boxed{
\|b_n^{\rm mov}(k)\|^2
\leq C_b\left(n^{5/3}+n^2|k|^2\right).
}
\tag{19}
\]

This is uniform in the shrinking momentum windows needed here. The remaining current estimate is

\[
\|J_{a,n}(k)\|^2\leq \frac{C_a}{n}.
\tag{20}
\]

It need only hold at the selected iteration and momentum scales for the following implication; an all-iteration estimate is a stronger sufficient hypothesis. Neither version is proved.

Take \(n_\delta\asymp\delta^{-2}L_\delta\) and \(|k|\leq P\delta^2\). The exact gauge, the positive current resolvent inequality and (19)–(20) give the uniform difference-flow defect bound

\[
\rho_{\delta,a_\delta}
\leq C_{P,z,b}\left[
\frac{C_{a_\delta}}{L_\delta}
+\delta^{2/3}L_\delta^{5/3}
+\delta^4L_\delta^2
\right]
\tag{21}
\]

on bounded momentum sets, in the corresponding normalized density fiber. Packet integration and the resolvent bound then handle the Schwartz tail. Consequently a valid selected-scale estimate (20) with

\[
C_{a_\delta}\ll L_\delta\ll\delta^{-2/5}
\]

would prove (7). Optimizing the first two terms gives a defect of order at most \(C_{a_\delta}^{5/8}\delta^{1/4}\), apart from the smaller momentum correction, when that choice lies in the valid current-estimate range.

There is a complementary necessary restriction on a global version of (20): [the discrete-current-map theorem](discrete-current-map.md) proves \(C_a\geq c_b\log a\) if one constant is required for every iteration number. Its proof probes intermediate \(a\)-dependent lags, so this lower bound is not automatically a restriction on an eventual or selected-scale estimate. It also supplies no upper bound. The exact [comoving dispersion](comoving-transfer-dispersion.md) helps diagnose which kinetic estimates might be relevant, but its conditional transport predictions are not used in (19)–(21).

An exponential average gives a useful weaker target in the required momentum-averaged topology. The [selected Poisson criterion](selected-current-poisson.md) uses the positive response \(\mathscr P_a(k,\rho)\) of the actual difference current under \(\Psi(k)\). With the same \(L_\delta\) window, it suffices that, for every packet whose Fourier transform has compact support,

\[
\frac1{L_\delta}\int p^2|\widehat g(p)|^2
\mathscr P_{a_\delta}(\delta^2p,1-\delta^2/L_\delta)\,dp
\longrightarrow0.
\tag{22}
\]

The exponential primitive has the same \(5/3\) cost because it is an exact convex mixture of the triangular primitives. Equation (22) requires neither a global Fejér constant nor a bound uniform at every momentum. It remains an unproved positive dynamical estimate. The [complete scalar-charge contact calculation](difference-current-contact-capacity.md) shows that the difference current has finite static contact capacity at every fixed \(a\), with order \(\log a\) growth as \(a\to\infty\). This removes the physical current's infinite-capacity obstruction at fixed \(a\), without supplying (22) or any dynamical upper bound.
