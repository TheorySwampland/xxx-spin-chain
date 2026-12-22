# Adopted current-spectrum baseline

Date: 2026-11-01. Status: integration of the later research-atlas-cache attempt at Owner's direction. Its results are adopted as starting inputs with their stated scope, without repeating their proofs. The source directory remains read-only. This record distinguishes those inherited results from new derivations in this unit.

## Source

The input guide now designates [research-atlas-cache, attempt `20261030-current-spectrum`, commit `e2eebb6`](https://github.com/TheorySwampland/research-atlas-cache/tree/e2eebb6e4c082f76f1e357648eac7e90867335c5/problem/0098-xxx-stationary-kpz-scaling/attempt/20261030-current-spectrum) as prior research to use directly. Its [report](https://github.com/TheorySwampland/research-atlas-cache/blob/e2eebb6e4c082f76f1e357648eac7e90867335c5/problem/0098-xxx-stationary-kpz-scaling/attempt/20261030-current-spectrum/output/report.md) starts from this unit's commit `7b7fd2f`. The local source is `$HOME/Project/Research/research-atlas-cache/problem/0098-xxx-stationary-kpz-scaling/attempt/20261030-current-spectrum/`.

The source concludes that the fixed XXX stationary two-point conjecture is unresolved. Its complete batch awaits independent review. No new literature status or proof of the final profile is inferred from the import.

## Microscopic transport and difference current

The [pointwise transport theorem](https://github.com/TheorySwampland/research-atlas-cache/blob/e2eebb6e4c082f76f1e357648eac7e90867335c5/problem/0098-xxx-stationary-kpz-scaling/attempt/20261030-current-spectrum/work/pointwise-transport.md) combines the existing lower and upper physical-current responses at two frequencies. It proves

\[
\boxed{M_2(t)\geq c t^{5/7}(\log t)^{-1/4}}
\tag{1}
\]

at every sufficiently large time. This complements the stronger dyadic-average lower bound $cT^{8/7}(\log T)^{-1/7}$ and the pointwise upper bound $Ct^{12/7}$. A constructed positive spectral countermodel shows that these scalar response inputs alone cannot yield a larger universal pointwise power than $5/7$. The countermodel is not an XXX dynamics.

The [Pauli-weight absorption theorem](https://github.com/TheorySwampland/research-atlas-cache/blob/e2eebb6e4c082f76f1e357648eac7e90867335c5/problem/0098-xxx-stationary-kpz-scaling/attempt/20261030-current-spectrum/work/pauli-weight-absorption.md) retains the complete source and overlap sector. Its [uniform-target version](https://github.com/TheorySwampland/research-atlas-cache/blob/e2eebb6e4c082f76f1e357648eac7e90867335c5/problem/0098-xxx-stationary-kpz-scaling/attempt/20261030-current-spectrum/work/uniform-target-response.md) gives, for $D_a=H-K_a$ and $h_a=1+\log(2a)$,

\[
\boxed{zG_{D_a}(0,z)\leq C\min\{1,a^{48/17}h_a^4z^{6/17}\}.}
\tag{2}
\]

At nonzero physical momentum a conservative additional term is $Ca^8h_a^8k^2$. The corresponding integrated susceptibility-current variance is bounded by

\[
C\min\{t^2,a^{48/17}h_a^4t^{28/17}\}.
\tag{3}
\]

In particular $a(z)^8h_{a(z)}^{34/3}z\to0$ is an admitted growing-label window for vanishing normalized current response. This is a bound for the difference dynamics; it does not change the Hamiltonian's $12/7$ upper exponent. At the profile corner $k=\delta^2p$, $z_{\rm micro}=\delta^3z$, the spin-resolvent criterion carries an additional $\delta^{-2}$. The $6/17$ response power remains insufficient even before the growing-label loss.

The [carrier-averaging frontier](https://github.com/TheorySwampland/research-atlas-cache/blob/e2eebb6e4c082f76f1e357648eac7e90867335c5/problem/0098-xxx-stationary-kpz-scaling/attempt/20261030-current-spectrum/work/carrier-averaging-frontier.md) already optimizes arbitrary positive averaging weights and unequal fresh-carrier sizes within the separate-height norm certificate. At absorption degree $m$, the best certified response power is $2/(5+2/m)<2/5$. Improving positive schedules alone therefore does not close the corner. The complete covariance of the heights after conserved-spin subtraction, a fixed-probe estimate, signed cancellation, or direct scalar matching remains relevant.

The [sharp contact calculation](https://github.com/TheorySwampland/research-atlas-cache/blob/e2eebb6e4c082f76f1e357648eac7e90867335c5/problem/0098-xxx-stationary-kpz-scaling/attempt/20261030-current-spectrum/work/sharp-contact-capacity.md) replaces the earlier order estimate by

\[
\boxed{\mathcal C_D(a)=\frac{25}{288}\log a+o(\log a).}
\tag{4}
\]

The coefficients $1/18$ and $1/32$ come from well-separated and near-matched labels respectively. The [discrete corrector identity](https://github.com/TheorySwampland/research-atlas-cache/blob/e2eebb6e4c082f76f1e357648eac7e90867335c5/problem/0098-xxx-stationary-kpz-scaling/attempt/20261030-current-spectrum/work/discrete-current-corrector.md) retains a nonnegative off-invariant current component omitted by a dispersion-only argument. Neither (4) nor that dispersion controls the positive selected-scale current response.

## Classical source and temporal regularity

The [critical-current fluctuation theorem](https://github.com/TheorySwampland/research-atlas-cache/blob/e2eebb6e4c082f76f1e357648eac7e90867335c5/problem/0098-xxx-stationary-kpz-scaling/attempt/20261030-current-spectrum/work/critical-current-field.md) supplies the joint spatial Gaussian limit of iid spin packets and current packets normalized by $\sqrt{N\log N}$, with independent limiting fields and convergence of moments below two. It is an instantaneous spatial theorem, not a temporal-noise approximation.

For every finite real physical-spin packet $X=\sum_jv_j\cdot n_j$, the [short-time cusp theorem](https://github.com/TheorySwampland/research-atlas-cache/blob/e2eebb6e4c082f76f1e357648eac7e90867335c5/problem/0098-xxx-stationary-kpz-scaling/attempt/20261030-current-spectrum/work/critical-spin-cusp.md) proves for the actual selected Ishimori flow

\[
\boxed{
\|G_tX-X\|_2^2
\sim\frac{2\kappa^2}{3}\sum_j|v_j-v_{j+1}|^2\,
t^2\log(1/|t|).
}
\tag{5}
\]

Its temporal spectral measure has the corresponding sharp logarithmic truncated second moment. Every finite packet belongs to $D(|H_A|^s)$ for $s<1$, and a nonzero packet is outside $D(H_A)$. The theorem has no uniform remainder as packet width grows. It cannot be exchanged with a hydrodynamic limit to infer a low-frequency law.

The [linear-gauge theorem](https://github.com/TheorySwampland/research-atlas-cache/blob/e2eebb6e4c082f76f1e357648eac7e90867335c5/problem/0098-xxx-stationary-kpz-scaling/attempt/20261030-current-spectrum/work/linear-current-gauge.md) shows that the triangular spatial gauge already has optimal order among all finite signed linear spin gauges. Its separate coboundary/residual certificate is of order $\sqrt T(\log T)^{1/4}$. This does not lower-bound the actual integrated-current variance. More strongly, no smooth finite-cylinder correction leaves an $L^2$ residual for the point current, and constants are the only smooth finite cylinders in the $L^2$ generator domain.

A nonlocal temporal correction is already available. If $I_t=\int_0^tG_sg_0^z\,ds$, then

\[
B_h=-h^{-1}\int_0^h I_s\,ds,\qquad R_h=I_h/h,
\qquad g_0^z=AB_h+R_h,
\tag{6}
\]

with $B_h,R_h\in L^2$. The unresolved spatial estimate

\[
K_h=\sup_{n\geq1}n\left\|\frac1n\sum_{j=1}^nR_{h,j}\right\|_2^2<\infty
\tag{7}
\]

for some fixed $h>0$ would improve the actual point-current variance to $O(T)$. The source identifies (7) with bounded zero-momentum Fejér averages of the spatial spectral density of the regularized current. It does not prove (7).

The [norming-source Gram theorem](https://github.com/TheorySwampland/research-atlas-cache/blob/e2eebb6e4c082f76f1e357648eac7e90867335c5/problem/0098-xxx-stationary-kpz-scaling/attempt/20261030-current-spectrum/work/norming-source-gram.md) proves a $\sqrt L$ lower divergence of the actual random-pole source's squared norm, including bounded-variation filters and subtraction of every linear one-spin component. This overlaps with the unit's later [source-coherence result](norming-source-coherence.md) and extends the stated filter class. The overlapping conclusion is retained as established prior work rather than reopened as a proposed route.

## Effect on continuation

The new baseline strengthens the report's time quantifier for microscopic transport and provides explicit target-size constants for difference-current estimates. It also removes three low-value retries: optimizing only positive carrier schedules, improving only deterministic linear classical gauges, and seeking a uniform Gram bound for the unmodified norming-band source.

The present continuation therefore retains the physical time-dependent complement. The curved vector-frame operator, a flat extended-frame response, nonlinear sources with explicit spin contact, and the local chiral scattering calculation are distinct attempts to access information absent from those certificates. Any successful bound must still match the selected physical source and the original momentum-averaged low-frequency resolvent. The specified KPZ limit remains open.
