# Exact current-level crossing intensity in the selected hierarchy

Date: 2026-11-01. Status: stationary crossing measure and finite-excursion bounds for the actual selected chain, not independently reviewed. No numerical computation was performed.

The rate at which the actual chiral trajectory enters a high-current region is explicitly computable. For current level $R$, its upcrossing intensity is $\kappa\pi R/[4(1+R^2)]$. The same rate holds under the Ishimori flow and every mixed time direction. The entry law also retains the exterior-spin bias rather than replacing the exit state of one encounter by a fresh iid configuration.

The occupation-to-entry ratio gives an $O(R^{-1})$ upper bound on the mean duration of finite high-current excursions and a uniform first-moment bound on a dyadic-band current pulse. It does not bound pulse second moments or correlations between successive encounters. Those remain necessary to transfer the stopped smoothing estimate in [the encounter calculation](stopped-chiral-current.md) to the full Abel current.

## Conditional velocity law

At one bond put

\[
e=-\log\frac{1+n_0\cdot n_1}{2},
\qquad \beta=|g_0|=\sqrt{e^e-1}.
\]

Under product equilibrium, $e$ has density $e^{-r}dr$ on $r>0$ and $\mathbb P(\beta>R)=(1+R^2)^{-1}$. The exact exterior transversality in [the two-time energy note](two-time-energy-toda.md) says

\[
\mathsf Be+i\mathsf Ae
=\kappa\beta\,\overline Z,
\qquad Z=\zeta_R-\zeta_L,
\tag{1}
\]

where, conditional on the retained pair, the two exterior tangent variables are independent and have density $[\pi(1+|z|^2)^2]^{-1}$. The law of $Z$ is independent of the retained pair and is rotationally symmetric in the complex plane.

One real component $X$ of either $\zeta$ has density and distribution function

\[
p_X(x)=\frac1{2(1+x^2)^{3/2}},
\qquad
F_X(x)=\frac12+\frac{x}{2\sqrt{1+x^2}}.
\tag{2}
\]

For independent copies $X,Y$, the elementary identity

\[
\mathbb E|X-Y|=2\int_{\mathbb R}F_X(x)(1-F_X(x))\,dx
\]

gives

\[
\boxed{
\mathbb E|\operatorname{Re}Z|=\frac\pi2,
\qquad
\mathbb E(\operatorname{Re}Z)_+=\frac\pi4.
}
\tag{3}
\]

Indeed $F_X(1-F_X)=1/[4(1+x^2)]$. By planar rotational symmetry, (3) is unchanged for every real unit linear combination of $\operatorname{Re}Z$ and $\operatorname{Im}Z$. In particular all selected mixed flows $\cos\theta\,\mathsf A+\sin\theta\,\mathsf B$ have the same conditional absolute energy-velocity law.

## Crossing measure

Let $N_r^+(T)$ count upcrossings of the energy level $e=r$ by the actual chiral path on $0<t<T$. The coordinate paths are smooth on compact intervals almost surely. The one-dimensional coarea formula gives, for every nonnegative compactly supported test $\psi$,

\[
\int_0^\infty\psi(r)N_r^+(T)\,dr
=\int_0^T\psi(e(t))(\mathsf Be(t))_+\,dt.
\tag{4}
\]

This equality holds for the level-counting measure; exceptional tangencies do not affect it. The derivative has finite first moment by (1) and (3), so stationarity and Tonelli apply. Conditioning on the retained bond yields

\[
\boxed{
\mathbb E\int\psi(r)N_r^+(T)\,dr
=T\int_0^\infty\psi(r)
\frac{\kappa\pi}{4}\,e^{-r}\sqrt{e^r-1}\,dr.
}
\tag{5}
\]

Thus the upcrossing intensity is the displayed continuous density for almost every energy level. The downcrossing intensity is identical. Equation (5), which is the level-integrated statement needed for cutoff arguments, does not require an additional pointwise Rice regularity theorem.

Changing from energy level to current level, $r=\log(1+R^2)$, preserves each crossing count. Consequently for almost every $R>0$ the actual upcrossing and downcrossing intensities are

\[
\boxed{
\lambda_R^+=\lambda_R^-
=\frac{\kappa\pi R}{4(1+R^2)}.
}
\tag{6}
\]

The intensity of the current-level crossing measure itself is obtained by integrating the right side of (6) against $dR$. In particular the rate of entry into $\{\beta>R\}$ is asymptotic to $\kappa\pi/(4R)$. The same formulas hold for $\mathsf A$ and every mixed time direction, by the last observation after (3). They are statements about the full selected chain, with no frozen-exterior approximation.

## The biased state at entry

The coarea calculation also identifies the entry law. In its level-integrated form, for a nonnegative measurable observable $H$ of the instantaneous full spin configuration,

\[
\mathbb E\sum_{t\in\mathrm{Up}_r\cap(0,T)}H(n(t))
=T e^{-r}\kappa\sqrt{e^r-1}\,
\mathbb E\bigl[(\operatorname{Re}Z)_+H\mid e=r\bigr]
\tag{7}
\]

for almost every $r$. This follows first for bounded cylinder $H$ by the same coarea identity, then for nonnegative measurable $H$ by approximation. Dividing by the intensity in (5) shows that the exterior variables at an upcrossing carry the normalized weight $4(\operatorname{Re}Z)_+/\pi$ relative to the conditional equilibrium law.

The retained pair's orientation law is unchanged, because the conditional normalization in (3) is independent of that pair. The exterior variables are changed and are not fresh independent draws after weighting. This distinction matters when continuing one scattering encounter into another.

There is a simple angular consequence. Write $Z=re^{i\psi}$. At an upcrossing, its angle has density

\[
\boxed{\frac12(\cos\psi)_+\,d\psi,}
\tag{8}
\]

independent of its size-biased radius. Thus the probability that the chiral energy velocity is within a fraction $\epsilon$ of a tangency relative to the full two-time energy gradient is

\[
\boxed{
\mathbb P_{\rm entry}(0<\cos\psi<\epsilon)
=1-\sqrt{1-\epsilon^2}
=\frac{\epsilon^2}{2}+O(\epsilon^4).
}
\tag{9}
\]

This is a crossing-angle bias, not a bound on the later cylindrical resonance or on return probabilities.

## Finite-excursion duration

Fix a level for which (6) holds. The stationary open time set $\{t:\beta(t)>R\}$ is a union of excursions. Apart from a possible component equal to the entire real line, its components are finite almost surely: a stationary collection of unbounded half-line components would have only finitely many endpoints on the whole line, hence zero endpoint intensity and no such endpoints almost surely.

Let $\mathbb E_R^{\rm in}$ denote the distribution seen at an upcrossing, and $L_R$ the length of its finite excursion. Let

\[
\pi_R=\mathbb P(\beta(t)>R\text{ for every }t\in\mathbb R).
\]

Counting occupied time by its entering excursion, or equivalently integrating interval lengths and using stationarity, gives

\[
\lambda_R^+\mathbb E_R^{\rm in}L_R
=\frac1{1+R^2}-\pi_R.
\tag{10}
\]

Therefore

\[
\boxed{
\mathbb E_R^{\rm in}L_R
\leq\frac4{\kappa\pi R}.
}
\tag{11}
\]

No assertion that $\pi_R=0$ is needed. Equality in (11) would require excluding that permanently-above-level invariant component. The argument supplies only a mean length; it does not turn the entries into a renewal process.

## A dyadic-band pulse bound

For the bounded band $R<\beta<2R$, entries occur either at an upcrossing of $R$ or a downcrossing of $2R$. Its total entry intensity and occupation probability are

\[
\lambda_{[R,2R]}
=\frac{\kappa\pi}{4}
\left[\frac R{1+R^2}+\frac{2R}{1+4R^2}\right],
\]

\[
p_{[R,2R]}
=\frac1{1+R^2}-\frac1{1+4R^2}.
\]

The same finite-excursion argument gives

\[
\boxed{
\mathbb E_{[R,2R]}^{\rm in}L
\leq\frac{4R}{\kappa\pi(1+2R^2)}.
}
\tag{12}
\]

More directly, count the absolute current accumulated in these excursions. Since $\beta\leq2R$ inside the band,

\[
\mathbb E_{[R,2R]}^{\rm in}
\left|\int_{\rm excursion}g_0(t)\,dt\right|
\leq\frac{\mathbb E[\beta\mathbf1_{\{R<\beta<2R\}}]}
{\lambda_{[R,2R]}}.
\tag{13}
\]

The numerator is evaluated from the exact radial density:

\[
\mathbb E[\beta\mathbf1_{\{R<\beta<2R\}}]
=\left[\arctan r-\frac r{1+r^2}\right]_{R}^{2R}.
\]

Thus the right side of (13) tends to $8/(3\kappa\pi)$ as $R\to\infty$. In particular the mean absolute vector-current pulse per finite dyadic-band encounter is uniformly bounded at large current. This is an actual positive first-moment bound, without a claim of cancellation of the vector's direction.

The missing estimate for the full Abel current is stronger. Neither the crossing intensity nor the first pulse moment controls pulse second moments, correlations among different encounters, the permanently trapped component, or the distribution after singularity transfer. The [stopped growing-time estimate](stopped-chiral-current.md) gives a genuine second-moment gain during a controlled first encounter; (6)–(13) identify the full-chain entry rate and bias with which such an estimate would have to be combined. Their combination has not yet proved $Q_\eta g_0\in L^2$ for the actual infinite chain, let alone the KPZ-scale complementary response.
