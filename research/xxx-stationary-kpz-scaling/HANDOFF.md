# Handoff

2026-11-01. Owner resumed the goal after the earlier quota pause. The goal is active; the specified XXX stationary KPZ conjecture remains unresolved. The power/spatial/frame batch was committed and pushed as `d99fc8a`, following `b065ffc` and `c26ef87`. Its results are recorded below and in the report. New derivations await independent review. No numerical simulation was performed.

Read [ENTRY.md](ENTRY.md) in full after resumption. Work only in this unit and temporary directories; do not read AGENTS2.md. Owner's research-cache attempt at `e2eebb6` remains read-only adopted prior work; [the baseline](work/current-spectrum-baseline.md) records its contribution. The input is unchanged.

## Current result

The two requirements in [the conditional profile theorem](work/kpz-profile-reduction.md) remain unproved: the fundamental scalar comparison and the exact selected Ishimori KPZ profile. The new results below are genuine intermediate estimates, not replacements for either requirement.

* [Continuous chiral Euler transport](work/chiral-euler-iteration.md) gives speed-two translation of long spin packets with error $O((\log N)^{-1/8})$, uniformly under every common $A$ time. The new [horizontal theorem](work/ishimori-euler-freeze.md) proves frozen $A$ Euler packets at the same rate, uniformly under every common $B$ time. Their shrinking steps are controlled on one diagonal.
* [Chiral Euler filtering](work/chiral-euler-filter.md) gives the exact multiplier $\alpha/(\alpha-2ip)$ and the sharp source-preserving window $N\eta_N\to\infty$. The [critical spatial twist](work/critical-spatial-twist.md) includes its translated profile while retaining the Wilson line. The [Ward identity](work/critical-frame-ward.md) identifies the quadratic area source and removes the logarithmic excess in the sufficient large-label frame comparison.
* [Actual pulse-return control](work/actual-pulse-return-bound.md) first proved ordinary perpendicular-current $L^2$ regularity and every inverse-logarithmic rate. The new [power-current theorem](work/power-current-decay.md), using [uniform pulse cutoffs](work/power-cutoff-pulse.md) and [power-window tracking](work/power-window-defect-tracking.md), proves fixed $\theta,\gamma_0>0$ with
    \[
    \sup_{\eta\leq1}\|Q_\eta^B(|g|\mathbf1_{\{|g|>R\}})\|_2\leq CR^{-\theta},
    \qquad \|Q_\eta^Bg\|_2\leq C\eta^{\gamma_0}.
    \]
    A permitted choice is $\theta=a/8192$ and $\gamma_0=3\theta/[52(1+4\theta)]$, with sufficiently small fixed $a>0$ chosen after the absolute local degree. The absolute tail controls bounded matrix coefficients and yields uniform $L^{2+\delta}$ bounds for $Q_\eta^B|g|$, $\delta<2\theta$. Its nonzero mean is retained; no decay of the absolute average is claimed.
* [The spatial-spectrum theorem](work/filtered-current-spatial-spectrum.md) gives exponential integrability of the actual current density $\rho_\eta$ and $\|\rho_\eta\|_q\leq Cq\eta^{2\gamma_0/(2q-1)}$. Current packet variance is bounded by $C\min\{N\eta^{2\gamma_0},\log(e+N)\}$. This does not prove a bounded value or Fejér limit at zero momentum.
* [Repeated-carrier locality](work/repeated-carrier-locality.md) controls a complete iterate by separated nearby labels, then the continuous flow and the actual filtered current. For fixed $\eta$, its current block exponent is $\theta/[2(\theta+2)]$, up to logarithms. It is below the $1/2$ threshold of direct spatial-fiber tail summation. [Temporal carrier freezing](work/filtered-current-carrier-freezing.md) separately controls the rotation inside the actual Abel average using an exact signed-current rectangle and the absolute tail.
* [The chiral Brownian frame](work/chiral-brownian-frame.md) identifies the actual adjoint $B$ Wilson rotation on Euler time with spatial Brownian holonomy driven by the same initial spin noise. [The frame–spin spectrum](work/chiral-frame-spin-spectrum.md) evaluates the cross-anchor correction; on one-sided profiles it is the translation spectrum convolved with a Lorentzian of width $8\gamma^2$. Flatness also transports the $A$-frame cut uniformly in all common $A$ horizons. The critical $A$ temporal law remains unevaluated.
* [Quantitative spectral-frame reconstruction](work/quantitative-spectral-frame.md) has error $O((\log L/L)^{1/8})$ uniformly over every normalized ring packet, Fourier mode, and same-ring evolution time. [Shrinking-window transport](work/shrinking-window-transport.md) retains the common Wilson line. These source comparisons do not evaluate a profile.
* The quantum [generator cutoff mismatch](work/packet-generator-cutoff.md) prevents instantaneous matching on the polynomial prefix diagonal. [Abel regularization](work/abel-packet-regularization.md) removes that ultraviolet contribution with a positive critical-response bound. [Strong Abel-current source comparison](work/abel-current-source-comparison.md) is compatible with $N=a^{27}$, but does not propagate the source to time $N^{3/2}$.
* The new [quantum relative-source estimate](work/quantum-relative-source.md) and [complete quantum contraction](work/quantum-current-contraction.md) retain operator ordering, rank-one multiplicities, and the entire remote tail. For the specified transported fixed-carrier residual, the leading error is $C_bL/c$. This is not yet a bound for the actual difference current under repeated fixed-probe evolution.
* [Quadrupole prefix reconstruction](work/quadrupole-prefix-reconstruction.md) proves a power-$4$ static window. The completed [reversed-source theorem](work/reversed-quadrupole-source.md) improves it to $R=N/[a^2\log^2(e+aN)]\to\infty$, with actual Euler-source error $C(R^{-1/10}+N^{-1})$. The whole source, reversed quadrupole subspace, remote composite tail and finite padding are retained. The admissible choice $a=\sqrt N/(\log N)^q$, $q>1$, removes the earlier normalized generator CLT variance discrepancy. Growing-time matching is still not supplied.
* [The retained-carrier channel](work/retained-carrier-channel.md) proves actual difference-current point covariance $O(2^{-r})$, Cesàro variance $C/n$, and bounded positive point-Poisson response for probe $c\geq Ca^2$. Its finite-factor compression handles all repeated rows and every rank-one multiplicity. The spatially summed comoving response is not this point response.
* [Area–spin contact](work/area-spin-contact.md) evaluates the weak cubic coupling and removes an explicit anchor dipole. [Filtered bilocal area](work/filtered-bilocal-area.md) gives the actual graph-domain estimate $\sup_{\eta\leq1}\|AQ_\eta^B\mathcal Y_N\|_2\leq CN^{-1}\sqrt{\log N}$. This is not cubic force control and does not assert preservation of the weak derivative contact by filtering.
* [Gaussian current algebra](work/gaussian-current-algebra.md) records the exact adjacent-chaos gauge representation and a cubic commutator obstruction to the specified scalar-multiplier half-wave candidate. The infinitesimal candidate comparison is conditional on its corresponding differentiability. Its ultraviolet Fock-domain problem is not used to exclude weak critical dynamics.

## Proof dependency

The actual return theorem uses [quantitative root isolation](work/quantitative-defect-root.md), the [actual open-window marker](work/buffered-defect-marker.md), [directional tracking](work/uniform-defect-tracking.md), [original pulse-entry exclusions](work/pulse-entry-tracking-flux.md), and [remote first-failure flux](work/defect-buffer-flux.md). The [initial crossover flux](work/initial-crossover-flux.md) is complementary. Later fine cutoffs do not alter the original pulse constants.

The power extension first proves a fixed local polynomial degree, then chooses $k_0=a/4096$, $\beta=3k_0$, $d_0=a$, $f=2a$, $k=16a$, and relative return gain $3a/2$. It does not extrapolate a polynomial-in-shell-index theorem. Its source degree is $64$ and its tracking degree is finite and fixed before these exponents. The interval $\epsilon^{1-a}$, additive tag errors, current collars, and actual guard crossings are all retained.

The continuous Euler proofs use the actual finite-momentum correctors, complete remote source/detector tails, and special-word reconstruction. They do not differentiate a qualitative fixed-radius Euler limit. The divergent instantaneous generator laws remain compatible with them.

## Active followup

The last status check had these further investigations underway beyond the completed notes:

* `alternative_route` is sharpening the actual-source probe threshold below the full-channel condition $c\geq Ca^2$. It reports a source-specific carrier eigenvalue bound for $c\geq2a$ and a finite-a Hilbert-holomorphic differentiation argument giving a possible $[1+\log^2(en)/a^2]/n$ point variance. That separate note is still being finalized. The spatial/comoving inverse remains open.
* `quantum_corner` has saved both the power-$4$ theorem and the completed power-$2$/polylog reversed-source theorem. The parent is pursuing an exact regular-sector finite-a Liouvillian expansion, to determine whether a calibrated second-order error with explicit singular-gap powers is available. No global propagation bound is assumed from that local task.
* The random-field and Gaussian-current-algebra agents have completed their current records summarized above.

The power, spatial-locality, frame, and Euler branches have completed their current notes. Consult live agent state before restarting or duplicating a task. No numerical process needs resumption.

## Next target

The most direct remaining estimates are a bounded spatial susceptibility or sharper source-specific cancellation for the filtered current, a retained quantum/classical source comparison at critical time, and the selected $A$-frame/area response. The direct typical-spin determinant route produced no order-one hydrodynamic-window bound in its latest focused pass.

Do not re-open resolved root isolation, arbitrary-exterior invasion, original slow-face reentry, complete-iterate locality, or same-step Euler matching without new evidence. Their limitations are already explicit: point regularity is not susceptibility, $B$ holonomy is not the critical $A$ law, and regularized-source matching is not long-time propagation.

The earlier quota pause was a resource decision and was revoked by Owner's explicit resumption. Do not pause or mark the goal complete merely because a natural batch is saved.
