# Handoff

2026-11-01. The exploration resumed after reading [ENTRY.md](ENTRY.md) in full. The specified XXX stationary KPZ conjecture remains unresolved, and the research goal remains active. This continuation makes analytic progress beyond commit `359861a`. All new derivations await independent review. No numerical simulation was performed.

Owner's supplied later attempt in `research-cache`, pinned at `e2eebb6` and listed in [the input guide](input/README.md), remains adopted prior work. Its directory is read-only. The [baseline integration](work/current-spectrum-baseline.md) maps all ten records; their proofs were not reopened. The microscopic pointwise and dyadic transport bounds, explicit growing-target response, positive-schedule frontier, sharp classical cusp and gauge/domain restrictions remain in force.

## New current control

The [quantitative cross-current estimate](work/quantitative-cross-current.md) proves, in unit clocks,

\[
\|\eta(\eta-B)^{-1}g_j\|_p
+\|\eta(\eta-A)^{-1}a_j\|_p
\leq C_p\eta^{\xi_p}\log(e/\eta)^{1/4},\qquad
\xi_p=\frac{2-p}{28-10p}>0,\quad1<p<2.
\]

It is uniform in the location of one cut. Ordinary cross-flow Cesàro means have the same power. The proof uses a truncated anchor current, fixed exactly by the spatial twist, with first radial frequency moment at most $CR\log(e+R)^{1/3}$. The actual ordered-frame estimate transfers the known direct-time current bound. For $p=3/2$, one explicit choice is $R=\eta^{-3/26}$, $w=\eta^{1/13}$, angular width $\epsilon=\eta^{17/26}$, giving exponent $1/26$. No $L^2$ claim is made for the instantaneous current's perpendicular Abel average.

The [positive-response conversion](work/cross-current-positive-response.md) obtains integrated-current moments of every order below four from the existing tail argument. With $J_z=(z-A)^{-1}g_0$, $Q_\eta=\eta(\eta-B)^{-1}$ and $L_s=\log(e/s)$,

\[
\|Q_\eta J_z\|_2^2
\leq C\min\{z^{-1}\sqrt{L_z},\,
\eta^{1/26}z^{-3/2}(L_\eta L_z)^{1/4}\}.
\]

This gives positive joint-frequency small-ball control, a response bound for the retained temporal-area force, and an actual fractional inverse $|H_B|^{-\sigma}J_z\in L^2$ for $\sigma<(11-4\sqrt7)/18$. The other-time and spatial losses remain too large for a source-preserving cubic-scale estimate. The unfiltered $T\sqrt{\log T}$ point-current bound is not improved.

The preceding full-space theorem remains valid: $P_{\ker A}=P_{\ker B}=P_{\ker A\cap\ker B}$ and both physical groups converge weakly to that projection. The local spin invariant mass is still unknown; no rate for the growing-space spin profile follows from the new current rate.

## Spatial and singular-encounter progress

* [Packet-frame comparison](work/packet-frame-comparison.md) transfers actual physical and covariant packet covariances, including positive filtered resolvents, at times $t\asymp N^{3/2}$ and $s\asymp N$ when $|\lambda_N|/(\sqrt N\sqrt{\log N})\to\infty$. Fixed $\lambda_N=\Lambda\sqrt N$ remains open.
* [Spatial corrector Gram](work/frame-corrector-spatial-gram.md) evaluates the anchor cross covariance. In the small-angle regime its point variance is of order $m/(1+\lambda^2)$, while its susceptibility is asymptotic to $m^2/[2(1+\lambda^2)]$. Translated point correctors remain coherent; their norms cannot be summed as independent contributions.
* [Stopped chiral current](work/stopped-chiral-current.md) extends the flat-cylinder mechanism to actual-chain stopped encounters. Moving-coordinate errors are $O(\epsilon T^2)$ and residence probability is bounded by $C(T^{-1}+\epsilon T)$. Shell-dependent first-encounter averages are summable in $L^2$. The proof does not assume the exterior stays regular: any earlier exit kills the encounter.
* [Current-crossing intensity](work/current-crossing-intensity.md) gives the exact actual up/down flux $\kappa\pi R/[4(1+R^2)]$ at almost every current level, in either time and every mixed direction. The entry state has an explicit exterior bias. Finite high-current excursions have mean duration at most $4/(\kappa\pi R)$, and dyadic-band vector pulses have a bounded first moment. Pulse second moments and successive encounters are not controlled.

The full Abel current still contains its value evaluated at a state-dependent exit time. Deterministic-time stationarity cannot remove that term. Passing through a neighboring puncture, reentry, and the near-periodic sector remain the singular-encounter bottleneck.

## Quantum source progress

The [matrix seam source](work/matrix-seam-source.md) gives an exact positive evolution for multiple carriers: each total-spin rank retains a positive multiplicity matrix, and completely positive nearest-rank maps update the full source. A basis-free drift identity retains the actual emitted physical spin. Unitary RLL proves commutation under common physical-rapidity column reordering.

The positive rank-path decomposition allows a cutoff on every rank visited during the evolution, including later returns. After $L$ columns, $J=\lceil\sqrt{8(2+q)L\log(e+L)}\rceil$ gives normalized curvature error $O(L^{-q})$, independent of carrier count and size. This applies to the specified composite-column contraction with its correct boundary source, not every mixed circuit by substitution.

The [two-carrier source calculation](work/two-carrier-source-coherence.md) evaluates a retained coherent return as a nonzero mean-preserving spread of the counting law. The same/opposite/dephased Casimir means at the fundamental auxiliary size are $3$, $3/2$, and $9/4$. Thus scalar rank probabilities do not close the source. The relevant multiplicity drift or reversed-return norm remains unestimated at the corner scale.

## Invariant spin and continuation

The [invariant-spin record](work/invariant-spin-projection.md) gives a sharp spatial criterion. In vector normalization, $r=\|Pn_0\|_2^2$ and $q=\|(S-I)Pn_0\|_2^2$ obey

\[
q\geq2r-\frac2\pi\sin(\pi r).
\]

Thus vanishing of one positive gradient-source zero-frequency resolvent is equivalent to eliminating the local invariant spin mass. Finite-ring conditioning on trace data and total spin controls only a smaller invariant sigma-algebra. Every fixed positive-label carrier map is Bernoulli on the common cut factor, but commutation of $P$ with those maps does not make its range shift-fixed. No invariant-mass elimination is established.

Two restricted alternatives are now excluded in the same note. If finite-range $C^2$ primitives satisfy $A\phi+B\psi\in L^2$, their sum derivative is zero: cancellation at the first exterior bond imposes a sphere Cauchy–Riemann relation and removes one support site at a time. Weighted bilocal Yangian primitives also retain a fixed residual whenever their spin-gradient coefficient is fixed; a bounded three-spin witness detects it. These statements leave nonlocal time filtering and higher nonlinear quasilocal correctors open.

The two central gaps remain the fundamental scalar comparison and the selected stationary KPZ profile. Use the same explicit physical-source matching diagonal from [the conditional theorem](work/kpz-profile-reduction.md). The next classical gain must improve spatial covariance and joint time-scale losses, or control the exit-state/reentry term. The cache's uniform spatial Fejér criterion remains open. The next quantum gain must estimate the actual multiplicity matrices or centered height covariance; positive carrier scheduling and scalar source dephasing do not suffice.

The [report](output/report.md) and [unit guide](README.md) incorporate this batch. No numerical process or background computation needs to be resumed. The cache source and original input were not modified.
