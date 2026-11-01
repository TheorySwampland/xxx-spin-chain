# Handoff

2026-11-01. The exploration resumed after reading [ENTRY.md](ENTRY.md) in full. The specified XXX stationary KPZ conjecture remains unresolved, and the research goal remains active. This continuation makes analytic progress beyond commit `7ce7be3`. All new derivations await independent review. No numerical simulation was performed.

Owner's supplied later `research-cache` attempt, pinned at `e2eebb6` and listed in [the input guide](input/README.md), remains adopted prior work and read-only. The [baseline integration](work/current-spectrum-baseline.md) maps its ten records. Do not restart their proofs or retry the already excluded positive-schedule, finite-linear-gauge, or unmodified norming-Gram constructions.

## Actual spatial current control

The [Fejér-current theorem](work/fejer-current-growth.md) gives, for the actual $R_{h,j}=h^{-1}\int_0^hG_A(t)g_j\,dt$,

\[
\sup_{k_0}n\left\|\frac1n\sum_{j=1}^n e^{-ik_0j}R_{h,j}\right\|_2^2
\leq C_\kappa[\log(e+n)+\|R_{h,0}\|_3].
\]

It is $O(\log n)$ uniformly for $h\geq1$. The proof uses a cutoff $|g|\leq n^2$, static even/odd current sums, and third moments of the actual integrated current. It retains the dependence of adjacent bonds. Consequences are local spatial spectral mass $O(\epsilon\log(e/\epsilon))$, spatial fractional primitives of order below $1/2$, and the full physical-spin packet bound $\|G_A(h)S_N-S_N\|_2^2\leq Ch^2\log(e+N)/N^2$. The normalized packet resolvent deficit is at most $C\log(e+N)/(N^2z^2)$.

The cache's bounded Fejér criterion is still open. The remaining logarithm is the retained truncated-current time covariance, which this proof estimates by contraction. The bound does not reach time $N^{3/2}$ or improve the unfiltered point-current $T\sqrt{\log T}$ growth.

The prior quantitative cross-flow result remains: $\|\eta(\eta-B)^{-1}g_j\|_p\leq C_p\eta^{(2-p)/(28-10p)}\log(e/\eta)^{1/4}$, and the $A$-regularized current has positive joint-frequency control and fractional chiral primitives. Those point estimates alone do not remove the spatial logarithm.

## Full stationary pulse decomposition

The [incoming-flux pulse bound](work/scattering-pulse-bound.md) uses the actual entry-angle bias to obtain logarithmic, rather than linear, growth of the stopped absolute impulse second moment. The [stationary decomposition](work/stationary-current-pulse.md) then treats the full current:

\[
g=r+p,\qquad r\in L^2.
\]

Here $p$ is a stationary sequence of short first-entry pulses, with finite total entry intensity and finite diagonal squared-impulse intensity. Slowly expanding exterior cutoffs and a backward-age estimate control bad exterior geometry, late/trapped pieces, and the initial pulse overhang. The source is the actual selected chain, with no frozen environment or independent-renewal assumption.

Exact exit-flux transport identifies the remaining response. On the aggregate actual entry section, let $\mathcal P$ be the return map, $\tau$ the roof, and $\nu$ the incoming flux measure. The canonical future pulse sum satisfies $H_\eta=J_\eta+e^{-\eta\tau}H_\eta\circ\mathcal P$. Finiteness of the ordinary Abel-current variance is equivalent to an escape-weighted $L^2(\nu)$ bound for this sum. The relevant weighted norm remains unbounded by current estimates. Finite diagonal impulse variance does not control coherent accumulation across entries.

This is a genuine reduction of the ultraviolet problem: no other uncontrolled local remainder is left, but the actual return-memory operator must still be estimated.

## Critical frame and continuous field

* [Radial-step discretization](work/radial-step-discretization.md) gives an Euler-time approximation of the continuous chiral group by centered Bäcklund steps whenever $\sqrt N\epsilon_N\log(e/\epsilon_N)\to0$. The discrete Euler theorem is only fixed-radius, so it is not yet uniform on the same sequence.
* [Critical spatial twist](work/critical-spatial-twist.md) proves the nonlinear Brownian SU(2) gauge limit at $\lambda=\Lambda\sqrt N$. Its input/output covariance factor is $e^{-4|x|/(3\Lambda^2)}$. The exact temporal identity retains the common Wilson line and $B$ time $2\tau N/\Lambda$; the smaller $A$-clock correction has a controlled error. No unique joint temporal-frame limit or continuous chiral Euler theorem is established.
* [Two-time spin field](work/two-time-spin-field.md) derives $2\kappa An_j=n_j\times(A^2+B^2)n_j$, a traveling-wave Landau–Lifshitz identity in the selected physical convention. Its spin and two first derivatives reconstruct both neighbors. Rational observations in any small joint-time window generate the entire chain sigma-algebra by first $L^p$ derivative limits. Two tangent combinations are conditionally independent complex Cauchy variables. The second-order identity is not averaged across its nonintegrable terms, and joint sample smoothness on the whole time plane is not assumed. The continuum equation's general relation to the Ablowitz–Ladik hierarchy is attributed to Pritula–Vekslerchik; the stationary law and reconstruction are applied here.

The preceding full-space weak temporal limit to the common invariant projection remains available. Neither the invariant spin mass nor a hydrodynamic decay rate is identified.

## Coherent quantum source bound

The [coherent Casimir estimate](work/coherent-casimir-saturation.md) rotates the exact finite rectangle and controls its specific physical total-spin source:

\[
\left|\mathsf C_{a,N,L}-\frac{3L}{2}(1-b_a^N)\right|
\leq\sqrt{33/5}\,L^2/a^2,\qquad
b_a=-\frac13+\frac1{3a^2}.
\]

It is uniform in every carrier count $N$, with full multiplicity coherence retained. A mixed fresh-row word estimate permits unequal sizes and bounded scaled real rapidities. Thus actual source saturation holds on $L=o(a^2)$, beyond the earlier whole-sector window. The [homogeneous reversal note](work/homogeneous-source-reversal.md) also evaluates the complete all-carrier coefficient, an early growing-column comparison, and the fundamental auxiliary channel at every column count.

The new estimate does not improve the prescribed prefix diagonal. At $L\sim4\chi_aN$, its normalized error is $b_a^N+O(N)$, so the vanishing condition requires the opposite regime from $N\to\infty$. Equivalently the new physical regime has $\delta a\to\infty$, while the profile corner has $\delta a\to0$. Short-block tiling contains an uncontrolled propagated detector. The static and growing-time matching windows are unchanged.

## Direct fixed-flux route

The [curvature reduction](work/fixed-flux-curvature.md) collapses the full quartet echo into the target's positive pair/current resolvent sum. The [form-factor note](work/fixed-flux-form-factor.md) removes all Bethe-root derivatives from its off-diagonal overlap by an exact one-column determinant replacement.

The [canonical regulator](work/fixed-flux-canonical-regulator.md) controls the reduction to one half-filled sector. For an $\ell$-site region in an even $m$-site ring, the reduced density differs from product trace by $O(\ell/m)$ in $L^2$. Uniform hypergeometric fourth moments preserve the real-field curvature bound. Taking $m(t)/t\to\infty$ therefore retains the full tracial source required by the input. Its momentum marginal is exactly $1/(m-1)$ for every nonzero grid momentum and zero at momentum zero. Remote flux, volume, ensemble, and compact momentum/frequency cutoffs all have controlled errors.

The remaining task in this route is the low-frequency asymptotic of one positive half-filled determinant sum. The input ensemble has not been changed without a comparison theorem, and no source profile is yet evaluated.

## Continuation

The two central gaps remain the fundamental scalar comparison and the selected classical stationary KPZ profile. Use the same physical-source matching diagonal from [the conditional theorem](work/kpz-profile-reduction.md). Useful next targets are:

* The retained-current temporal covariance that could remove the Fejér logarithm.
* The actual escape-weighted return response of the stationary pulse process.
* A discrete Euler estimate uniform on the explicit shrinking radial-step sequence, retaining the critical Brownian frame.
* Critical-regime propagated detectors or multiplicity responses beyond $L=o(a^2)$.
* The positive half-filled determinant sum after all its now-controlled regulators are removed.

The [report](output/report.md) and [unit guide](README.md) incorporate this batch. No numerical process or background computation needs to be resumed. The original input and the read-only cache source were not modified.
