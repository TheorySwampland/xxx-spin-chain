# Stationary KPZ exploration

The fixed XXX-chain conjecture has not been proved or disproved. The adopted research-atlas-cache continuation gives $ct^{5/7}(\log t)^{-1/4}\leq M_2(t)\leq Ct^{12/7}$ at every sufficiently large time, alongside the stronger dyadic-average lower bound $cT^{8/7}(\log T)^{-1/7}$. The selected classical spin has a proved joint Euler law and positive-power perpendicular-current decay, with spatial-density, locality and frame estimates. Quantum prefix reconstruction now reaches $N/[a^2\log^2(e+aN)]\to\infty$, and the actual difference current has a bounded large-probe point response. The comoving spatial response, critical-time propagation and exact stationary profile remain open. The derivations await independent review.

Read [ENTRY.md](ENTRY.md) in full when resuming. The authoritative problem is [Physics Atlas 98](input/98-xxx-stationary-kpz-scaling.md), with provenance in [the input guide](input/README.md). The input has been preserved. See [HANDOFF.md](HANDOFF.md) for the latest continuation record.

## Current result

The [research report](output/report.md) gives the current assessment, evidence, and continuation priority.

Owner resumed the exploration on 2026-11-15. The physically identified rational source now has exact interacting-train formulas: its two determinants reduce to sizes $k$ and $2(k-1)$ for $k$ trains, with the complete spin mark retained. A finite contour recursion preserves all train attachments and source anchors, then centers every free train of length at least three. An all-order static identity locates cancellations within each original integration order. On the Fredholm route, a finite-matrix approximation controls the complete averaged source, and two logarithmic Gaussian modes can be integrated out exactly. The collective long-time limit remains unresolved. See [the current handoff](HANDOFF.md) and [the interacting-source result](output/report.md#interacting-train-and-controlled-fredholm-source).

Owner's supplied [later current-spectrum attempt](input/README.md) is read-only prior work. The [adopted baseline](work/current-spectrum-baseline.md) records its ten results and their effect on the present research, without repeating their proofs.

On the alternative semiclassical route, [the conditional profile theorem](work/kpz-profile-reduction.md) reduces the original assertion to a fundamental-to-giant scalar resolvent comparison and the KPZ profile of a specified stationary Ishimori spin flow. The regularized physical-spin observable is identified with that index-chain spin field at long wavelength, uniformly in evolution time. The two remaining hypotheses are not proved.

The classical target also has a controlled [finite-periodic-chain limit](work/critical-ring-limit.md). Commuting Bäcklund transformations identify the full thermodynamic path limit with the selected flow, so its local spin spectral measures and fixed-scale Schwartz tests are limits of the explicit periodic spectral formulas. This does not evaluate their long-time asymptotic.

## Resumed result

| Record | Main contribution | Status |
| --- | --- | --- |
| [Vertical chamber](work/rational-vertical-chamber.md) | Exact finite contour recursion with all train joins and source anchors; free trains of length at least three centered with crossed anchors retained | Derived in grouped, ordered cutoff limits; anchor sums and length-two boundary band unresolved |
| [Multitrain first determinant](work/rational-multitrain-first-determinant.md), [multitrain dressed determinant](work/rational-multitrain-dressed-determinant.md), [Laplacian mark](work/rational-train-laplacian-mark.md) | Exact complete spin residue through matrices of sizes $k$ and $2(k-1)$, with all train lengths and interactions retained | Derived local identities; no independent-train approximation |
| [Train pair factor](work/rational-train-pair-factor.md), [row forest selection](work/rational-row-forest-selection.md), [static grading](work/rational-static-grading.md) | Universal Cauchy train interaction, repeated-level/overlap cancellation and endpoint concatenation; static order-$n$ counting zero after full integration | Derived cancellation structure; dynamical cancellation remains open |
| [Source Taylor reduction](work/fredholm-source-taylor-reduction.md), [winding sector](work/fredholm-winding-sector.md), [shift displacement](work/fredholm-shift-displacement.md) | Random finite-matrix source with error $Ce^{-cN+C(1+m+|t|)^2}$; exact logarithmic-mode integration and retained finite-shift structure | Derived controlled representation; long-time matrix expectation unevaluated |
| [Gaussian Fredholm source](work/gaussian-fredholm-source.md), [shifted Cauchy factor](work/rational-shifted-cauchy-factor.md) | Full series as an absolutely integrable scalar Fredholm determinant expectation with a fixed auxiliary field law | Derived; averaged long-time source response unresolved |
| [Hydrodynamic rational window](work/hydrodynamic-rational-window.md) | Exact weak observable reduced to spatial/order cutoffs $O(t)$ with exponential error and an explicit test polynomial | Derived uniformly over the observation scale; dominant order not identified |
| [Arbitrary train residue](work/rational-row-train-residue.md), [dressed train determinant](work/rational-train-dressed-determinant.md), [first source coefficient](work/rational-train-first-source-coefficient.md), [fused residue](work/rational-train-fused-residue.md) | Both determinants and the spin mark evaluated at every full train length; an integrated static family survives with alternating signs | Derived local/integrated residues; global contour decomposition and cancellation unresolved |
| [Source-pole residue](work/rational-source-pole-residue.md), [pair-train source](work/rational-pair-train-source.md), [exact residue script](work/rational-pair-train-jet.py) | Surviving source poles and a complete pair-train time jet, retaining both source families | Derived residue families; no independent physical-mode interpretation |
| [Physical rational source](work/physical-rational-source.md), [uniform auxiliary control](work/high-temperature-auxiliary-control.md), [thermal branch](work/thermal-annulus-branch.md) | Exact fixed-time physical spin-source identity from uniform endpoint bounds | Derived from the adopted master equation; collective KPZ asymptotic open |
| [Separated rational jet](work/rational-source-separated-jet.md), [residue calculation](work/rational-source-separated-jet-calculation.md) | Exact $[t^2]F(1,t)=1/4$ by the rational source and improved cutoff $n\leq\sqrt{m^2+4k}$ | Independent analytic coefficient result; higher coefficients not needed for the endpoint argument |
| [Microscopic propagation jet](work/microscopic-propagation-jet.md) | Exact leading coefficient $[t^{2m}]F(m,t)=1/[4^m(m!)^2]$ and quartic spatial stencil | Derived local operator result; no long-time inference |
| [Source contour](work/rational-source-contour.md), [series convergence](work/rational-series-convergence.md) | Integrated mixed-pole cancellation, fixed contours, normal convergence, Gaussian order tail, and a finite time-jet cutoff | Derived; physical identification supplied by the endpoint theorem |
| [Physical jet criterion](work/rational-source-jet-criterion.md), [first source jet](work/rational-source-first-jet.md) | Explicit local microscopic derivative bound and exact coefficient $[t^2]Q_\kappa(0,t)=(\kappa+\kappa^{-1}-2)/16$ | Derived independent coefficient route; physical source identity supplied separately |
| [Rational pole train](work/rational-pole-train.md) | Parabolic pole geometry and exact length-$s$ phase with dispersion $(\cos P-1)/s$ | Marked residues now supplied above; collective weight unresolved |
| [Small-gap mark](work/three-spin-equilibrium-mark.md), [current-tail primitive](work/current-tail-primitive.md) | Actual shrinking-corner moment contribution $o(M^{-2})$ and an explicit small primitive retaining its neighboring source | Derived finite-chain estimates; full moments unresolved |
| [Far-pair transfer budget](work/far-pair-transfer-budget.md) | Complete actual two-site kernel with a uniform positive frequency-integrated norm bound | Derived; macroscopic separation dependence unevaluated |
| [Axial current projection](work/current-axial-projection.md) | Exact quantum cutoff pairing depends on two neighboring Legendre moments of the conditional even detector | Derived; actual dynamical coefficient decay remains open |
| [Resonance average](work/three-spin-resonance-average.md), [phase-pole cancellation](work/three-spin-phase-pole-cancellation.md), [full current projection](work/three-spin-full-current-projection.md) | Actual conditional response bounds through resonances; coordinate poles cancel modulo $2\pi$, and the complete even projection is smaller than the generic inverse-logarithmic cusp | Derived finite-chain estimates; double-antipodal rates and harmonic decay open |
| [Mesoscopic area feedback](work/mesoscopic-area-feedback.md), [three-spin residual feedback](work/three-spin-residual-feedback.md), [invariant area](work/three-spin-invariant-area.md) | Actual selected-chain feedback evaluation for shrinking separation range and exact finite-chain coefficient $-2/9$ | Derived; independent full-chain nonlinear response remains in macroscopic far pairs |
| [High-temperature determinant route](work/high-temperature-determinant-route.md), [rational determinant source](work/rational-determinant-source.md) | Explicit rational dressing and exact all-order bordered/tree/forest spin mark | Derived coefficient algebra under the inherited contour prescription; collective asymptotic and limit control open |
| [Area residual feedback](work/area-residual-feedback.md) | Actual residual response $O(N^{-3/2})$ and an explicit bounded temporal corrector with cubic force | Derived; a mixed feedback term can cancel its contact |
| [Bilocal force capacity](work/bilocal-force-capacity.md) | Every bounded static bilocal source retaining cubic contact has a three-spin force projection of order at least $N^{-1}$ | Derived for arbitrary finite kernels; temporal filters are outside the obstruction |
| [Comoving current return](work/comoving-current-return.md) | Exact one-step right-half annihilation and strict two-step return, including a scalar return defect for the actual difference current | Derived obstruction to fresh-reset compression; retained memory unresolved |
| [Three-spin orbit](work/three-spin-elliptic-orbit.md), [resolvent cusp](work/three-spin-resolvent-cusp.md), [angular logarithmic model](work/angular-logarithmic-cusp.md) | Interacting open-chain resolvent has an inverse-logarithmic cusp and fails every angular $H^{1+\epsilon}$ bound | Derived finite-chain obstruction; its displayed scalar cusp cancels in the current parity sector |
| [Three-spin Floquet resolvent](work/three-spin-floquet-resolvent.md) | Exact accumulated rotation and retained one-period impulse; time-odd vector response is $O(z\sqrt E)$ away from resonance | Derived finite-chain estimate; resonant current projection open |
| [Parity current resolvent](work/parity-current-resolvent.md) | Exact detector projections and log-refined order-one source matching, compatible with the prefix window precisely for logarithmic exponent $\beta>1$ | Derived source test; projected detector regularity remains open |
| [Exact harmonic current](work/harmonic-current-projection.md), [negative Sobolev source](work/negative-sobolev-source-comparison.md) | Exact uncut quantum current symbol and critical initial-source comparison on the square-root prefix window | Derived; propagation of nonlinear sources remains open |
| [Pair resolvent smoothing](work/pair-resolvent-smoothing.md) | Immediate angular $H^1$ loss under an isolated bond, alongside an exactly smooth Abel resolvent | Derived two-spin mechanism; interacting-chain extension open |
| [Finite packet carrier response](work/finite-packet-carrier-response.md) | Complete spatial Gram bound for $L$ bonds when $c\geq C(a+L)^2$, and joint spectral rectangle control | Derived; resolution does not control the comoving curve |
| [Antipodal gauge residue](work/antipodal-gauge-residue.md) | Exact nonnegative correction to the logarithmic susceptibility coefficient for every fixed smooth local density gauge | Derived restricted obstruction; temporal and nonlocal corrections remain available |
| [Bilocal chiral modulus](work/bilocal-chiral-modulus.md), [filtered area contact](work/filtered-area-contact.md) | Actual generator-domain source retains its nonzero cubic spin contact for $\eta=N^{-\epsilon}$, $0<\epsilon<1/2$ | Derived; the force norm remains above the critical scale |
| [Critical profile spectral tail](work/critical-profile-spectral-tail.md) | The input conjecture forces an exact $R^{-4/3}$ positive temporal tail and fractional-domain threshold $2/3$ | Conditional necessary test; no microscopic moment convergence assumed |
| [Iterated current contraction](work/iterated-current-contraction.md), [continuous chiral Euler theorem](work/chiral-euler-iteration.md) | Speed-two packet translation with error $O((\log N)^{-1/8})$, uniformly under all common Ishimori times | Derived on one compatible shrinking-step sequence |
| [Chiral Euler filter](work/chiral-euler-filter.md), [critical-frame Ward identity](work/critical-frame-ward.md) | Sharp filter window $N\eta_N\to\infty$, exact critical multiplier, and an explicit quadratic area source | Derived; area–spin response and Wilson-line coupling remain open |
| [Quantitative defect root](work/quantitative-defect-root.md), [buffered marker](work/buffered-defect-marker.md) | Uniform root isolation and small actual open-window drift through an adjacent crossover | Derived local spectral control |
| [Directional tracking](work/uniform-defect-tracking.md), [buffer failure flux](work/defect-buffer-flux.md) | Polynomial-window direction preservation and an injective actual first-failure map | Derived dynamical failure bound |
| [Original pulse entry](work/pulse-entry-tracking-flux.md), [initial crossover flux](work/initial-crossover-flux.md) | Actual biased-entry exclusions with noncircular cutoff choices | Derived source control |
| [Actual pulse-return bound](work/actual-pulse-return-bound.md) | Ordinary chiral Abel and Cesàro current averages are in $L^2$ and decay at every inverse-logarithmic power | Derived point-current theorem; spatial susceptibility open |
| [Quantitative spectral frame](work/quantitative-spectral-frame.md), [shrinking-window transport](work/shrinking-window-transport.md) | Uniform source replacement for all normalized ring packets, modes and times; retained Wilson-line box law | Derived source comparison; dynamical asymptotic open |
| [Packet-generator cutoff](work/packet-generator-cutoff.md) | Bounded-test mismatch excludes instantaneous generator matching on the polynomial prefix diagonal | Derived restricted obstruction |
| [Abel packet regularization](work/abel-packet-regularization.md), [Abel-current source comparison](work/abel-current-source-comparison.md) | Positive critical-response preservation and strong quantum/classical regularized-source matching on a compatible polynomial prefix diagonal | Derived; target-time propagation remains open |
| [Power-cutoff pulse](work/power-cutoff-pulse.md), [power-window tracking](work/power-window-defect-tracking.md), [power-current decay](work/power-current-decay.md) | A fixed positive Abel/Cesàro decay power and an absolute high-amplitude source tail | Derived selected-flow point-current theorem |
| [Filtered-current spatial spectrum](work/filtered-current-spatial-spectrum.md) | Exponential integrability of the actual spatial density, positive band response and logarithmic packet bounds | Derived; bounded zero-momentum susceptibility remains open |
| [Repeated-carrier locality](work/repeated-carrier-locality.md), [temporal carrier freezing](work/filtered-current-carrier-freezing.md) | Complete-iterate and continuous-flow block approximation; actual large-carrier rotation inside the Abel integral | Derived; current locality exponent is below the direct susceptibility threshold |
| [Ishimori Euler freezing](work/ishimori-euler-freeze.md) | Frozen $A$ spin packets at Euler time, uniformly under every common $B$ evolution | Derived at rate $O((\log N)^{-1/8})$; longer-time profile open |
| [Chiral Brownian frame](work/chiral-brownian-frame.md), [frame–spin spectrum](work/chiral-frame-spin-spectrum.md) | Actual same-noise holonomy, evaluated cross-anchor covariance and one-sided-profile Lorentzian spectral broadening | Derived on $B$ Euler time; critical $A$ frame remains unevaluated |
| [Quantum relative source](work/quantum-relative-source.md), [quantum current contraction](work/quantum-current-contraction.md) | Complete finite-spin contraction with leading $C_bL/c$ error and all remote multiplicities retained | Derived for the specified fixed-carrier residual; selected difference-current response open |
| [Quadrupole prefix reconstruction](work/quadrupole-prefix-reconstruction.md) | Improves sufficient reconstruction from power $26$ to $N/[a^4\log(e+aN)]\to\infty$ | Derived complete source comparison; critical-time propagation open |
| [Reversed quadrupole source](work/reversed-quadrupole-source.md) | Further improves reconstruction to $N/[a^2\log^2(e+aN)]\to\infty$ with error $C(R^{-1/10}+N^{-1})$ | Derived; admits $a=\sqrt N/(\log N)^q$, $q>1$, without establishing Hamiltonian-time matching |
| [Retained-carrier channel](work/retained-carrier-channel.md) | Exponential point covariance and bounded positive point-Poisson response for the actual difference current | Derived for $c\geq Ca^2$; spatial/comoving response remains open |
| [Area–spin contact](work/area-spin-contact.md), [filtered bilocal area](work/filtered-bilocal-area.md) | Exact cubic weak contact and a quantitative actual graph-domain bound with the singular residual included | Derived; cubic force control and filtered derivative contact remain open |
| [Gaussian current algebra](work/gaussian-current-algebra.md) | Adjacent-chaos gauge representation and a cubic commutator obstruction to the specified half-wave candidate | Derived restricted candidate exclusion; not a microscopic counterexample |
| [Linear-bath current average](work/linear-bath-current-average.md) | Actual current point bound at $c\geq2a$, with explicit logarithmic iteration loss | Derived; spatial/comoving response still open |
| [Second-order bond Liouvillian](work/second-order-bond-liouvillian.md), [spectral localization](work/two-spin-spectral-localization.md), [rank-one normal form](work/rank-one-bond-normal-form.md), [full-pair normal form](work/periodic-bond-normal-form.md) | Actual local second-order identity and regular-patch conjugacy, retaining spectral leakage and multiplicities | Derived locally; adjacent-bond propagation unresolved |
| [Full passage impulse](work/full-passage-current-impulse.md), [phase cocycle](work/full-passage-phase-cocycle.md), [actual passage bound](work/actual-passage-current-bound.md) | Evaluated vector mark and weighted actual train estimate with retained phase | Derived for controlled trains; complete spatial field not bounded |
| [Short-window response](work/short-window-spatial-response.md), [initial root field](work/initial-defect-root-field.md), [seam gauge](work/passage-seam-gauge.md) | Positive response transfer, static root/cross-root bounds and explicit boundary force | Derived reductions; actual diagonal, coverage and boundary response remain open |

## Microscopic route

| Record | Main contribution | Status |
| --- | --- | --- |
| [Exact correlation structure](work/exact-structure.md) | Uniform Fourier bound, compactness, temporal spectral positivity, exact current identities | Derived |
| [Resolvent criterion](work/resolvent-criterion.md) | Averaged resolvent convergence is equivalent to the requested weak limit | Derived |
| [Anchored-current profile](work/anchored-current-profile.md) | Locally uniform anchored current-difference variance is equivalent to the exact profile; weak convergence gives a sharp first-moment lower bound | Derived microscopic equivalence |
| [Separation-current bound](work/separation-current-bound.md) | Actual shared-history current variances have power bounds; the fixed-bond Abel current response vanishes | Derived microscopic bounds; target-scale lower bound too small |
| [Point-current recurrence](work/point-current-recurrence.md) | Present scalar local-current response bounds permit sparse recurrent returns | Derived spectral inference limitation; not an XXX counterexample |
| [Two-seam current source](work/two-seam-current-source.md) | A bounded integrable twist echo has uniform curvature control and a finite coherent network for the exact profile target | Derived source representation; asymptotic resummation missing |
| [Nonabelian seam source](work/nonabelian-seam-source.md) | Complete interval echoes have positive SU(2) character weights and uniform-multiplet counting laws | Derived source constraint; time-dependent Casimir law open |
| [Fusion seam contact](work/fusion-seam-contact.md) | Full two-fundamental cancellation and an exact Casimir/birth–death closure for one carrier row | Derived finite-network identity; multiple-row coherence remains |
| [Matrix seam source](work/matrix-seam-source.md) | Positive multiplicity-matrix recurrence, integrable column commutation, and controlled cutoff on all visited ranks | Derived multiple-carrier source evolution; multiplicity asymptotic open |
| [Two-carrier source coherence](work/two-carrier-source-coherence.md) | Exact coherent return changes the full counting law by a mean-preserving spread | Derived source correction; scalar dephasing changes variance |
| [Coherent Casimir saturation](work/coherent-casimir-saturation.md) | Source-specific bound on $L=o(a^2)$, uniform in carrier count and extended to mixed fresh-row words | Derived coherent saturation; prescribed prefix regime excluded |
| [Homogeneous source reversal](work/homogeneous-source-reversal.md) | Exact all-carrier reversal coefficient, growing-column comparison, and fundamental auxiliary channel | Derived finite-network law; Hamiltonian limit open |
| [Fixed-flux source](work/fixed-flux-source.md) | Complete homogeneous twisted-transfer projectors give a controlled coherent source sum | Derived finite representation; overlap asymptotic missing |
| [Fixed-flux curvature](work/fixed-flux-curvature.md) | Curvature collapses the quartet source into a positive pair sum with uniform spectral cutoffs | Derived target reduction; low-frequency sum open |
| [Fixed-flux form factor](work/fixed-flux-form-factor.md) | One-column determinant replacement removes Bethe-root derivatives from the source | Derived exact finite form factor |
| [Fixed-flux canonical regulator](work/fixed-flux-canonical-regulator.md) | Explicit local density and moment bounds reduce the target to one half-filled sector | Derived controlled ensemble regulator; original trace limit retained |
| [Thermal resolvent](work/thermal-resolvent.md) | Positive spectral sum and alternating operator-weight bounds with explicit cutoff error | Derived microscopic hierarchy |
| [Weight-resolvent asymptotic](work/weight-resolvent-asymptotic.md) | Exact third-weight fiber, spectral atom, leakage and improved two-sided bounds | Derived; higher-weight resummation missing |
| [Current acceleration return](work/current-acceleration-return.md) | Explicit weight-five improvement and a range-dependent obstruction to local cancellation | Derived microscopic bound |
| [Conserved-charge dressing](work/conserved-charge-dressing.md) | Sparse admissible charge tower proves divergent Abel current response | Derived; no rate or profile |
| [Charge locality rate](work/charge-locality-rate.md) | Explicit transfer gap, density tails, and logarithmic Abel lower bound | Derived microscopic rate; no exponent or profile |
| [Mixed-spin kernel](work/mixed-spin-kernel.md) | Closed auxiliary covariance kernel proved by an explicit Racah diagonalization | Derived static identity |
| [Time-average transport](work/time-average-transport.md) | Positive spectral comparison gives a $T\log T$ bound on every late dyadic time window | Derived microscopic moment bound |
| [Power current lower bound](work/power-current-lower-bound.md) | Simultaneous slow scalar and vector gauges give $\widetilde G(z)\geq cz^{-1/7}(\log(1/z))^{-1/7}$ | Derived strongest lower transport bound |
| [Current range closure](work/current-range-closure.md) | Boundary forces approximate the spin current in susceptibility norm; zero Drude weight and frozen Euler profile | Derived microscopic absence of ballistic transport |
| [Quantitative current bound](work/quantitative-current-bound.md) | $M_2(t)=O(t^2/\log t)$ and a uniform Fourier bound; frozen profiles on scales $\ell\gg t/\sqrt{\log t}$ | Derived upper transport bound |
| [Finite-kernel quadrature](work/finite-kernel-quadrature.md) | Uniform finite-spin comparison for the exact mixed kernel | Derived estimate used in the upper bound |
| [Iterated current gauge](work/iterated-current-gauge.md) | $M_2(t)=O(t^{12/7})$ and a momentum-uniform power bound | Derived strongest upper transport bound |
| [Current source Dirichlet bound](work/current-source-dirichlet.md) | An exact quantum divergence controls the whole signed Fourier tail by $O(n/a^2)$ | Derived source estimate for the upper bound |
| [Current-area tail](work/current-area-tail.md) | Exact two-carrier tail and reversal identity retain cancellations invisible to source norms | Derived coefficient and recursion; growing-iteration bound missing |
| [Source-norm sharpness](work/source-norm-sharpness.md) | The area source's symmetric inverse-energy norm squared is of order $n$ | Derived obstruction to a source-only improvement |
| [Sequential carrier source](work/sequential-carrier-source.md) | Full cascade generator and polygon-area source explain the Dirichlet estimate | Derived continuum mechanism; quantum estimate is separate |
| [Composite carrier gap](work/composite-carrier-gap.md) | Complete absorption and polynomial inverse bounds for growing carrier channels | Derived microscopic mixing estimate |
| [Current gauge bound](work/current-gauge-bound.md) | Canonical density gauge bounds the full current Gram by twice the charge Gram | Derived microscopic identity |
| [Momentum charge dressing](work/momentum-charge-dressing.md) | Exact memory comparisons transfer current-response bounds to the weak resolvent | Derived comparison |
| [Finite-momentum slow gauge](work/finite-momentum-slow-gauge.md) | A local phase correction gives a scaled-resolvent deficit at least $c\varepsilon^{3/4}(\log(1/\varepsilon))^{-1/4}$ | Derived strongest finite-momentum constraint; deficit can still vanish |
| [Joint charge resolvent](work/joint-charge-resolvent.md) | Freezing the commuting difference flow suffices for the fundamental-to-giant comparison | Derived exact spectral criterion |
| [Mixed-flow source network](work/mixed-flow-source-network.md) | Actual joint fundamental/giant covariance has a finite mixed-spin source network and a weaker signed Laplace target | Derived exact comparison representation; fundamental sector unresolved |
| [Commuting current resolvent](work/commuting-current-resolvent.md) | Ward identity and a positive carrier Schur remainder specify the needed current estimate | Derived variational target |
| [Mixed current cancellation](work/mixed-current-cancellation.md) | Exact RLL overlaps of the difference current gain $O((a/b)^2)$ on giant probes | Derived initial matrix-element cancellation |
| [Mixed current source Gram](work/mixed-current-source-gram.md) | Complete equal-time source Gram distinguishes signed overlap cancellation from a positive resolvent bound | Derived remaining estimate |
| [Fused current source](work/fused-current-source.md) | Clock calibration cancels the leading full operator term of the fused-probe source | Derived projected-source improvement; physical remainder unresolved |
| [Target-channel elimination](work/target-channel-elimination.md) | The complementary two-target channel has inverse norm $O(a^2\log a)$ uniformly in the probe family | Derived exact Schur reduction; effective-source order matters |
| [Physical-channel rank bound](work/physical-channel-rank-bound.md) | Auxiliary tensor-rank growth controls the actual probe channel and its spin source | Derived quantitative channel bound |
| [Current-weight source lift](work/current-weight-source-lift.md) | Quadratic source cancellation survives the physical-channel lift, with higher Pauli weights retained | Derived signed-pairing bound; contact term unresolved |
| [Difference-current Fejér criterion](work/difference-current-fejer.md) | Momentum-uniform current averaging would freeze the difference flow | Conditional criterion; compatible diagonal required |
| [Selected current Poisson criterion](work/selected-current-poisson.md) | A positive current response only on the selected scale, after momentum integration, suffices for the corner | Conditional weaker target; upper estimate missing |
| [Difference-current contact capacity](work/difference-current-contact-capacity.md) | The complete scalar-charge contact capacity is of order $\log a$ | Derived sharp static order; no current-response upper bound |
| [Fixed-carrier current bound](work/fixed-carrier-current-bound.md) | The moving triangular primitive has squared norm $O_b(n^{5/3}+n^2k^2)$ | Derived quantitative primitive bound |
| [Parity-source contraction](work/parity-source-contraction.md) | The emitted even source contracts with squared norm $O(L^5r^2c^{-4})$ | Derived input to the $5/3$ primitive exponent |
| [Discrete current map](work/discrete-current-map.md) | Any all-iteration difference-current Fejér constant is at least $c_b\log a$ | Derived obstruction to constants uniform in auxiliary size |
| [Comoving transfer dispersion](work/comoving-transfer-dispersion.md) | Exact phase shows energy-current dispersion after drift subtraction and an extra residual-charge suppression | Derived equilibrium expansion; kinetic predictions conditional |
| [Nonzero-rapidity probe](work/nonzero-rapidity-probe.md) | Real rapidity adds the physical-energy phase and permits explicit higher-order dispersion tuning | Derived spectral identity; operator cancellation is separate |
| [Real-rapidity average](work/real-rapidity-average.md) | Residual heights for real-rapidity and opposite-rapidity probes have no invariant component | Derived qualitative primitive estimate |
| [Opposite-rapidity height](work/opposite-rapidity-height.md) | Tuned zero-drift ratios retain nonzero low Pauli-weight height components | Derived obstruction to inferring source cancellation from dispersion |
| [Rapidity-probe averaging](work/rapidity-probe-averaging.md) | Positive averaging has a linear primitive cost but resolves a wider phase window | Derived filter tradeoff; no corner bound |
| [KPZ profile reduction](work/kpz-profile-reduction.md) | Two explicit hypotheses imply the original profile, with physical scale $a=b/\sqrt[3]{3}$ | Conditional implication; both hypotheses open |
| [Anchor resolvent](work/anchor-resolvent.md) | Exact span Jacobi representation and momentum-uniform cutoff; shift-depth closure obstruction | Derived representation; tail Weyl function missing |
| [Weak-field transfer](work/weak-field-transfer.md) | Finite-field and zero-field weak correlations agree if \(h(t)^2t\to0\) | Derived microscopic comparison |
| [Field Drude bound](work/field-drude-bound.md) | $\mathscr D(h)\geq ch^2\log(1/|h|)$ and divergent rescaled second moments at $h\asymp t^{-1/3}$ | Derived finite-field constraint; not a zero-field counterexample |
| [Field-response hierarchy](work/field-response-hierarchy.md) | Exact odd-spin transfer hierarchy, SU(2) projection, and conservation cancellation | Derived; improved field window requires dynamical four-point control |
| [Fusion path dynamics](work/fusion-path-dynamics.md) | Exact corner amplitudes and coherent rank-one spin resolvent | Derived representation; temporal profile missing |
| [Fusion defect resolvent](work/fusion-defect-resolvent.md) | Rational Yang–Baxter branching vertex and unsuppressed adjacent-spin source weight | Derived local integrable structure |
| [Permutation-loop source](work/permutation-loop-source.md) | Exact marked two-history cycle formula and a rational counterexample to dropping interference | Derived finite-chain identity and obstruction |
| [Thermal-transfer endpoint](work/thermal-transfer-endpoint.md) | Rank-one infinite-temperature transfer has an exponentially ill-conditioned spectral projector | Derived endpoint obstruction; mixed-time resummation missing |
| [Thermal-state transfer](work/thermal-state-transfer.md) | A nonzero-temperature calculation transfers to the tracial weak profile when $\beta^2t\to0$ | Derived state comparison; thermal profile asymptotic missing |
| [Projected memory](work/memory-route.md) | Exact density resolvent and profile-sensitive memory target; a scalar power-law closure gives a different profile | Derived reduction; microscopic asymptotic missing |
| [Transport bound](work/transport-bound.md) | Optimized bilocal-charge bound excludes sublinear second-moment growth | Derived microscopic inequality; not a superdiffusion bound |
| [Boost identity](work/boost-identity.md) | Exact all-time drift response and the distinction between a state bias and a boost flow | Derived microscopic identity; profile response unproved |
| [Local current Hessian](work/local-current-hessian.md) | Exact \(Q_3\) current and coupling to energy and the next conserved charge | Derived local algebra |

## Charge optimization

| Record | Main contribution | Status |
| --- | --- | --- |
| [Static charge capacity](work/static-charge-capacity.md) | Exact full spectral-parameter capacity grows as $\log A/18$ at auxiliary cutoff $A$ | Derived optimization within the specified transfer span |
| [Slow charge current](work/slow-charge-current.md) | Exact midpoint-current Gram and endpoint-gauge obstruction | Derived; a different gauge is needed for slowdown |
| [Centroid current gauge](work/centroid-current-gauge.md) | Occupied-site centering retains a positive current cost in the odd sector | Derived obstruction |
| [Shell current bound](work/shell-current-bound.md) | Exact auxiliary-spin shell retains an order-one midpoint-current cost | Derived obstruction |
| [Cross-shell current bound](work/cross-shell-current-bound.md) | Current compression has norm $O(1/N)$ on the full high-spin tail | Derived operator estimate |
| [Midpoint coercivity](work/midpoint-peripheral-spectrum.md) | A positive full-current cost holds across the entire transfer span and constant affine endpoint gauges | Derived global obstruction |
| [Internal current gauge](work/internal-current-gauge.md) | Ordinary spectral defects collapse to endpoints; transverse insertions remain available | Derived construction |
| [Internal cut Gram](work/internal-cut-gram.md) | Exact auxiliary matrix form for internal insertion norms | Derived finite-matrix reduction |
| [Internal gauge parity](work/internal-gauge-parity.md) | Uniform real Casimir cut insertions cannot reduce the midpoint current | Derived symmetry obstruction |
| [Antisymmetric cut current](work/antisymmetric-cut-current.md) | Linear cut asymmetry retains an explicit four-spin current residual | Derived obstruction; broader gauges remain open |
| [Operator density bound](work/operator-density-bound.md) | Anchored partial densities have operator norm at most $3/4$, uniform in range and auxiliary spin | Derived unitary-suffix identity |
| [Temporal gauge bootstrap](work/temporal-gauge-bootstrap.md) | Exact Abel-gauge energy identity and finite-profile contact error | Derived reduction; explicit spatial gauges now give a power bound |
| [Cluster memory bound](work/cluster-memory-bound.md) | Exact unbounded-spin cluster channel and contact Schur form; annihilation trace obstruction | Derived reduction; boundary Weyl estimate missing |
| [Biased charge kernel](work/biased-charge-kernel.md) | Sharper $a^2$ locality scale, natural weak-field admissibility, exact all-spin contact and diagonal Gram | Derived; mixed-field Gram control missing |
| [Two-carrier current gauge](work/two-carrier-current-gauge.md) | Exact fused-phase primitive and a full scalar-current norm improvement | Derived one-step bound |
| [Two-carrier gauge algebra](work/two-carrier-gauge-algebra.md) | Local RLL derivation of the density and current gauge | Derived operator identity |
| [Two-carrier current overlap](work/two-carrier-current-overlap.md) | Exact mixed current contraction through the static kernel | Derived full spatial-sum estimate |
| [Scalar collision contraction](work/scalar-collision-contraction.md) | Uniform contraction of local scalar-current contacts under the fused channel | Derived finite-channel estimate |
| [Scalar current tail](work/scalar-current-tail.md) | Entire translated current tail is controlled; the full squared current norm is $O((\log a/a)^{1/4})$ | Derived microscopic slowdown |
| [Scalar gauge locality](work/scalar-gauge-locality.md) | Bounded density operators, polynomial primitive norm and explicit HS locality | Derived input for the power lower bound |
| [Scalar tail cancellation](work/scalar-tail-cancellation.md) | Exact detector algebra and source absorption give a full squared current norm $O(a^{-1/2}(\log a)^{1/4})$ | Derived preliminary scalar slowdown |
| [Scalar Dirichlet current](work/scalar-dirichlet-current.md) | Centered source and detector lifts improve the full squared current norm to $O(a^{-1})$ | Derived strongest scalar slowdown |
| [Abel scalar-current bound](work/abel-scalar-current-bound.md) | A two-frequency Abel spin filter gives the power lower bound without the explicit vector gauge | Derived alternate construction |
| [Response bootstrap](work/response-bootstrap.md) | Primitive cost lower bound and limitations of recursive averaging from the available return estimates | Derived scope of current bounds |
| [Residual carrier channel](work/residual-carrier-channel.md) | Exact composite endpoint resolvent and two-carrier Jacobi reduction | Derived discrete-time representation |
| [Residual carrier spectrum](work/residual-carrier-spectrum.md) | Conserved-spin subtraction lies in the closure of the coboundary range, but outside the range itself | Derived fixed-carrier spectral constraint |
| [Moving current gauge](work/moving-current-gauge.md) | Exact translation correction cancels drift but does not prove a smaller primitive or locality cost | Derived gauge and limitation |
| [Centered carrier locality](work/centered-carrier-locality-obstruction.md) | Anchor survival and a finite-dimensional bound exclude narrow drift-centered operator windows | Derived obstruction |

## Boundary spin

| Record | Main contribution | Status |
| --- | --- | --- |
| [Boundary-spin algebra](work/boundary-spin-algebra.md) | Exact bounded spin-$s$ matrix algebra in the half-chain and two-eigenvalue charge density | Derived operator construction |
| [Boundary-spin spatial law](work/boundary-spin-spatial-law.md) | Full quantum moment law converges to spherical Brownian motion on length $a^2$ | Derived spatial equilibrium limit |
| [Boundary-spin biased law](work/boundary-spin-biased-law.md) | Weak-field spatial diffusion with exact tilted sphere measure | Derived one-carrier spatial limit |
| [Joint boundary-spin law](work/joint-boundary-spin-law.md) | Common-noise spatial diffusion for every finite carrier family, with explicit pair law | Derived joint classical equilibrium limit |
| [Boundary-spin transform](work/boundary-spin-transform.md) | Exact commuting full-chain automorphism and half-chain boundary factorization | Derived integrable transformation; mixed-time response missing |
| [Boundary-transform dynamics](work/boundary-transform-dynamics.md) | Local Hamiltonian divergence and exact commutation with physical time | Derived microscopic intertwining |
| [Boundary-spin time law](work/boundary-spin-time-law.md) | Exact Hamiltonian commutator, drift and residual-force data, and physical-resolvent bridge | Derived; long-time limit missing |
| [Orientation-noise transform](work/orientation-noise-transform.md) | Invertible Gaussian-noise-preserving transformation and exact cut independence | Derived spatial Burke identity |
| [Orientation-noise reconstruction](work/orientation-noise-reconstruction.md) | Two distinct carrier paths recover the physical Gaussian spin noise | Derived nonlinear static spin functional |
| [Linear carrier reconstruction](work/linear-carrier-reconstruction.md) | Dyadic carriers approximate physical spin packets uniformly in all physical time | Derived equivalent boundary-resolvent target |
| [Boundary streaming matrix](work/boundary-streaming-matrix.md) | Exact mixed first-time form and finite-family normal modes | Derived projection; residual force remains |
| [Orientation refactorization](work/orientation-refactorization.md) | Explicit two-carrier Yang–Baxter map and commuting continuum noise transformations | Derived spatial integrable structure |
| [Noise-transform tangent](work/noise-transform-tangent.md) | Rapidity current has a heavy-tailed $L^p$, $p<2$, derivative and no finite variance | Derived singular parameter-flow law |
| [Rapidity-flow limit](work/rapidity-flow-limit.md) | Strong $L^2$ derivative matching fails; rapidity-tested matching survives | Derived obstruction and weak matching |
| [Critical transform product](work/critical-transform-product.md) | A symmetric fundamental-carrier product approximates critical-time coarse spin covariance with vanishing error | Derived microscopic time representation; growing-product limit missing |
| [Giant-generator obstruction](work/giant-generator-obstruction.md) | The whole positive-giant charge span cannot approximate the Hamiltonian in susceptibility norm | Derived strong-generator obstruction |
| [Trotter fusion source](work/trotter-fusion-source.md) | Real-rapidity fusion retains coherent mixing and full trace weight outside fixed giant windows | Derived restriction on the critical product |
| [Temporal spin sector](work/temporal-spin-sector.md) | Exact source-weight transfer and Jordan memory obstruct simple temporal-sector closure | Derived forward-channel structure; mixed product unresolved |
| [Finite-tail rapidity tangent](work/finite-tail-rapidity-tangent.md) | Differentiated finite-tail processes converge with explicit parameter losses | Derived finite-window result |
| [Boundary charge phase](work/boundary-charge-phase.md) | Exact common-noise scalar charge phases and non-Gaussian collective cell law | Derived static charge-field limit |
| [Weak current form](work/weak-current-form.md) | Corrected singular tangent matches microscopic common-cut current tests | Derived weak initial-current form; no process closure |
| [Carrier Gaussian core](work/carrier-gaussian-core.md) | Exact Gaussian Sobolev threshold and a graph obstruction for the ordinary cylinder current form | Derived domain constraint |
| [Area current regularization](work/area-current-regularization.md) | A rough-path area shift realizes the current insertion but changes the stationary enhanced-noise law | Derived geometric regularization and limitation |
| [Regularized rapidity flow](work/regularized-rapidity-flow.md) | Commuting rapidity maps generate a closed Gaussian-preserving Koopman group at each positive label | Derived continuum dynamics |
| [Regularized time Lax](work/regularized-time-lax.md) | Temporal Lax connection, fractional current bound, exact scaling and a scalar spectral target | Derived fixed-label dynamics; singular clock unresolved |
| [Centered current kernel](work/centered-current-kernel.md) | A fast spatial boundary layer preserves the corrected microscopic future response and full contact | Derived initial bilinear-form comparison |
| [Stationary pair matrix law](work/stationary-pair-matrix-law.md) | Finite two-spin representation of the actual stationary quantum rapidity derivative | Derived operator identity |
| [Stationary tangent Schatten bound](work/stationary-tangent-schatten-bound.md) | Uniform weak-$L^2$ tail and bounded regularization in every $L^p$, $p<2$ | Derived matrix estimate |
| [Stationary quantum tangent](work/stationary-quantum-tangent.md) | Stationary derivative matching proves microscopic giant-charge-flow convergence at fixed positive label | Derived dynamical limit; fundamental boundary excluded |
| [Boundary charge dispersion](work/boundary-charge-dispersion.md) | Exact finite-spin clock correction and a uniform small-label match of dressed giant energies | Derived dispersion match; no corner flow limit |
| [Giant local-charge kernel](work/giant-local-charge-kernel.md) | Exact quadratic kernel proves divergent $L^p$ cylinder generators at the singular boundary | Derived strong-generator obstruction |
| [Ultraviolet generator fluctuation](work/ultraviolet-generator-fluctuation.md) | The rescaled divergent quadratic component has an independent Gaussian spatial limit | Derived static ultraviolet law |
| [Stochastic spin Lax](work/stochastic-spin-lax.md) | Linear cocycle, charge/lognorm identity, and a positive non-Poisson zero process | Derived spatial spectral construction; Bethe identification open |
| [Lax–Bethe fluctuation](work/lax-bethe-fluctuation.md) | Dressed covariance and selected extensive third charge cumulants match exactly | Derived thermodynamic fluctuation correspondence |
| [Finite transfer Lax](work/finite-transfer-lax.md) | Tracial finite-chain transfer eigenvalues converge to the Brownian Lax trace in holomorphic law | Derived microscopic spectral bridge |
| [Periodic Lax spectrum](work/periodic-lax-spectrum.md) | Periodic zero statistics, discriminant intensity and exterior-sector Baxter WKB convergence | Derived spectral limit; interior root measure unresolved |
| [Brownian Pitman reduction](work/brownian-pitman-reduction.md) | Exact radial Pitman law and a two-carrier Jacobi gap; hidden torsion prevents scalar queue closure | Derived spatial reduction |
| [Lax norming dynamics](work/lax-norming-dynamics.md) | Time evolution of boundary amplitudes, projective data and norming residues; full-path noise reconstruction | Derived time-sensitive spectral representation |

## Index chain

| Record | Main contribution | Status |
| --- | --- | --- |
| [Finite-window primitivity](work/finite-window-primitivity.md) | Reverse-role absorption reconstructs physical half-chain observables from independent cut factors | Derived fixed-auxiliary completeness |
| [Cut rapidity chain](work/cut-rapidity-chain.md) | The full charge flow is conjugate to a nearest-neighbor quantum spin-$s$ harmonic-Casimir chain | Derived fixed-auxiliary dynamics |
| [Uniform quantum current](work/uniform-quantum-current.md) | Integrated point-current variance is at most $CT\sqrt{\log(e+\min(a,T))}$, uniformly in auxiliary spin | Derived quantum bound and positive spin-resolvent sum rule |
| [Uniform rapidity discretization](work/uniform-rapidity-discretization.md) | Critical-time packet dynamics has an explicit finite-word approximation uniform in auxiliary spin | Derived time-discretization error |
| [Finite rapidity network](work/finite-rapidity-network.md) | Centered-word covariance is an exact finite trace over independent auxiliary factors | Derived coherent circuit representation |
| [Growing-spin classical comparison](work/growing-spin-classical-comparison.md) | Quantum and selected classical cut-spin packets agree at $t=TN^{3/2}$ if $N^{15}=o(\log\log\log a)$ | Derived growing-time semiclassical window; physical Hamiltonian comparison open |
| [Prefix-channel saturation](work/prefix-channel-saturation.md) | The full physical-to-cut reconstruction error is one exact finite-channel total-spin return | Derived microscopic identity |
| [Spatial-channel comparison](work/spatial-channel-comparison.md) | Quantitative spatial channel matching gives growing-spin physical-source reconstruction and an explicit calibrated-charge diagonal | Derived source and charge-to-classical comparison |
| [Euler carrier drift](work/euler-carrier-drift.md) | Discrete boundary transformations translate coarse spin at velocity $4\chi_a$ | Derived fixed-auxiliary Euler limit |
| [Cut carrier reconstruction](work/cut-carrier-reconstruction.md) | Physical and cut-chain coarse spin fields agree uniformly in all physical times | Derived observable equivalence; no growing-auxiliary rate |
| [Sequential Ishimori flow](work/sequential-ishimori-flow.md) | The actual continuum group induces a collision-free logarithmic spin chain | Derived selected critical-endpoint dynamics |
| [Sequential carrier reconstruction](work/sequential-carrier-reconstruction.md) | Inverse Darboux products make the bilateral cut algebra reducing for the time group | Derived deterministic index-chain factor |
| [Sequential spin resolvent](work/sequential-spin-resolvent.md) | Finite carrier-path sources approximate physical-spin covariance and resolvents uniformly in time | Derived source representation |
| [Continuum carrier drift](work/continuum-carrier-drift.md) | Direct classical residual closure gives the transformation-index Euler velocity $4\xi^2/3$ | Derived continuum Euler limit |
| [Continuum spin-chain packet](work/continuum-spin-chain-packet.md) | Ward identity and variance saturation identify physical long-wave spin with selected Ishimori spin | Derived all-time observable equivalence |
| [Ishimori–Ablowitz–Ladik map](work/ishimori-ablowitz-ladik.md) | Discrete Hasimoto coordinates retain phase and reconstruct the physical noise | Derived coordinate identification at the Cauchy endpoint |
| [Axial stochasticization](work/axial-stochasticization.md) | Independent azimuthal averaging changes the two-point function and freezes on Hamiltonian time | Derived obstruction to a scalar Markov replacement |
| [Pair Koopman spectrum](work/pair-koopman-spectrum.md) | Exact rotational decomposition retains all phases of the two-spin vertex | Derived pair spectrum; many-bond dynamics unresolved |
| [Periodic spin spectral measure](work/periodic-spin-spectral-measure.md) | Action-angle frequencies and reconstructed spin weights give a positive covariance measure | Derived finite-ring representation; thermodynamic limit missing |
| [Potapov spin ensemble](work/potapov-spin-ensemble.md) | Positive matrix spectral data have an explicit iid-spin law, reconstruction and closed time evolution | Derived finite-ring stationary integral |
| [Thermodynamic norming source](work/thermodynamic-norming-source.md) | Evaluated Cauchy source-projection density and a slow temporal estimate for large spectral labels | Derived projection-family law; coherent physical source unresolved |
| [Norming-source temporal regularity](work/norming-source-temporal-regularity.md) | Near-quadratic frequency tail and all fractional moments below two; explicit divergent second-moment endpoint | Derived direct-sum temporal bound |
| [Norming-source coherence](work/norming-source-coherence.md) | Coherent smooth source sums have squared norm at least of order $\sqrt L$ | Derived obstruction to the proposed uniform Gram bound |
| [Transported-source capacity](work/transported-source-capacity.md) | Exact full-span projection loses local spin mass but has an explicit macroscopic packet kernel | Derived optimized static source capacity |
| [Norming-frame reconstruction](work/norming-frame-reconstruction.md) | A bounded local spectral frame reconstructs physical spin strongly, uniformly over same-ring evolution time | Derived complete source replacement |
| [Norming-density current](work/norming-density-current.md) | Local scalar continuity, explicit spatial current noise, and reconstruction of physical vector current and torque | Derived exact balance; temporal covariance open |
| [Transported-source time law](work/transported-source-time-law.md) | Covariant endpoint equation and a positive temporal estimate for an actual block-spin source | Derived full-source spectral bound |
| [Transported-current drift](work/transported-current-drift.md) | Compensated sources have explicit static and full weak temporal kernels, with cubic drift and spectral-parameter mixing | Derived physical source form; positive spectral width unresolved |
| [Compensated-source current](work/compensated-source-current.md) | Neighboring-anchor cancellation gives positive packet control above frequency $\delta^2\sqrt{\log(1/\delta)}$ | Derived full-source estimate; $\delta^3$ scale open |
| [Compensated-source force](work/compensated-source-force.md) | Explicit high angular harmonics lie outside the source span and survive same-cut label averaging | Derived positive complementary-force kernel |
| [Compensated-force capacity](work/compensated-force-capacity.md) | Complete continuum label optimization retains a sharp positive complementary-force cost at nonzero momentum | Derived static obstruction; time regularization remains possible |
| [Singular-source memory](work/singular-source-memory.md) | Actual Schur memory and Dirichlet domain lifts retain the singular force and give an all-frequency resolvent floor | Derived positive variational target; cubic-scale lift missing |
| [Commuting-flow current gauge](work/commuting-flow-current-gauge.md) | Chiral Abel filtering preserves physical-spin correlations uniformly in Ishimori time and retains trial contact | Derived two-flow gauge and admissible filter window |
| [Chiral current area](work/chiral-current-area.md) | Ordinary filtered current splits into a controlled square-integrable term and an explicit nonlinear area force | Derived physical current identity; remaining response open |
| [Quantitative cross-current](work/quantitative-cross-current.md) | Ordinary perpendicular Abel and Cesàro current means decay at an explicit $L^p$ power | Derived actual current rate; unregularized $L^2$ question open |
| [Cross-current positive response](work/cross-current-positive-response.md) | Higher integrated-current moments convert the rate into a positive joint-frequency bound and fractional chiral primitive | Derived regularized $L^2$ estimate; critical-scale losses remain |
| [Fejér current growth](work/fejer-current-growth.md) | Actual time-averaged spatial current has logarithmic Fejér growth and a positive packet resolvent bound | Derived spatial control; bounded Fejér criterion open |
| [Energy–spin source](work/energy-spin-source.md) | Bounded nonlinear source outside the transported span retains a $2/3$ long-wave spin fraction | Derived static source and product-defect identity |
| [Transported-form resolvent](work/transported-form-resolvent.md) | A selfadjoint completion of the weak kernel has an evaluated resolvent and a non-KPZ tuned profile | Derived closed-surrogate exclusion; no physical counterexample |
| [Twisted-spin flow](work/twisted-spin-flow.md) | Spatial twist identifies marked density with a local chiral spin flow and gives its exact magnetic current curve | Derived oriented stationary construction |
| [Twist hierarchy](work/twist-hierarchy.md) | Monodromy phase generates the commuting partner; positive-label tangents construct a selected critical hierarchy | Derived local, finite-ring and selected-flow structure |
| [Chiral Euler source](work/chiral-euler-source.md) | Fixed-radius discrete Euler drift and an independent Gaussian ultraviolet residual of the continuous generator | Derived static statement; continuous Euler transport is now supplied by the resumed result |
| [Twist-invariant spectrum](work/twist-invariant-spectrum.md) | Twist characters have radial joint spectra and exact cross-flow regularization; invariant-sector correlations converge modulo common invariants | Derived actual spectral theorem; vector spin frame retained |
| [Scalar cross-flow capacity](work/scalar-cross-flow-capacity.md) | Exact optimization of all perpendicular spectral filters tracks their source-contact loss | Derived actual variational formula; scalar smoothing alone insufficient |
| [Vector-frame resolvent](work/vector-frame-resolvent.md) | Three-component physical frame gives an explicit positive exterior-spin Schur response and vector curvature | Derived operator reduction; uniform response estimate open |
| [Flat-frame response](work/flat-frame-response.md) | Actual commuting frame extension gives positive Cauchy-averaged dressed-current smoothing | Derived extended response; ordinary singular-current remainder retained |
| [Frame-corrector temporal limit](work/frame-corrector-mixing.md) | Ordered spatial corrector proves equality of invariant projections and the full physical $L^2$ weak temporal limit | Derived qualitative physical theorem; no invariant-triviality or hydrodynamic rate |
| [Frame-corrector spatial Gram](work/frame-corrector-spatial-gram.md) | Exact anchor covariance quantifies coherent susceptibility and gives uniform packet moment estimates | Derived spatial norm law; point correctors cannot be summed independently |
| [Packet-frame comparison](work/packet-frame-comparison.md) | Physical and covariant critical-time packet resolvents agree for labels larger than $\sqrt{N\log N}$ | Derived growing-scale comparison; fixed critical label open |
| [Critical spatial twist](work/critical-spatial-twist.md) | Fixed critical labels give a Brownian SU(2) gauge and an actual cubic-time comparison with the proved chiral translation | Derived; temporal-frame coupling remains open |
| [Radial-step discretization](work/radial-step-discretization.md) | Quantitative Euler-time approximation on an explicit shrinking step sequence | Derived time comparison; compatible discrete estimate now supplied by the resumed result |
| [Invariant spin projection](work/invariant-spin-projection.md) | Sharp positive gradient criterion, finite-cylinder joint-primitive obstruction, and bilocal Yangian residual bound | Derived criterion and restricted no-go results; invariant mass open |
| [Two-time energy Toda equation](work/two-time-energy-toda.md) | Exact energy equation and exterior tangent transversality | Derived local dynamical identity; singular moments retained |
| [Two-time spin field](work/two-time-spin-field.md) | Traveling-wave Landau–Lifshitz identity, explicit first-derivative law, and generating single-spin time germ | Derived physical-field reconstruction; statistical asymptotic open |
| [Antiparallel chiral scattering](work/antipodal-chiral-scattering.md) | Controlled local flat-cylinder limit and positive vector-current regularization in the limiting model | Derived local mechanism; full-chain transfer missing |
| [Stopped chiral current](work/stopped-chiral-current.md) | Moving-cylinder comparison gives summable positive first-encounter averages for the actual chain | Derived stopped estimate; exit and reentry remain |
| [Current-crossing intensity](work/current-crossing-intensity.md) | Exact stationary entry flux, exterior bias, and finite-excursion first-moment bound | Derived full-chain crossing measure; pulse covariance open |
| [Scattering pulse bound](work/scattering-pulse-bound.md) | Incoming flux bias gives a logarithmic stopped-impulse second-moment estimate | Derived actual entry estimate; no renewal assumption |
| [Stationary current pulse](work/stationary-current-pulse.md) | Full current splits into an $L^2$ remainder and pulses with finite diagonal impulse intensity | Derived decomposition; actual return response now controlled in the resumed result |
| [Potapov kernel comparison](work/potapov-kernel-comparison.md) | Exact matrix growth kernel has a singular Wishart interpretation and an explicit time-intertwining defect | Derived kernel and boundary obstruction |
| [Boundary-intertwining obstruction](work/boundary-intertwining-obstruction.md) | Full source-preserving conditional intertwining forces autonomous old spins | Derived exact no-go; two-point-only and asymptotic kernels remain possible |
| [Critical ring limit](work/critical-ring-limit.md) | Periodic chains converge to the selected stationary flow, with local spin spectral measures and fixed-scale Schwartz tests | Derived full thermodynamic identification; long-time limit missing |
| [Periodic Bäcklund branch](work/periodic-backlund-branch.md) | The stable periodic branch preserves product measure and commutes with the complete finite-ring flow | Derived symplectic transformation |
| [Periodic Bäcklund limit](work/periodic-backlund-limit.md) | The periodic projective direction converges exponentially in mean square at fixed nonzero rapidity | Derived common local approximation |
| [Commuting chain selection](work/commuting-chain-selection.md) | Simultaneous transformation invariance identifies stationary path limits without a cylinder-core or general ODE uniqueness theorem | Derived selection lemma and application |
| [Critical-chain uniqueness](work/critical-chain-uniqueness.md) | Integrated singular stiffness has nearly linear bounds, while the positive-temperature uniqueness class is empty at the iid endpoint | Derived endpoint estimate; uniqueness remains open |
| [Ablowitz–Ladik spectral law](work/ablowitz-ladik-spectral-law.md) | Exact transfer increment law and Lyapunov exponent under the iid Cauchy state | Derived stationary spectral formula |
| [Regularized current resolvent](work/regularized-current-resolvent.md) | Time-integrated current variance is at most $CT\sqrt{\log(e+T)}$ | Derived long-time bound; KPZ scale unresolved |

## Giant-string route

| Record | Main contribution | Status |
| --- | --- | --- |
| [Integrable route](work/integrable-route.md) | Failure of a Markov shortcut, singular string limit, residual slow-mode hierarchy | Exact finite-volume calculation and conditional TBA analysis |
| [Giant-string measure](work/giant-string-measure.md) | Explicit susceptibility weight of mass \(1/4\) and algebraic free-streaming velocity tail | Derived equilibrium TBA limit |
| [Giant-string drift](work/giant-string-drift.md) | Common velocity shift under a finite scaled energy-current bias, with uniform control of the string sum | Derived within TBA; fluctuating-field boost covariance unproved |
| [Nonthermal boost](work/nonthermal-boost.md) | Common-frame covariance for small nonthermal giant-shell fields | Derived within TBA/GHD; does not select the two-field coupling |
| [Giant diffusion](work/giant-diffusion.md) | Full continuum diffusion form, surviving off-diagonal coupling, and screened source-edge bound | Derived GHD coefficient limit; microscopic fluctuation law missing |
| [Spin diffusion resolvent](work/spin-diffusion-resolvent.md) | Global spin-domain bound and non-KPZ profile of the complete linear surrogate | Derived surrogate exclusion; not a microscopic counterexample |
| [Giant current vertex](work/giant-vertex.md) | Full nonlinear current Hessian, resonant null condition and singular spin/current projection | Derived TBA vertex; nonlinear resummation missing |
| [Zero-field boundary](work/zero-field-boundary.md) | Susceptibility escapes finite giant labels as the field ratio vanishes | Derived singular-limit constraint |
| [Spin boundary dynamics](work/spin-boundary-dynamics.md) | Regulated boundary conservation, full pressure force and residual memory | Derived within Euler GHD; orientation and fluctuation limits missing |

## Static law and effective model

| Record | Main contribution | Status |
| --- | --- | --- |
| [Critical-cell fluctuation](work/critical-cell-fluctuation.md) | Exact Gaussian spin limit and failure of independent frozen-charge giant counts | Derived static constraint |
| [Collective static law](work/giant-static-law.md) | Exact SU(2) cell law, surviving magnetic descendants, and nonlinear entropy/tilt contraction | Derived collective law; spatial giant-label measure unconstructed |
| [Hydrodynamic route](work/hydrodynamic-route.md) | Coupling selection, symmetry, boost and matrix Burgers analysis | Effective-model derivation; microscopic matching missing |
| [Matrix route](work/matrix-route.md) | Auxiliary coupled-KPZ construction and tangent response; limits of matrix Cole–Hopf methods | Effective-model result; microscopic identification missing |

The derivations are exploratory and have not undergone independent review. No numerical simulation was performed. Targeted exact-arithmetic calculations resolve the [local Pauli coefficient](work/local-current-algebra.py) and a [permutation-history interference coefficient](work/permutation-source-coefficient.py).

## Continuation

The central target is the momentum-averaged low-frequency resolvent in [the equivalence theorem](work/resolvent-criterion.md). The [conditional profile theorem](work/kpz-profile-reduction.md) isolates two remaining statements: a fundamental-to-giant comparison on one compatible diagonal, and the stationary KPZ profile of the selected Ishimori chain. Fixed-positive-label dynamics and the all-time long-wave spin reconstruction are already available. Their singular boundary and the long-time profile remain open.

The complete linear giant surrogate is excluded as a source of the KPZ profile. A viable nonlinear boundary theory must retain orientation and residual pressure memory. It can target the proven weak-field transfer window or work directly at zero field. The rational fusion-defect vertex supplies a separate exact organization of the same coherence problem. None of these constructions yet identifies the stationary profile.

The quantum comparison has both a positive selected-current criterion and a direct source route. Polynomial prefix reconstruction and regularized-current matching reach a common static/mesoscopic diagonal; critical-time propagation remains open. The new complete quantum contraction acts on a different specified source from the fixed-probe difference-current response. On the classical side, positive-power current decay, quantitative locality and the joint Euler law are established, but the logarithmic spatial packet bound is not a bounded susceptibility theorem. The evaluated $B$ frame does not determine the critical $A$ frame. These spatial and critical-time responses remain the next targets; no numerical transport computation needs resumption.

## Quota-limited continuation

Owner requested pausing at about 1% weekly quota remaining; the live read returned 0%, and that natural batch was closed as `c26ef87`. Owner subsequently resumed the goal. See [the current handoff](HANDOFF.md) and [resumed report](output/report.md#resumed-result).

That batch retained [fixed-order spatial comparison](work/fixed-order-spatial-comparison.md), [polynomial prefix reconstruction](work/polynomial-prefix-reconstruction.md), [typical spin-edge source](work/periodic-spin-edge-source.md), [radial current Gram](work/radial-current-gram.md), [large-radius bond-current contraction](work/large-radius-bond-current.md), [dilation master flow](work/dilation-master-flow.md), [adjacent-gap transfer](work/adjacent-gap-transfer.md), [defect spectral invariant](work/defect-spectral-invariant.md), [crossover flux](work/crossover-flux-law.md), [pulse return roof](work/pulse-return-roof.md), [local Potapov clock](work/local-potapov-clock.md), and [spectral-window source](work/spectral-window-source.md). Its then-conditional return closure and current iteration have now been advanced by the resumed result above. The historical quota pause ended with Owner's resumption; the conjecture remains unresolved.
