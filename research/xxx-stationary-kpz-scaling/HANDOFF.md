# Handoff

2026-11-01. The exploration resumed after reading [ENTRY.md](ENTRY.md) in full. The specified XXX stationary KPZ conjecture remains unresolved, and the research goal remains active. All new derivations await independent review. No numerical simulation was performed.

The preceding batch is `322920d`. During this continuation Owner supplied a later attempt in `research-cache`, now designated in [the input guide](input/README.md). Its pinned commit is `e2eebb6`, and its local directory is `$HOME/Project/Research/research-cache/problem/0098-xxx-stationary-kpz-scaling/attempt/20261030-current-spectrum/`. This source is read-only. Its results are adopted directly with minimal rechecking. The [baseline integration](work/current-spectrum-baseline.md) maps all ten records and their scope; do not restart their proofs or retry the constructions they already exclude.

## Strongest new result

The [ordered-frame corrector](work/frame-corrector-mixing.md) proves, for the actual selected classical flow on its entire physical $L^2$ space,

\[
P_{\ker A}=P_{\ker B}=P_{\ker A\cap\ker B},\qquad
G_A(t),G_B(t)\rightharpoonup P_{\ker A\cap\ker B}
\quad(|t|\to\infty).
\]

An exact spatial Lax corrector controls the complete ordered frame by $C_p[\sqrt T\log(e+T)^{1/4}/\sqrt{1+\lambda^2}+T/(1+\lambda^2)]$ in $L^p$, $1<p<2$. Together with positive angular smoothing, the window $\epsilon=z^\alpha$, $1/2<\alpha<1$, removes the bounded-source label obstruction. A shrinking angular average then proves the temporal limit. The physical joint spectrum is not asserted to be radial.

The theorem identifies neither the common invariant mass nor a decay rate, and does not prove a hydrodynamic profile. Equality of invariant sigma-algebras additionally gives $z(z-B)^{-1}g_0\to0$ and chiral current Cesàro means tending to zero in $L^p$, $1<p<2$, using the existing zero $A$-invariant current projection. The ordinary filtered current's $L^2$ regularity and quantitative response are still open.

## Adopted improvement

The cache adds the pointwise microscopic lower bound $M_2(t)\geq ct^{5/7}(\log t)^{-1/4}$ at every large time, retaining the stronger dyadic-average bound and the $Ct^{12/7}$ pointwise upper bound. It gives the complete growing-target estimate $zG_{D_a}(0,z)\leq C\min\{1,a^{48/17}[1+\log(2a)]^4z^{6/17}\}$, the exact contact coefficient $25/288$, and the positive-averaging frontier. On the classical side it gives the exact finite-packet $t^2\log(1/|t|)$ cusp, sharp linear-gauge cost, finite-cylinder domain obstruction, and a precise open spatial Fejér criterion for a time-regularized current. The random-pole Gram divergence overlaps the later work here and extends its filter class.

These statements do not reach the critical corner. In particular positive size/weight scheduling inside the separate-height certificate is already optimized; deterministic finite linear classical gauges are already optimal in order; the unmodified norming-band Gram cannot be uniformly bounded.

## Supporting record

* [Flat-frame response](work/flat-frame-response.md) constructs the actual commuting frame extension and an $O(z)$ positive dressed-current bound. The explicit ordinary-current remainder remains and is not removed by the bounded-source temporal-limit theorem.
* [Vector-frame resolvent](work/vector-frame-resolvent.md) gives a three-component physical vector operator, explicit curvature, and a positive exterior-spin Schur response. [Current area](work/chiral-current-area.md) gives a separate exact nonlinear remainder with a bounded first factor. [Energy–spin source](work/energy-spin-source.md) supplies a bounded source outside the transported span with long-wave physical fraction $2/3$. [Scalar capacity](work/scalar-cross-flow-capacity.md) tracks the contact lost by arbitrary perpendicular scalar filters.
* [Two-time energy Toda equation](work/two-time-energy-toda.md) gives a local dynamical identity and exterior Cauchy transversality. [Antiparallel scattering](work/antipodal-chiral-scattering.md) proves a finite-ring fast-pair limit with a flat-cylinder solution. In that frozen-exterior limiting model, the vector current's Abel-filtered norm is finite and obeys an $O(\eta\log(1/\eta))$ bound at a fixed energy cutoff. Its comparison with the full chain is only on fixed good rescaled intervals; puncture transfer, exterior evolution, and near-periodic trajectories remain important.
* [Nonabelian seam source](work/nonabelian-seam-source.md) gives positive SU(2) character weights, multiplet counting laws, and uniform tail control. [Fusion seam contact](work/fusion-seam-contact.md) solves the complete single-carrier row through a Casimir channel and positive birth–death recurrence, retaining the full adjacent-sector cancellation. Multiple-row multiplicity and coherence remain unresolved.
* [Fixed-flux source](work/fixed-flux-source.md) gives complete homogeneous twisted transfer projectors and a controlled coherent quartet sum. [Point-current recurrence](work/point-current-recurrence.md) shows that the available scalar local-current bounds alone permit sparse recurrent returns; this is an abstract spectral limitation, not an XXX counterexample.

The [report](output/report.md) and [unit guide](README.md) incorporate these records and the adopted source.

## Next step

The two central gaps remain the fundamental scalar comparison and the selected classical stationary profile. The physical-source matching diagonal in [the conditional theorem](work/kpz-profile-reduction.md) remains the one to use; the adopted current bound has insufficient frequency power even before its target-size cost.

The most concrete new classical task is quantitative positive control of the ordinary filtered vector current or the compensated source at cubic frequency. Qualitative $L^p$ decay is now known, so an invariant current remainder is no longer the obstacle. The explicit frame remainder, exterior Schur response, nonlinear temporal-area force, or uniform spatial Fejér bound can address the missing $L^2$ and momentum control. The local cylinder calculation provides a positive benchmark with a clear near-periodic sector but no global estimate. Separately, the common invariant mass of local spin sources is unidentified.

For the quantum route, retain the actual signed source through multiple carrier rows, or improve the joint centered-height covariance/fixed-probe current response. The solved one-row birth–death chain does not extend automatically to a multiple-carrier stochastic process.

No numerical process or background computation needs to be resumed. The cache source and the original input were not modified.
