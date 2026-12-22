# Stationary KPZ research report

Date: 2026-11-15. **Verdict: unresolved.** The exploration has neither proved nor disproved the specified zero-field XXX-chain limit. The adopted microscopic bounds remain $ct^{5/7}(\log t)^{-1/4}\leq M_2(t)\leq Ct^{12/7}$ at every sufficiently large time, with the stronger dyadic-average lower bound $cT^{8/7}(\log T)^{-1/7}$. The normally convergent rational series is now identified with the fixed-time physical XXX spin source, relative to the adopted finite-temperature master equation. The direct route therefore has a controlled microscopic representation and still lacks its collective KPZ asymptotic. The classical and comoving routes retain their unresolved propagation, moment, and feedback estimates. All new derivations await independent review.

Owner ended this batch at its compute budget on 2026-11-15 and requested a pause. The saved [handoff](../HANDOFF.md) records the continuation priority and completed branches. The research goal remains unresolved.

## Source evolution and cancellation

The strongest new result is [exponential growth of the complete original order-one spin source](../work/rational-order-one-growth.md). After both source families, all same-order contour pieces, the counting Hessian, spatial difference and static subtraction, it obeys
\[
\log|S_1(m,t)|
=\gamma t+m\log R_*+O_B(m^2/t+\log t),
\qquad 1\leq m\leq Bt^{2/3},
\]
where
\[
\gamma^2=\frac{13\sqrt{13}-35}{18},\qquad
R_*=\frac{\sqrt{13}-1}{\sqrt{13}+11}.
\]
[The old-anchor saddle](../work/rational-negative-anchor-growth.md) has an exact contour maximum certificate and a nonzero leading coefficient. The actual free-line contribution is subexponential: its projected terms have polynomial bounds, and [the outer source channel](../work/rational-outer-anchor-channel.md) has an inverse branch on the complement of a real spectral slit. Thus recombining contour pieces at order one does not remove the exponential. Physical boundedness forces
\[
\sum_{n\geq2}S_n=-S_1+O(1),\qquad
\sum_{n\geq1}|S_n|\geq2|S_1|-1.
\]
Cancellation must therefore occur across original orders, and the absolute order sum is exponentially large even on the KPZ spatial window. This is not growth of the physical correlation or an evaluation of the full zero-fugacity source. It makes an exact collective resummation the main asymptotic priority.

[The elementary two-source evolution](../work/rational-one-source-channel-evolution.md) closes exactly through two projected functions $F_M,G_M$ and their boundary values. Their common boundary drive is $e^{-it}i^M J_M(t)$, and their actual physical-divider norm satisfies
\[
\int_{\mathbb R}\left(
|F_M(1/2+iy,t)|^2+|G_M(-1/2+iy,t)|^2
\right)dy\leq2\pi M+4\pi\sqrt{|t|}.
\]
The derivative norm is exactly $4\pi M^2+2\pi t^2$. These estimates retain the essential phase and both source families. The complete marked one-row density separates into controlled projected terms and an explicit translated phase; the latter is kept.

[Source elimination](../work/rational-source-elimination-channel.md) extends this to one exact integration in every compact marked-pair density. Partial fractions have a finite pole alphabet, at most double poles and no polynomial remainder. Their complete residues multiply signed Cauchy-projection kernels whose jumps retain the actual row/source contact phases. [Same-family source contacts](../work/rational-source-string-contact.md) generate length-$s$ phases $b_{M,t/s}(v/s)^{-1}$, with the full determinant column block and external rational interactions retained. Their projected norm is at most $2\pi sM+4\pi\sqrt{s|t|}$. A fully integrated length-two contact has nonzero time-four spin coefficient, so this family is not universally null. Repeated elimination still produces spectator-dependent coefficients and compositions of projections; a closed uniformly controlled operator for the whole source is missing.

The compact pair itself has [an exact four-node stencil and source evolution](../work/rational-pair-source-phase.md). A fixed finite rational source span cannot be invariant under the dispersion, and the gauge-normalized phase requires Laurent bandwidth proportional to time on a fixed source circle. [The exact pair vertex](../work/rational-pair-vertex-closure.md) is decomposable but depends on every spectator. Its direct Gaussian extension separates a $d^{-4}(d^2-1)^{-2}$ pair-center factor whose singularity cancels only with confluent determinant zeros; bounded auxiliary second moments therefore cannot transfer unchanged. A local Gaussian fermion closure preserving the original sources also cannot reproduce its nonzero quartic vertex. These are restrictions on stated representation classes, not impossibility theorems for a general Fredholm or finite matrix jump formulation.

[The complete-train negative resummation](../work/rational-complete-train-negative-resummation.md) writes the positive-chain multiplier as a finite sum of the universal shift resolvent $H(x)=\sum_{h\geq0}4^{-h}/(x+h)$. It sums both negative endpoint bands, gives every deep-pole residue explicitly, and proves an absolute depth bound $C_{L,m,t}4^{-d}(1+d)^L$ at fixed terminal length. [The actual compact source norm](../work/rational-compact-train-length-bound.md) has Gaussian decay in terminal length beyond $O(t+m)$, also after summing positive-chain depth. These results close the complete one-train telescope:
\[
\sum_{n\geq2}Q_n^{[1]}=\sum_{L\geq2}(\mathcal F_L+\mathcal N_L).
\]
Free and negative stopping terms remain grouped at each terminal length. The estimate does not assert their separate absolute length sums, dominance of one-train contributions, or the large-time cancellation of the full physical source.


## Full anchor fugacity source

The one-mark result now extends to the whole auxiliary positive-anchor fugacity family in the specified chamber. [Multiple-anchor transport](../work/rational-multiple-anchor-transport.md) retains all deleted-source markers and controls mutual source contacts through exact common-top zeros. [The higher-mark telescope](../work/rational-higher-marked-anchor-telescoping.md) then gives every derivative at fugacity one: $j$ marked anchors leave $j$ compact decorated pairs and $n-3j$ ordinary singleton rows, with $n-j$ remaining sources and coefficient

\[
\frac{2^{-n}}{(n-3j)!}\frac1{\ell!r!},
\qquad \ell+r=n-j.
\]

The pairs are ordered; the Taylor factor $1/j!$ is inserted only when reconstructing the fugacity polynomial. This recovers the full nonempty positive-anchor family counted once, rather than only its marked-occurrence sum.

The reconstruction also has [a uniform analytic majorant](../work/rational-marked-series-convergence.md). [Polynomial clearing and controlled division](../work/rational-decorated-pair-polynomial-bound.md) preserve both source alternants and remove apparent pair-center poles, uniformly over the number of pairs. The result is

\[
|\partial_\zeta^j\mathscr P_n(1)|
\leq C\exp[-cn^2+Cn(1+m+|t|)+Cm].
\]

Thus the order sum is normally convergent and entire in time and anchor fugacity. Its full physical counting/spatial operation and static subtraction retain the sufficient cutoff $n=O(t+m)$. The fugacity is auxiliary; its components are not asserted to be separate positive physical distributions.

[The temporal grading](../work/rational-anchor-temporal-grading.md) supplies an additional exact structure. Mark order $j$ begins no earlier than time degree $j(M+j)$, and its entire pair-origin block is a Bessel-minor operation at time $t/2$ with the actual source amplitude retained. The static source is fugacity independent. These are identities and convergence controls, not evaluations of the critical long-time behavior.

The full anchor family is therefore now represented with its normalization and convergence established. What remains is its collective asymptotic on the $t^{2/3}$ spatial scale, including the actual source weight and the scale constant. The specified KPZ conjecture remains unresolved; the new derivations await independent review.

## Joint anchor transport and marked resummation

The deleted-source reference can now be treated as part of an exact integrated operation. [The joint-anchor theorem](../work/rational-joint-source-anchor.md) identifies the decorated overlap with its parent positive/negative double-anchor block. [The complete inherited signed-product theorem](../work/rational-inherited-product-transport.md) replaces the entire spectator operation by a finite compact-contour/merger expression, then transports the promoted root after source integration. This includes the old reference to the deleted source and all lower attachments. The resulting complete value is independent of the deleted source's original radial rank.

The reference loop itself is not zero. [A directed complete calculation](../work/rational-old-reference-nonzero.md) retains both source families, the physical repeated-row phase, the spin mark and static subtraction. Its specified remaining-order-four overlap has quadratic spin coefficient $-195/32$ after the remaining-source sector sum, before the original positive-anchor and history weights. Thus deleting that term would change the marked source; the joint regrouping is necessary.

The regrouping leads to [an exact all-length telescope at each fixed order](../work/rational-marked-anchor-telescoping.md):

\[
F_{N,L}=\sum_{j=0}^{N-L}G_{N,L+j},
\qquad
\sum_{L=2}^{N}G_{N,L}=F_{N,2}.
\]

Consequently the unrestricted sum with one distinguished long-train positive-anchor occurrence at parent order $N+1$ reduces to a canonical compact decorated pair and $N-2$ ordinary singleton rows, with coefficient $+1/2$ times the explicit reduced source normalization. The actual first determinant, two modified second-kernel rows, physical phases and spin operation remain. This identity counts a leaf once for each positive anchor it contains; it does not yet give the whole nonempty-anchor family counted once.

A separate [complete-train history resummation](../work/rational-complete-train-anchor-resummation.md) sums consecutive positive deletions into a generalized hypergeometric multiplier. Its negative-anchor stopping branches remain in the exact finite-order identity. [The multiplier's sharp length envelope](../work/rational-anchor-resummation-length-bound.md) satisfies

\[
|\mathcal A_L(v;q)|\leq S_L,
\qquad
S_L\sim2\sqrt{2/\pi}\,4^L L^{-3/2}.
\]

The bound is uniform on the terminal free contours and has an explicit positive-integral proof. It controls this resummed factor only. The remaining source norms, negative stops, repeated marked-anchor operation and collective long-time limit are still unestimated. No scale constant or stationary KPZ profile has been identified; the verdict remains unresolved and the new derivations await independent review.

## Integrated transport and partition formula

The contour representation now has a [fixed-order absolute-integrability theorem](../work/rational-chamber-absolute-integrability.md). When $p$ physical rows escape in any arrangement of large clusters, the complete rational density has degree at most $-3p$. An ordered-gap argument handles simultaneous and hierarchical escape. Thus individual bare leaves and their compact source/anchor integrals are absolutely convergent at each original order. The constants are not controlled uniformly in order or time.

This makes the [closed finite partition formula](../work/rational-train-partition-sum.md) possible: row labels and cutoff chronology disappear, leaving source factorials, a $1/k!$ sum over ordered train-length compositions, the universal Cauchy determinant, and the exact signed root operation

\[
\int_{\Re v=1/2}\frac{dv}{2\pi i}
-\sum_j\oint_{v\sim q_j-1}\frac{dv}{2\pi i}.
\]

The complete joint source weight remains inside this operation. The theorem applies to the controlled physical finite window; it does not justify an independent absolute sum over arbitrarily many trains.

Inherited anchor circles can now be transported in two substantial regimes. [The complete-train theorem](../work/rational-anchor-contour-transport.md) covers every permitted consecutive anchor chain. [The free-spectator theorem](../work/rational-free-spectator-transport.md) allows one decorated train with arbitrary ordinary spectators on the common vertical line. Every crossed source contact vanishes after its own source integral, with the mixed denominators and exact row/source phase cancellation retained. The rational kernel insertion remains. The [multiplicity result](../work/rational-anchor-history-multiplicity.md) consequently loses its row-cutoff ambiguity in the covered cases, while source-rank and first-anchor restrictions remain explicit.

General interacting transport has a concrete extra term. [The decorated-collision theorem](../work/rational-decorated-train-collision.md) proves new overlap poles that the ordinary double-alternant cancellation does not remove. Their residues involve a union spectral mesh and derivative Cauchy rows, while the physical row multiset and its phases remain distinct. A decorated length-three train against a singleton gives a generically nonzero complete residue with coefficient $1/48$. These terms must be retained or canceled in the full source/history sum before a simpler transport recurrence can be used.

On the Bessel-block route, [source integration gives local analytic continuation](../work/rational-source-integrated-continuation.md) independent of the original tiny source radius. It also yields an exact contact jump whose phased loop vanishes. However, [the actual one-row marked block](../work/rational-marked-source-obstruction.md) retains a shifted essential singularity at momentum coordinate $x=1/2$ after both source families, counting differentiation, the spatial stencil and time subtraction. Its anchor loop is nonzero. Thus source integration alone does not supply a unit-disk Hardy amplitude; explicit shifted-source corrections or collective cancellations are necessary.

These results narrow the problem to integrated old-anchor/decorated-overlap terms and their growing-time behavior. They do not identify a limiting kernel, the scale constant, or the specified stationary KPZ density. The verdict remains unresolved, and the new derivations await independent review.

## Anchor operation and remaining cancellation

The [complete shifted-source anchor](../work/rational-shifted-source-anchor.md) now has an exact deletion law: removing a train's top row and its matching shifted source multiplies the normalized shorter density by $-1/(2n^2)$ and inserts one or two explicit rows in the second kernel. The counting Hessian, spatial difference and time subtraction commute with this operation. The longer-train formula retains the third kernel pole at $b-1$; omitting it would give an incorrect insertion.

[Consecutive anchors](../work/rational-anchor-chain.md) propagate through Schur elimination of a discrete second-difference matrix. For a complete initial length-$s$ train and a permitted chain of $h\leq s-1$ removals, the exact multiplier of the ordinary shorter train is

\[
\frac{(-1)^h(s+1)}{4^h(s-h+1)h!(h+1)!}
\frac{P_q(v)P_q(v+1)}{P_q(v+h)P_q(v+h+1)},
\]

where $P_q$ contains the surviving common source coordinates and $v$ is the final top. This is a local ordered-residue identity. It does not place that top on the original lower-order row contour.

The [history count](../work/rational-anchor-history-multiplicity.md) removes a separate combinatorial uncertainty. Every ordered labelled train partition has one deterministic chamber history. A distinguished anchor has exactly $nr$ lifts, reducing the normalized coefficient to $-1/2$ times an induced-contour average, or $+1/2$ with the chamber crossing sign. The source-circle ranks, cutoff order, marker references and kernel insertions remain in this average. A first-anchor selector or equivalent weight is still needed to count each nonempty-anchor family once. Consequently these identities have not yet become a scalar recurrence for the physical coefficients.

The [pair boundary prescription](../work/rational-pair-boundary-chamber.md) is now complete at finite contours. A common left detour centers every free length-two train without crossing a pole. Its right-detour counterpart retains the whole source band and all old-anchor upper joins. The translated loop from a pair joined above an old unshifted anchor vanishes exactly; shifted channels can survive. [Uniform free-factor estimates](../work/rational-pair-detour-bound.md) allow a shrinking detour with no growing row-phase or free-interaction factor on the controlled physical window. They do not show that the full source-weighted arc is negligible.

There is also a new all-order dynamic cancellation. [The holomorphic-row theorem](../work/rational-holomorphic-row-delay.md) proves that $k$ regular-kernel rows begin no earlier than time degree $k(M+k)$, separately in each source sector. It retains the mixed-family contact cancellation and both row alternants. [The exact origin transform](../work/rational-origin-bessel-transform.md) evaluates the complete remaining block by Bessel propagator minors, including its actual spectator amplitude and a convergent Schur expansion. The amplitude's available analytic radius is still set by the source contours, preventing an immediate unitary bound on the full spin source.

The next obstacle is integrated cancellation: transport of the inherited anchor circles, control of their induced average, or source-integrated analytic continuation of the Bessel-block amplitude. The exact stationary KPZ profile remains unresolved; the new results await independent review.

## Interacting train and controlled Fredholm source

The local residue calculation now retains interactions between arbitrarily long trains. [The first determinant](../work/rational-multitrain-first-determinant.md) reduces to a $k\times k$ counting matrix for $k$ trains, while [the dressed second determinant](../work/rational-multitrain-dressed-determinant.md) reduces to size $2(k-1)$. The latter note gives the complete normalized spin residue in one formula. [Its counting Hessian](../work/rational-train-laplacian-mark.md) is a tree/two-component-forest source on the train graph, retaining both source families and the spatial difference. No train interaction or counting root is discarded.

The [vertical-chamber theorem](../work/rational-vertical-chamber.md) turns this algebra into an exact finite contour recursion. It includes every lower-train attachment and every source-anchor loop. A second stage centers each free train of length at least three, where its row phase is purely oscillatory, while retaining the crossed shifted-source anchors. Length two stays on the common contour because its target line meets a source band. The theorem uses grouped, ordered cutoff limits of the full branch sum; separate convergence of each isolated family and joint absolute Fubini remain unproved. Applying it after the finite physical-window cutoff preserves the exponentially small error in the original weak observable.

The [full row factorization](../work/rational-train-pair-factor.md) explains which collisions survive. The two determinant zeros supply $\Delta(w)^2$, and the only pure row poles lie in $E(w)=\prod_{i<j}[(w_i-w_j)^2-1]$. The residue on a train partition consequently has universal interaction

\[
\boxed{\det_{\alpha,\beta}\frac1{u_\alpha+s_\alpha-u_\beta}.}
\]

Overlap poles cancel in the complete source. [The forest-selection theorem](../work/rational-row-forest-selection.md) also removes components with repeated rapidity levels at non-normal intersections. Endpoint residues concatenate lengths $s,t$ with factors $\pm1/(s+t)$, including their interactions with every other train. On centered train lines the universal determinant is a positive Gram determinant bounded by $\prod_\alpha s_\alpha^{-1}$. The residual factor still depends jointly on all rows and sources and can be complex, so this is not an independent-train model or a positive physical measure.

An [all-order static identity](../work/rational-static-grading.md) locates a genuine collective cancellation within each original master-equation coefficient:

\[
\boxed{Q_n(\kappa;M,0)=\binom Mn\kappa^{M-n}
\left(\frac{1-\kappa}{2}\right)^n,\qquad 0\leq n\leq M,}
\]

with zero beyond $M$. In particular the integrated static spin Hessian vanishes for every $n\geq3$, despite the nonzero individual train residues at those orders. The proof preserves the original order grading. Its holomorphic-kernel cancellation fails dynamically at the explicit time-dependent essential singularity at the row origin; a nonzero-time order-$n$ counting zero is not inferred.

On the full Fredholm route, [a source Taylor truncation](../work/fredholm-source-taylor-reduction.md) gives an explicit random $N\times N$ determinant with complete averaged-source error

\[
Ce^{-cN+C(1+m+|t|)^2}.
\]

It preserves the two source alternants and controls the counting Hessian as well. Hence $N=O(t^2)$ suffices uniformly on the controlled ballistic spatial window. [Exact integration of two logarithmic Gaussian modes](../work/fredholm-winding-sector.md) further leaves periodic analytic residual fields and explicit occupation-dependent monomials. Its contracted sector sum admits the same approximation in every fixed finite $L^p$ for sufficiently small fixed source contours. These are stronger representation and integrability results, without a time-uniform bound on the source or an evaluation of the remaining expectation.

The [finite-shift displacement structure](../work/fredholm-shift-displacement.md) gives another operator description, but its shifted truncation lacks the determinant-level estimate supplied by the Taylor method. On the contour route, a new shifted-source anchor cancels its top row's phase and leaves a train one unit shorter; its complete rational insertion and contour order have not yet been reduced. Controlling these anchor families and the length-two boundary band is the next concrete task. Neither approach has produced a limiting kernel or controlled the collective cancellations on the $t^{2/3}$ scale. The conjecture remains unresolved.

## Collective source and train residue

The physically identified rational series now has an [absolutely integrable Fredholm representation](../work/gaussian-fredholm-source.md):

\[
\boxed{\mathcal Q_\kappa^{\rm rat}(m,t)
=\kappa^m\mathbb E\operatorname{Det}(I-\mathsf L^V_{\kappa,m,t}).}
\]

Here $\mathsf L$ is a scalar trace-class operator on a fixed circle, and $V$ is a static complex Gaussian auxiliary field on four labelled contour components. Its explicit covariance is independent of $m,t,\kappa$ and reproduces the coherent rational pair factors. Winding and Wick normalization are retained. The source alternants outweigh the absolute Gaussian moments, which justifies averaging the full expansion, its spin counting derivatives and time subtraction. This is a full-series reorganization; it does not replace the quantum evolution by a Gaussian process. The remaining analytic object is its averaged spin response. The auxiliary determinant is not identically one sample by sample at zero counting field. A [separate shifted Cauchy factorization](../work/rational-shifted-cauchy-factor.md) provides a complementary operator form with empirical-variable dependence.

The [controlled rational-window theorem](../work/hydrodynamic-rational-window.md) reduces the original weak observable to finite spatial and integration-order sums. For $F=4C$, $A_{n,m}(t)=\partial_\kappa^2[Q_n(\kappa;m,t)-Q_n(\kappa;m,0)]|_1$, and $\omega_m=\varphi(m/\ell)+\varphi(-m/\ell)-2\varphi(0)$, fixed constants give $M_t,K_t=O(t)$ such that

\[
\sum_xF(x,t)\varphi(x/\ell)
=\varphi(0)+2\sum_{m=1}^{M_t}\omega_m\Delta_m
\sum_{n=1}^{K_t}A_{n,m}(t)
+O(\|\varphi\|_\infty e^{-ct}).
\]

The error is uniform over $\ell>0$, including $\ell=at^{2/3}$. The finite spatial sum becomes an explicit polynomial inside the forest mark. This preserves the contact and all source differences without an uncontrolled infinite spatial rearrangement. The sufficient linear cutoffs do not identify the dominant scales.

The pole route now has actual marked weights. [The arbitrary-train calculation](../work/rational-row-train-residue.md) evaluates the complete first-determinant counting polynomial and both derivatives for every full train length. [The dressed determinant product](../work/rational-train-dressed-determinant.md) evaluates the second determinant as well:

\[
\det[g(u+j-q_k)]_{\substack{0\leq j<s\\1\leq k\leq s}}
=\frac{(-1)^{s(s-1)/2}}{2^s}
\frac{\Delta(q)\prod_{r=1}^{s+1}r!}
{\prod_{r=-1}^{s}\prod_k(u+r-q_k)}.
\]

After dressing, all interior train factors cancel and an explicit endpoint rational weight remains. [Source integration at the first static separation](../work/rational-train-first-source-coefficient.md) then yields a nonzero spin weight at separation $s-1$ for every $s\geq2$. [The remaining train-position integral](../work/rational-train-fused-residue.md) has strict sign $(-1)^s$. Neither determinant nor either integration imposes a universal finite train cutoff.

The static physical correlation is zero at those nonzero separations. These surviving ordered residues therefore require cancellation partners in any complete contour deformation. [A surviving order-one source-pole family](../work/rational-source-pole-residue.md) likewise has an algebraic static spatial tail. The [complete pair-train calculation](../work/rational-pair-train-source.md) gives

\[
\mathscr T(t)=\frac38+\frac{3i}{16}t+\frac{15}{128}t^2+O(t^3),
\]

including both source families and the spin mark. Thus subtraction of its static term still leaves a nonzero residue; the odd imaginary term also needs cancellation in the physical correlation. These facts prevent treating an isolated train as a positive physical mode.

The next task is a global contour decomposition with interacting trains and controlled cancellations, or a direct asymptotic of the averaged Fredholm response. No limiting kernel, dominant train measure, scale constant, or Prähofer–Spohn profile has been obtained. The supplied conjecture remains unresolved.

## Physical endpoint identification

The [physical rational-source theorem](../work/physical-rational-source.md) closes the identification gap left by the compact-series construction. Taking Sakai's published finite-temperature master equation as input, it proves for every fixed real time and integer $m\geq1$,

\[
\boxed{4C(m,t)=2\Delta_m
\left.\partial_\kappa^2\mathcal Q_\kappa^{\rm rat}(m,t)\right|_{\kappa=1}-1.}
\]

The [auxiliary control](../work/high-temperature-auxiliary-control.md) uses a nilpotent compact-contour linearization to bound the actual occupation and dressed source uniformly near the high-temperature/isotropic endpoints. The [thermal branch argument](../work/thermal-annulus-branch.md) identifies that small branch using the rigorous high-temperature QTM result within its stated massless regime. It also encloses the thermal-root cluster and justifies contour contraction. The determinant alternants then give a summable majorant before either endpoint is taken, preventing integration-order mass from escaping. This is stronger than normal convergence proved only after a coefficientwise limit.

A fixed positive auxiliary field is kept while $\beta\downarrow0$ at each fixed massless anisotropy; it leaves longitudinal dynamics unchanged and disappears from the state as $\beta h_*\to0$. The isotropic limit follows afterward at fixed physical time. An entropy bound proves local convergence to the full product trace, and locality plus finite-volume Duhamel controls the dynamics. The thermodynamic limit remains first. Reflection and conservation restore the origin in the exact Schwartz pairing. The theorem identifies the spin source; it does not equate the entire generating function with an independently defined counting-statistics law.

An independent [separated coefficient calculation](../work/rational-source-separated-jet.md), with [explicit lower-order residues](../work/rational-source-separated-jet-calculation.md), gives $[t^2]F(1,t)=1/4$. At source separation one it retains the cancellation $-1/8+1/8$ between the two- and three-variable orders. Shrinking each source family separately also sharpens the fixed time-jet cutoff to $n\leq\sqrt{m^2+4k}$. The [microscopic propagation calculation](../work/microscopic-propagation-jet.md) derives, for every distance $m\geq1$,

\[
[t^{2m}]F(m,t)=\frac1{4^m(m!)^2},\qquad
\partial_t^kF(m,0)=0\quad(k<2m),
\]

and evaluates the complete quartic spatial stencil. These are exact local coefficients, not hydrodynamic estimates. The physical endpoint argument does not depend on verifying all of them separately.

The outstanding direct task is now the large-time, growing-order asymptotic of the physically identified source at $m\asymp t^{2/3}$, with its spin mark and both source contours retained. Neither a finite-order Taylor expansion nor the sufficient order cutoff $n=O(t)$ identifies the Prähofer–Spohn function or the single scale constant required by the input.

## Contour convergence and source comparison

This preceding batch established convergence while leaving physical identification separate. The endpoint theorem above resolves that particular gap by extending the bounds before the thermal limits.

The [source-contour theorem](../work/rational-source-contour.md) shows that integrated collision residues between the two source families vanish and that each thermal contour can be compactified coefficientwise. The [all-order bound](../work/rational-series-convergence.md) then makes the compact rational candidate normally convergent, including counting derivatives. Its order tail has Gaussian suppression after a sufficient cutoff $n=O(|t|+m)$; for the $k$th time derivative at zero, orders $n>2\sqrt{k+m^2/3}$ vanish exactly. This defines an entire candidate for each fixed separation. It does not identify that candidate with the physical endpoint of the finite-Trotter source.

The [microscopic jet criterion](../work/rational-source-jet-criterion.md) supplies a narrower identification route. The exact local commutator bound gives $|\partial_t^k[4C(x,t)]|\leq3^k k!$ uniformly on the real axis, and every derivative at zero is a finite local trace. Proving equality of every physical jet with the finite rational coefficient sum would identify the candidate for all real times. The [first evaluated source jet](../work/rational-source-first-jet.md) is

\[
[t^2]Q_\kappa^{\rm rat}(0,t)=\frac{\kappa+\kappa^{-1}-2}{16}.
\]

Its second counting derivative requires the inter-order cancellation $1/2-3/8=1/8$, agreeing with the microscopic current norm. This one zero-separation source coefficient does not establish a separated-spin jet or the all-order identity. [The pole-train calculation](../work/rational-pole-train.md) also evaluates the exact phase of consecutive rapidities and its dispersion $(\cos P-1)/s$; it identifies a possible collective sector but leaves its marked residues and weight uncomputed.

For the actual open three-spin resolvent, [the small-gap mark estimate](../work/three-spin-equilibrium-mark.md) controls the full simultaneous small-gap region through all resonances. A shrinking portion of the two-Legendre integral is $o(M^{-2})$. The complementary region still has no adequate moment estimate. [An exact current-tail primitive](../work/current-tail-primitive.md) gives a second route: its norm is $O(M^{-1/2})$, its endpoint contribution is bounded by $CzM^{-1/2}$, and the remaining term is an explicit neighboring-bond current source. That source is retained and unbounded uniformly in $M$ by the present estimates.

The [far-pair transfer kernel](../work/far-pair-transfer-budget.md) retains all pair separations in the actual infinite selected chain and obeys

\[
\int_0^\infty\|h_N(\lambda,g)\|_2^2\lambda^{-3}\,d\lambda
\leq\tfrac12\|Z_N(g)\|_2^2.
\]

It supplies positive control and weak compactness across frequency and separation, together with the appropriate reflection antisymmetry. It does not make the kernel vanish or evaluate its feedback into spin. Common chiral transport constrains total momentum while leaving relative separation unresolved.

## Projected response and direct determinant continuation

The [axial projection identity](../work/current-axial-projection.md) conditions an even covariant detector on a current bond and writes it as $\gamma(w)(n\times m)$, $w=n\cdot m$. The exact quantum cutoff error at rank $M=2a-1$ pairs with it through

\[
\frac{(-1)^M}{6}\int_{-1}^1[P_M(w)-P_{M+1}(w)]\gamma(w)\,dw.
\]

This retains the source while reducing its infinite harmonic tail to two coefficients. The [actual resonance average](../work/three-spin-resonance-average.md) controls the three-spin time-odd response with its full impulse retained. [Exact pole subtraction](../work/three-spin-phase-pole-cancellation.md) removes apparent azimuth singularities modulo $2\pi$ and extends the estimate over complete azimuths at a compact neighboring gap. A [full conditional estimate](../work/three-spin-full-current-projection.md) also removes all masks qualitatively: for closing pair gap $a$, $\log^2(1/a)\sup_{0<z\leq1}\mathbb E_p|K_zn|^2\to0$. These are actual response bounds, but amplitude control alone gives no rate for the two required Legendre coefficients.

The [mesoscopic area theorem](../work/mesoscopic-area-feedback.md) evaluates the feedback of a shrinking-separation source in the actual infinite chain. Although its cubic contact survives, its corrected source becomes the canonical spin-resolvent trial; its contact is precisely the unknown positive spin deficit. For a macroscopic area, the independent nonlinear contribution can instead be restricted to pairs at separation at least $rN$, with a uniform $O(\sqrt r)$ error. This prevents a local finite-cluster calculation from being mistaken for the full feedback. The [open-three-spin feedback](../work/three-spin-residual-feedback.md), using the proved [vanishing invariant area](../work/three-spin-invariant-area.md), supplies a complementary exact interacting example, with low-frequency feedback coefficient $-2/9$ and retained positive contact. The [comoving note](../work/comoving-current-return.md) additionally evaluates the bare current's initial momentum delay as $5/16$ at probe two; it does not control the returning resolvent orbit.

The distinct [direct determinant route](../work/high-temperature-determinant-route.md) starts from Sakai's longitudinal dynamical generating representation, with $J=1/4$ matching the input Hamiltonian. Its infinite-temperature auxiliary equation has the explicit rational kernel $g(u)=1/[u(u^2-1)]$. The [finite-order source algebra](../work/rational-determinant-source.md) proves $M_\kappa v=(1-\kappa)\mathbf1$, a generic simple zero of $\det M_\kappa$ at every integration order, and an exact Hessian in bordered-determinant or rooted-forest form. The spin mark selects rooted trees, singly marked trees, and two-root forests while retaining arbitrarily many vertices. The complex contour weights do not define a stochastic process. The coefficientwise XXX specialization retains the published contour/Trotter prescription; no new interchange theorem for the unregulated infinite series is asserted. Its collective large-time asymptotic, including an escaping rapidity sector of order $t^{1/3}$, is a new direct target for the original profile.

## Residual and resolvent continuation

The [actual residual feedback calculation](../work/area-residual-feedback.md) starts from $AF_N=s_N+r_N$, with bounded $F_N$ and $\|s_N\|=O(N^{-3/2})$. At $z=\lambda N^{-3/2}$ it proves

\[
\operatorname{Re}\langle r_N,(z-A)^{-1}r_N\rangle=O(N^{-3/2}).
\]

The explicit even source $H_{N,z}=F_N+A(z^2-A^2)^{-1}r_N$ has bounded norm and force $\|AH_{N,z}\|=O(N^{-3/2})$. Its contact is the calibrated linear contact plus $N^{3/2}\langle z^2(z^2-A^2)^{-1}r_N,Z_N(g)\rangle$. That mixed feedback is bounded but not proved to vanish or avoid cancellation. A finite-dimensional analytic counterexample shows why static residual orthogonality does not settle it. The positive full-flow response cannot be substituted for an orthogonal-dynamics memory bound. Independently, [bilocal force capacity](../work/bilocal-force-capacity.md) excludes fixing the force by arbitrary static bilocal kernel optimization: bounded source norm and nonzero cubic contact force an $N^{-1}$ contribution already in the multilinear three-spin projection.

The [comoving return calculation](../work/comoving-current-return.md) identifies genuine incoming memory in the probe route. The physical current is annihilated by one-step right-half compression but has a strictly positive two-step return. A scalar return defect also persists for the actual difference current at large auxiliary size. Thus the fresh-bath compression used for a fixed spatial probe cannot simply be iterated after the comoving shift. The exact Schur complement keeps the missing return operator; no improved comoving response exponent is claimed.

On the classical side, [the open three-spin reduction](../work/three-spin-elliptic-orbit.md) evaluates an elliptic shape period of order $\sqrt E\log(1/E)$ and a mean gap of order $1/\log(1/E)$. The [actual Abel resolvent](../work/three-spin-resolvent-cusp.md) retains this mean and consequently fails every angular $H^{1+\epsilon}$ bound. This disproves a general extension of isolated-pair smoothing to interacting finite chains. It is not an infinite-chain nonregularity theorem. The [local logarithmic model](../work/angular-logarithmic-cusp.md) also distinguishes radial and angular cusps; its model thresholds do not classify the full dynamical remainder.

The [parity-current reduction](../work/parity-current-resolvent.md) prevents overinterpreting that obstruction. The exact current error is even under spin inversion and tests only $K_zZ=zA(z^2-A^2)^{-1}Z$, followed by projection onto explicit current harmonics. The singular scalar orbit mean cancels in this parity sector; its actual three-spin longitudinal remainder is bounded by $Cz\sqrt E$. The [Floquet reconstruction](../work/three-spin-floquet-resolvent.md) retains the full one-period vector impulse and gives transverse bound $Cz\sqrt E/|1-e^{-zT+i\Delta\phi}|$, with a logarithmically winding rotation angle. Thus the full even vector has order $z\sqrt E$ away from resonance, while its resonant current projection remains unknown. The exact angular source error in a log-refined order-one dual norm has critical size $\sqrt N/[a(\log a)^\beta]$ and admits the prefix window exactly when $\beta>1$. A projected detector estimate at such an exponent, with nonlinear propagation retained, is a concrete remaining route.

## Resumed analytic batch

Owner resumed the research on 2026-11-15. The new [harmonic projection identity](../work/harmonic-current-projection.md) identifies the calibrated spin-$s$ bond current with the product-harmonic truncation of the singular classical Ishimori current through rank $2a-1$, where $a=s+1/2$. It follows from the exact angular-super-Laplacian identity $\Lambda_1(2H_J)=I-(2a)^2P_0$. The [negative angular Sobolev comparison](../work/negative-sobolev-source-comparison.md) gives initial packet-generator error at most $C_rN^{-1}a^{-r}$. After the critical clock $N^{3/2}$, this vanishes on $a\asymp\sqrt N/(\log N)^q$, $q>1$, for every fixed $r>1$, consistently with the existing prefix window. Angular negative norm convergence is weaker than propagator comparison; it does not control the quantum product on evolved nonlinear observables.

The [isolated pair calculation](../work/pair-resolvent-smoothing.md) makes the relevant regularity distinction explicit. A bare spin leaves angular $H^1$ immediately under pair evolution, whereas its normalized Abel resolvent is a smooth rational function with uniformly bounded fixed Sobolev norms for $0<z\leq1$. This supports testing a full-chain resolvent mechanism; it supplies no full-chain smoothing theorem.

The [finite packet response](../work/finite-packet-carrier-response.md) keeps every spatial cross term. For a packet on $L$ bonds and $c\geq C(a+L)^2$, the full positive probe-Poisson Gram is uniformly bounded. The joint space–probe spectral measure satisfies

\[
\mu_{a,c}(I\times J)\leq C(|I|+c^{-1/2})|J|.
\]

The explicit slanted-strip bound in that note explains the remaining obstruction: the available spatial resolution is $c^{-1/2}$, whereas the comoving drift is of order $c^2$. The estimate therefore supplies no small-width gain along the required comoving curve. Separately, [the antipodal residue theorem](../work/antipodal-gauge-residue.md) proves that a fixed smooth finite-range density correction has instantaneous current susceptibility coefficient $1/3+\kappa^2\mathcal E_h/2$, with $\mathcal E_h\geq0$. It cannot reduce the original logarithmic divergence. Temporal regularization and controlled cutoff-dependent or nonlocal gauges remain outside this obstruction.

The [bilocal chiral modulus](../work/bilocal-chiral-modulus.md) closes the derivative-contact gap of the earlier area construction. For the actual filter $F_{N,\eta}=Q_\eta^B Y_N(f)$ and $\eta=N^{-\epsilon}$, $0<\epsilon<1/2$, [contact preservation](../work/filtered-area-contact.md) proves

\[
F_{N,\eta}\in D(A)\cap D(B),
\qquad
N^{3/2}\langle AF_{N,\eta},Z_N(g)\rangle
\longrightarrow2\sqrt3\int f'(x)g(x)\,dx.
\]

At $\eta=N^{-1/4}$ the contact error is $O(N^{-1/16}\log(e+N)^{7/8})$. The full filtered Yangian residual is asymptotically orthogonal to smooth initial spin packets on the cubic scale, but its later-time feedback remains unknown. The available force bound is still $CN^{-1}\sqrt{\log(e+N)}$, so the resulting positive critical spin-deficit lower bound is only $c/[N\log(e+N)]$. This establishes a nonzero cubic coupling, while leaving the needed force cancellation and order-one critical response unresolved.

Finally, [the critical spectral-tail theorem](../work/critical-profile-spectral-tail.md) derives a necessary consequence directly from the original weak conjecture. A normalized nonnegative momentum packet with second moment $m_2$ must have limiting temporal spectral tail

\[
P_{a,\psi}(|\Omega|>R)
\sim\frac{\sqrt3\,\Gamma(4/3)}{2\pi}a^2m_2R^{-4/3}.
\]

Its cyclic source lies in the fractional temporal-generator domain precisely below order $2/3$, with logarithmic failure at the endpoint. This conditional test uses no microscopic spatial moment convergence. It rules out uniform critical graph bounds at or above that order and stationary reversible dissipative realizations of the target covariance; it does not rule out the microscopic unitary dynamics or compare the two singular propagators.

## Fixed question

The task asks whether one constant \(a>0\) gives

\[
4\sum_{x\in\mathbb Z}C(x,t)
\varphi\!\left(\frac{x}{at^{2/3}}\right)
\longrightarrow
\int_{\mathbb R}f_{\mathrm{KPZ}}(u)\varphi(u)\,du
\]

for every complex Schwartz test, with the thermodynamic limit taken first and the magnetic field fixed to zero. The exact variance-one stationary density profile is specified in [the authoritative input](../input/98-xxx-stationary-kpz-scaling.md). The exponent, a current-variance asymptotic, or higher transferred-current statistics alone do not settle this question.

No numerical simulation has been used. Targeted exact-arithmetic calculations support the [local-current identities](../work/local-current-algebra.py) and a [permutation-history interference coefficient](../work/permutation-source-coefficient.py); the other retained arguments are analytic. The [unit guide](../README.md) indexes the complete derivation record.

At Owner's direction, the later [research-atlas-cache attempt at commit `e2eebb6`](https://github.com/TheorySwampland/research-atlas-cache/blob/e2eebb6e4c082f76f1e357648eac7e90867335c5/problem/0098-xxx-stationary-kpz-scaling/attempt/20261030-current-spectrum/output/report.md) is now adopted as a starting point, with minimal rechecking and no changes to its source directory. The [baseline integration record](../work/current-spectrum-baseline.md) maps all ten source records to the present continuation and distinguishes imported results from new work.

## Quantitative microscopic current response

For the physical current \(j_x=(\boldsymbol S_x\times\boldsymbol S_{x+1})^z\), define

\[
G(t)=\sum_x\tau(\alpha_t(j_x)j_0),\qquad
\widetilde G(z)=\int_0^\infty e^{-zt}G(t)\,dt.
\]

The [conserved-charge construction](../work/conserved-charge-dressing.md) gives

\[
\boxed{\liminf_{z\downarrow0}\widetilde G(z)=+\infty.}
\]

The proof uses smoothly cut products of magnetization with scalar conserved charges. A [canonical density gauge](../work/current-gauge-bound.md) bounds their full current Gram by twice their charge Gram. A sparse higher-auxiliary-spin transfer-charge family then has unbounded static contact capacity. Its Hilbert–Schmidt locality, contact overlaps and Gram estimates are derived from the selected-ray singlet Jacobi matrix; no conjectured closed all-spin kernel or full auxiliary gap is assumed.

The static description has since been extended: an [explicit Racah diagonalization](../work/mixed-spin-kernel.md) proves the closed mixed-spin covariance kernel, and the strict upper edge of the density transfer establishes admissibility for every finite auxiliary spin and every real spectral parameter. These extensions enlarge the space available for optimization; the sparse logarithmic proof does not depend on them.

That initial proof fixes each finite charge family before the low-frequency limit, then enlarges it. A [quantitative locality estimate](../work/charge-locality-rate.md) now removes that restriction: an exact resistance transform of the singlet Jacobi matrix gives a density-transfer gap at least $1/(4a^3)$ for shifted auxiliary spin $a$. Taking $a\leq z^{-1/12}$ and controlling density, overlap, and commutator tails gives

\[
\boxed{
\widetilde G(z)\geq\frac{\log(1/z)}{98304\log2},
\qquad 0<z\leq e^{-256}.
}
\]

The threshold and coefficient are conservative bounds, not physical asymptotic parameters. The exact identity \(M_2''=8G\) implies

\[
\limsup_{t\to\infty}\frac{M_2(t)}t=\infty,
\qquad M_2(t)=4\sum_xx^2C(x,t).
\]

The positive current spectral measure also gives an [exact finite-window comparison](../work/time-average-transport.md): the mean of $M_2$ on $[T,2T]$ is bounded above and below by absolute multiples of $T\widetilde G(1/T)$. Consequently,

\[
\boxed{\frac1T\int_T^{2T}M_2(t)\,dt\geq cT\log T}
\]

for every sufficiently large $T$ and an explicit $c>0$. Thus finite ordinary second-moment diffusion is excluded with a quantitative time-average bound. No pointwise growth exponent follows. The target's Schwartz convergence and microscopic moment convergence remain distinct requirements.

The [simultaneous scalar and vector gauge construction](../work/power-current-lower-bound.md) strengthens both lower bounds to positive powers:

\[
\boxed{
\widetilde G(z)\geq c z^{-1/7}[\log(1/z)]^{-1/7},
\qquad
\frac1T\int_T^{2T}M_2(t)\,dt
\geq cT^{8/7}(\log T)^{-1/7}.
}
\]

The construction uses explicit conserved-density gauges with uniformly small full-current fibers and polynomial locality. Two spatial integrations by parts put the gauge corrections outside the contact region. The anchored density's operator bound then controls the original product without a cubic localization cost. This preserves a nonzero physical-current contact while making the variational commutator small. The exponent is a sufficient bound from these estimates, not an identified transport exponent; the $8/7$ lower power retains its time average.

The adopted [two-frequency spectral argument](https://github.com/TheorySwampland/research-atlas-cache/blob/e2eebb6e4c082f76f1e357648eac7e90867335c5/problem/0098-xxx-stationary-kpz-scaling/attempt/20261030-current-spectrum/work/pointwise-transport.md) combines that response lower bound with the upper bound below. It proves $M_2(t)\geq ct^{5/7}(\log t)^{-1/4}$ at every sufficiently large time. The source also constructs a positive spectral countermodel showing that no larger universal pointwise power follows from these scalar response inputs alone. This is a limitation of the inference, not a counterexample to the microscopic conjecture.

## Zero ballistic weight and an upper transport bound

The [boundary-force construction](../work/current-range-closure.md) independently excludes a ballistic current. At zero rapidity, the boundary spins constructed below satisfy $F_a=\delta B_a=j-\theta_a(j)$. Their mixed force correlations vanish exactly beyond nearest neighbors, and the remaining Gram is an explicit finite-spin expression in the Racah kernel. Averaging $3F_a/4$ over dyadically separated auxiliary sizes approximates $j$ in the translation-summed Hilbert–Schmidt norm. Thus

\[
\boxed{j\in\overline{\operatorname{Ran}\delta},\qquad
\|P_{\ker\delta}j\|_0^2=0,\qquad
z\widetilde G(z)\longrightarrow0.}
\]

The argument uses actual generator-domain vectors and exact finite auxiliary matrices. It assumes neither quasiparticle completeness nor a classical dynamical limit.

A [uniform finite-spin estimate](../work/quantitative-current-bound.md) makes the approximation quantitative:

\[
\boxed{z\widetilde G(z)=O\!\left(\frac1{\log(1/z)}\right),
\qquad M_2(t)=O\!\left(\frac{t^2}{\log t}\right).}
\]

The pointwise time bound follows by integrating $j=\delta b+r$ and using unitarity, rather than a Tauberian inference. Its Fourier version is uniform in momentum and gives

\[
4\sum_xC(x,t)\varphi(x/\ell(t))\longrightarrow\varphi(0)
\quad\text{whenever }\ell(t)\gg\frac{t}{\sqrt{\log t}}.
\]

This includes a frozen Euler-scale profile. It follows in the original Schwartz topology without assuming nonnegative spatial correlations. The logarithms are lower and upper bounds, not proposed asymptotic laws; a wide range of superdiffusive exponents and profiles remains compatible with them.

A stronger [iteration construction](../work/iterated-current-gauge.md) gives a strictly subballistic power bound. Repeated exact carrier transformations supply a current gauge. An [exact quantum divergence identity](../work/current-source-dirichlet.md) bounds the entire signed Fourier tail of the source/detector resolvent by $O(n/a^2)$, uniformly in momentum. This improves the earlier norm-times-mixing estimate. Choosing iteration count $n\asymp a$ yields

\[
\boxed{
z\widetilde G(z)=O(z^{2/7}),
\qquad
M_2(t)=O(t^{12/7}).
}
\]

The same estimate is uniform in physical momentum. The Schwartz-tested profile is therefore frozen on every scale

\[
\ell(t)\gg t^{6/7}.
\]

These are upper bounds, not an identified transport exponent. The required $t^{2/3}$ profile remains well below the controlled upper length scale.

The linear dependence on iteration number in the source-only estimate is now known to be sharp: [the continuum area-source calculation](../work/source-norm-sharpness.md) bounds its squared symmetric inverse-energy norm between $n/10368$ and $n/3$. Improving the physical bound through this channel must therefore retain cancellation with the reversed detector. The [signed-tail calculation](../work/current-area-tail.md) finds an exact two-carrier coefficient and an alternating equal-spatial-time overlap proportional to $n(n-1)(-1/3)^{n-2}$. Its last-carrier recursion isolates the remaining integrated cancellation; no uniform bound on that recursion is proved.

The transformation's own [residual-carrier spectrum](../work/residual-carrier-spectrum.md) is also constrained. After subtracting conserved spin, $D_a=B_a-4\chi_aS$ has no invariant atom under fixed $\theta_a$, but it is not an actual susceptibility coboundary. Its discrete resolvent is at least $c_a/\varepsilon$. The proof combines an exact spin–energy contact with the large-carrier weak limit $\theta_b\rightharpoonup-I/3+(4/3)P_S$ on the vector sector. This isolates slow spectral weight at one without identifying its local spectral density or a rate uniform in $a$.

Centering the gauge on the spin's mean drift does not improve its full operator locality. The [exact anchor-survival identity](../work/moving-current-gauge.md) shows that, for $n\ll a^2$, transformed spins and currents retain almost all their Hilbert–Schmidt norm at the original site. A window centered on the distant mean drift therefore misses that norm. A [finite-dimensional bound](../work/centered-carrier-locality-obstruction.md) also obstructs exponentially accurate sublinear windows at fixed auxiliary size. The correlation drift cannot be substituted for an operator-support estimate.

## Exact microscopic target

For \(F(k,t)=4\sum_xC(x,t)e^{-ikx}\), compression of unitary Heisenberg evolution gives the uniform bound \(|F(k,t)|\leq1\). The conjecture is consequently equivalent to weak-* \(L^\infty\) convergence of the rescaled Fourier multiplier; subsequential compactness is already available without a uniform total-variation bound on the signed spatial correlations. Temporal spectral positivity gives a symmetric probability measure with

\[
F(k,t)=\int\cos(\omega t)\,d\nu_k(\omega),
\qquad
\int\omega^2\,d\nu_k=1-\cos k.
\]

The [exact structure](../work/exact-structure.md) and [resolvent criterion](../work/resolvent-criterion.md) further prove that the original statement is equivalent to

\[
\int\psi(p)\varepsilon^{3/2}
R(\varepsilon p,\varepsilon^{3/2}z)\,dp
\longrightarrow
\int\psi(p)\int_0^\infty e^{-z\tau}
\widehat f_{\mathrm{KPZ}}(ap\tau^{2/3})\,d\tau\,dp,
\]

where \(R(k,z)=\int_0^\infty e^{-zt}F(k,t)\,dt\), for all Schwartz \(\psi\) and \(z>0\). Positivity of the temporal spectral measure controls the inverse passage from resolvents to time correlations. Pointwise convergence in momentum is unnecessary.

There is a second exact target in terms of a positive microscopic variance. The [anchored-current theorem](../work/anchored-current-profile.md) sets $I_x(t)=2\int_0^t\alpha_s(j_x)\,ds$ and $L(t)=A t^{2/3}$. The original weak profile with that one fixed scale $A>0$ is equivalent to locally uniform convergence of

\[
\frac1{L(t)}\tau\!\left[(I_{\lfloor L(t)u\rfloor}(t)-I_0(t))^2\right]
\longrightarrow
2|u|-\frac{g(\sqrt{v_{\rm PS}}u)-g(0)}{\sqrt{v_{\rm PS}}}.
\]

This retains the exact specified Prähofer–Spohn function and removes the spatially constant current component. It needs no moment convergence or positivity of the spatial spin correlation. The positive Fourier deficit also gives the necessary one-sided consequence $\liminf M_1(t)/L(t)\geq\int|u|f_{\rm KPZ}(u)\,du$, where $M_1=4\sum_x|x|C(x,t)=\tau(I_0(t)^2)$. Excess point-current variance can remain at wavelengths longer than $L(t)$, so the converse moment upper bound is not implied.

The [separation-dependent current bounds](../work/separation-current-bound.md) give unconditional information about this actual shared-history source:

\[
M_1(t)\leq Ct^{6/7},\qquad
\frac1T\int_T^{2T}M_1(t)\,dt
\geq cT^{2/9}(\log T)^{-2/9},
\qquad
D_n(t):=\tau[(I_n-I_0)^2]\leq C\min\{|n|,t^{6/7}\}.
\]

The lower bound also retains separation, through $c[\min\{|n|,\ell_T\}/\log(e+\min\{|n|,\ell_T\})]^{1/4}$ on each late time window, with $\ell_T\asymp T^{8/9}(\log T)^{1/9}$. At $n\asymp T^{2/3}$ it is only of order $T^{1/6}(\log T)^{-1/4}$, below the required $T^{2/3}$. The fixed-bond Abel current response tends to zero, with bounds $cz^{7/9}[\log(1/z)]^{-2/9}\leq\widetilde g_{\rm loc}(z)\leq Cz^{1/7}$. This differs from the diverging translation-summed response; both statements retain their distinct source normalizations.

Applying the adopted two-frequency method to this local source gives a [precise recurrence limitation](../work/point-current-recurrence.md): the resulting pointwise lower bound decays rather than grows, and an explicit positive spectral countermodel satisfies the same scalar response bounds while its integrated variance tends to zero along sparse times. The actual XXX source has additional momentum and spatial constraints. Those, rather than these scalar bounds alone, must supply any stronger pointwise statement.

A [bounded two-seam source](../work/two-seam-current-source.md) gives an integrable representation of the same full target. With $Q_n=\sum_{x=1}^n\sigma_x^z$, the echo $\tau[\alpha_t(e^{i\eta Q_n})e^{-i\eta Q_n}]$ changes only the two boundary bonds of the Hamiltonian. At counting field $\eta=\theta/\sqrt{L(t)}$, its real curvature approximates $D_n(t)/L(t)$ with error at most $4\theta^2(n/L(t))^2$, uniformly over time. Exact twisted-transfer and coherent rational-$R$ formulas retain both seams. Spatial and Trotter cutoffs have explicit vanishing errors, but the required shared-history long-time resummation is still missing. Only the controlled curvature, not a full counting-statistics limit, is required.

The complete echo has a [positive nonabelian source decomposition](../work/nonabelian-seam-source.md): it is a convex sum of normalized SU(2) characters. Its transferred magnetization is a mixture of uniform magnetic multiplets, and its variance is the corresponding positive Casimir moment. This imposes exact unimodality and a fourth-moment inequality, but does not determine the two-point profile. An [explicit fusion calculation](../work/fusion-seam-contact.md) retains every two-fundamental sector and proves a signed cancellation under either rapidity reversal. More generally, the complete uniform-twist echo of one arbitrary-length carrier row reduces to a Casimir channel and an exact positive birth–death chain. Multiple shared carrier rows retain representation multiplicities and coherences, so this single-row closure is not a Hamiltonian stochasticization.

The multiple-carrier source now has an [exact positive matrix recurrence](../work/matrix-seam-source.md). Each total-spin rank retains a positive matrix on its multiplicity space; neighboring-rank completely positive maps evolve those matrices and reproduce the full counting function. Unitary RLL gives exact commutation under reordering common physical-rapidity columns. Positivity permits a cutoff on every visited rank, including paths that later return: $J=\lceil\sqrt{8(2+q)L\log(e+L)}\rceil$ makes the normalized curvature error $O(L^{-q})$ after $L$ columns, independently of carrier number and size. The cutoff applies to this specified composite-column contraction and its boundary source. A [two-carrier calculation](../work/two-carrier-source-coherence.md) evaluates a nonzero coherent return as an exact mean-preserving spread of the counting law. Thus the retained multiplicity matrices affect the actual variance; their low-frequency evolution cannot be replaced by scalar rank probabilities.

Rotating that same finite rectangle gives a [source-specific coherent bound](../work/coherent-casimir-saturation.md). For $N$ zero-rapidity carrier rows of size $a$ and $L$ physical qubits,

\[
\left|\mathsf C_{a,N,L}-\frac{3L}{2}(1-b_a^N)\right|
\leq\sqrt{33/5}\,\frac{L^2}{a^2},\qquad
b_a=-\frac13+\frac1{3a^2}.
\]

The error is uniform in every $N$, with no multiplicity dephasing. Mixed fresh-row sizes and bounded scaled real rapidities also have a uniform word-length estimate. This gives actual source saturation on $L=o(a^2)$, beyond the earlier whole-sector interval window. The prescribed prefix matching instead has $L\asymp a^2N$ with $N\to\infty$; direct substitution leaves an $O(N)$ normalized error, and short-block tiling introduces an uncontrolled propagated detector. This saturation estimate alone does not reach that regime. The later [polynomial prefix theorem](../work/polynomial-prefix-reconstruction.md) supplies a different static comparison for $N/a^{26}\to\infty$; compatible critical-time propagation is still missing. The [homogeneous reversal calculation](../work/homogeneous-source-reversal.md) separately evaluates the full all-carrier reversal coefficient and the fundamental auxiliary channel at every column count; these are finite-network source laws, not Hamiltonian profile limits.

A [fixed-flux source construction](../work/fixed-flux-source.md) places a nonzero boundary flux outside the light cone and uses the complete homogeneous twisted transfer algebra. Its full echo has a coherent quartet representation, but the target's [exact curvature reduces to a positive pair sum](../work/fixed-flux-curvature.md). A [one-column determinant replacement](../work/fixed-flux-form-factor.md) removes every Bethe-root derivative from the off-diagonal twist overlap. The [canonical regulator](../work/fixed-flux-canonical-regulator.md) then reduces the calculation to the single half-filled sector: on an $\ell$-site region of an even $m$-site ring, the reduced density differs from product trace by $O(\ell/m)$ in $L^2$. Choosing $m(t)/t\to\infty$ preserves the actual normalized source variance and bounded echo, including their curvature control. The canonical momentum marginal is exactly $1/(m-1)$ at every nonzero grid momentum and zero at momentum zero. Volume, remote-flux, ensemble, and compact momentum/frequency cutoff errors are controlled. The remaining positive half-filled determinant sum in the hydrodynamic window is unevaluated.

The [thermal-resolvent construction](../work/thermal-resolvent.md) provides a positive Hamiltonian spectral sum and an exact block continued fraction in Pauli weight. The Liouvillian changes that weight by one; even truncations increase from below and odd truncations decrease from above. Frequency and weight cutoffs have explicit errors. At frequency \(\varepsilon^{3/2}z\), a weight cutoff of order \(\varepsilon^{-3/2}[1+\log(1/\delta)]\) suffices for fixed scaled accuracy \(\delta\). This is a controlled representation, not an evaluation of its limiting profile.

The [support-span construction](../work/anchor-resolvent.md) gives a separate exact half-line block-Jacobi representation, with off-diagonal norm at most $\sqrt2$ and a cutoff estimate uniform in momentum. Its internal blocks grow exponentially with span. The endpoint-creation isometry does not remove that complexity: in its shift-depth coordinate, the internal generator couples arbitrarily deep levels back to the boundary with nonvanishing norm. The unresolved quantity is the low-frequency tail Weyl function.

## A conditional profile reduction

There is now a [complete conditional route](../work/kpz-profile-reduction.md) from an explicit classical spin profile to the original quantum statement. The actual regularized time group induces a stationary index chain with iid uniform sphere spins and equation

\[
\dot n_j=n_j\times\left[
\frac{n_{j+1}}{1+n_j\cdot n_{j+1}}
+\frac{n_{j-1}}{1+n_{j-1}\cdot n_j}
\right].
\]

This selected Ishimori flow is a deterministic factor of the constructed Gaussian flow. Its long-wave spin field is identified with the regularized physical spin by an $L^2$ reconstruction uniform over **all** evolution times. The transformation index and physical space are related through a proved Euler drift and variance saturation, rather than a change of names.

Two statements would finish the problem: freezing of the commuting difference between the fundamental Hamiltonian and a selected calibrated giant charge, and the stationary KPZ profile of this selected index chain. Fixed-positive-label convergence already supplies the other diagonal comparison. If the index-chain profile has length constant $b$, the original physical constant is $a=b/\sqrt[3]{3}$.

```mermaid
flowchart LR
    Q["XXX two-point resolvent"] -. "open corner comparison" .-> G["Regularized Gaussian flow"]
    G -->|"proved all-time coarse-spin reconstruction"| I["Selected Ishimori spin field"]
    P["Explicit periodic spin spectral formula"] -->|"proved thermodynamic limit"| I
    I -. "open long-time profile" .-> K["Specified stationary KPZ function"]
```

The remaining corner estimate has a positive spectral formulation in [the joint-charge comparison](../work/joint-charge-resolvent.md). Exact mixed RLL contractions cancel the leading difference-current overlap on giant probes. A [fused-source expansion](../work/fused-current-source.md) also cancels its leading full probe-operator term after the clock calibration. These statements do not yet control the positive physical-current Schur remainder. The classical profile is also unproved here; the related primary studies give numerical evidence, including [Das–Kulkarni–Spohn–Dhar](https://arxiv.org/abs/1906.02760) and [Krajnik–Prosen](https://arxiv.org/abs/1909.03799).

The current comparison now has a quantitative sufficient test. At the fixed probe size $b=2$, subtract its integer translation velocity $5$ and average the difference current for $n$ iterations of the resulting automorphism $\Psi$. The [exact gauge](../work/difference-current-fejer.md) and [parity contraction](../work/parity-source-contraction.md) give a [moving primitive bound](../work/fixed-carrier-current-bound.md)

\[
\|b_n^{\rm mov}(k)\|^2\leq C(n^{5/3}+n^2k^2).
\]

If the still-unproved current estimate $\|n^{-1}\sum_{r<n}\Psi(k)^rj_{D_a}(k)\|^2\leq C_a/n$ holds on the selected scales, then choosing $n\asymp\delta^{-2}L$ and $|k|\leq P\delta^2$ bounds the difference-flow freezing defect by

\[
\rho_{\delta,a}\leq C_{P,z}\left[C_a/L+\delta^{2/3}L^{5/3}+\delta^4L^2\right].
\]

Thus $C_{a_\delta}\ll L_\delta\ll\delta^{-2/5}$ would suffice on the same diagonal as quantum-to-classical matching. Separate fixed-$a$ and fixed-positive-label limits do not establish that compatibility. The [discrete current map](../work/discrete-current-map.md) proves $C_a\geq c\log a$ for an all-iteration version; it supplies no upper bound and does not directly constrain a bound restricted to the selected late scale. The [exact comoving phase](../work/comoving-transfer-dispersion.md) starts in the energy-current direction, with large-string velocity of order $m^{-2}$. Proposed screening times and $a^2$ current constants derived from this dispersion still require kinetic assumptions.

At the finite-channel level, [target elimination](../work/target-channel-elimination.md) has a uniform inverse bound $Ca^2\log(2a)$, and the [physical source lift](../work/current-weight-source-lift.md) retains the leading quadratic cancellation while controlling higher Pauli weights. The adopted [weighted-absorption and uniform-target result](https://github.com/TheorySwampland/research-atlas-cache/blob/e2eebb6e4c082f76f1e357648eac7e90867335c5/problem/0098-xxx-stationary-kpz-scaling/attempt/20261030-current-spectrum/work/uniform-target-response.md) closes the full overlap/contact estimate for growing carrier sizes. With $h_a=1+\log(2a)$ it gives

\[
zG_{D_a}(0,z)\leq C\min\{1,a^{48/17}h_a^4z^{6/17}\},
\]

and a finite-momentum error $Ca^8h_a^8k^2$. It controls growing targets when $a(z)^8h_{a(z)}^{34/3}z\to0$, but its frequency power is insufficient at the critical corner. The source's positive-schedule optimization already covers unequal carrier sizes and arbitrary convex weights: the separate-height certificate cannot exceed response power $2/(5+2/m)<2/5$ at finite absorption degree $m$. The centered joint height covariance, the fixed-probe estimate, and signed scalar comparison remain open routes.

The [selected Poisson formulation](../work/selected-current-poisson.md) weakens the required current hypothesis to a positive response at a single selected iteration scale, after momentum integration against the packet weight. It retains the proved $5/3$ primitive cost and avoids asking for a global Fejér constant. Separately, the [complete scalar-charge contact](../work/difference-current-contact-capacity.md) has order $\log a$; the adopted [matched-label calculation](https://github.com/TheorySwampland/research-atlas-cache/blob/e2eebb6e4c082f76f1e357648eac7e90867335c5/problem/0098-xxx-stationary-kpz-scaling/attempt/20261030-current-spectrum/work/sharp-contact-capacity.md) sharpens it to $(25/288)\log a+o(\log a)$. A discrete corrector identity in the same attempt retains an additional nonnegative off-invariant current term. Neither the static coefficient nor a dressed dispersion supplies the required positive dynamical upper bound.

The weaker signed scalar comparison now has an [exact mixed-spin network representation](../work/mixed-flow-source-network.md). Uniform time discretization turns the actual joint $H/K_a$ packet covariance into a finite auxiliary trace retaining marked spin-$1/2$ sources and giant factors. Scalar matching is equivalent to a signed Laplace difference of its two marginal traces; difference-flow freezing is not imposed. The fundamental sector stays two-dimensional and grows with the word, so the previous all-large-spin comparison does not apply. A separate parity estimate shows that an unfiltered physical energy or current bond retains essentially all its norm outside $o(a^2)$ initial cut factors. This rules out a short-window local replacement of that source, not the filtered scalar comparison.

A [nonzero real rapidity](../work/nonzero-rapidity-probe.md) changes the leading comoving phase to the physical-energy direction. Opposite-rapidity ratios have zero drift and permit cancellation of higher dispersion coefficients. Their [exact heights](../work/opposite-rapidity-height.md) nevertheless retain nonzero low Pauli-weight components, including a weight-three component at zero momentum. Dispersion tuning alone therefore does not give the needed source cancellation. A [positive average](../work/rapidity-probe-averaging.md) has an unconditional linear primitive cost, but its diffusive random clock changes a bounded phase-density current average from order $N^{-1}$ to order $N^{-1/2}$ in squared norm. This does not improve the corner estimate without further spectral information.

## A finite-momentum constraint on the target

The [momentum-dependent charge construction](../work/momentum-charge-dressing.md) gives exact comparisons for the projected memory $\mathcal K(k,z)$, using $\mathcal K(0,z)=4\widetilde G(z)$ and the bounded anchor-changing generator. In particular, with $v(k)=2\sqrt2|\sin(k/2)|$ and $w=\sqrt{z^2+v(k)^2}$,

\[
\mathcal K(k,z)\geq\frac{z}{w+v(k)}\mathcal K(0,w).
\]

On the actual proposed scale, write $\mathscr R_\varepsilon(p,z)=\varepsilon^{3/2}R(\varepsilon p,\varepsilon^{3/2}z)$. The logarithmic current bound then proves, for every nonnegative Schwartz $\psi$,

\[
\boxed{
\liminf_{\varepsilon\downarrow0}
\frac{\int\psi(p)[z^{-1}-\mathscr R_\varepsilon(p,z)]\,dp}
{\varepsilon\log(1/\varepsilon)}
\geq\frac{\sqrt2}{98304z\log2}\int|p|\psi(p)\,dp.
}
\]

The [finite-momentum slow-current construction](../work/finite-momentum-slow-gauge.md) improves this consequence to

\[
\boxed{
\liminf_{\varepsilon\downarrow0}
\frac{\int\psi(p)[z^{-1}-\mathscr R_\varepsilon(p,z)]\,dp}
{\varepsilon^{3/4}[\log(1/\varepsilon)]^{-1/4}}
\geq\frac cz\int|p|^{3/4}\psi(p)\,dp,
\qquad \psi\geq0.
}
\]

A local correction removes the scalar gauge's extra Fourier phase in the contact region while retaining the slow currents in the separated region. Its contact is controlled exactly at every momentum, and Pauli-weight parity keeps the trial orthogonal to the spin-density mode. This is stronger than transferring the zero-momentum power bound by the bounded-anchor comparison alone. Its lower bound nevertheless tends to zero before normalization. It does not establish order-one broadening or select a limiting shape. The momentum-to-frequency ratio diverges on the KPZ scale, and controlling that regime remains essential.

## Static optimization and a dynamical contact obstacle

The [complete static optimization](../work/static-charge-capacity.md) is now explicit. For all real spectral parameters and all auxiliary spins $s=n/2$, $n\leq N$, the supremum of squared current–magnetization contact divided by susceptibility is

\[
\mathcal C_N=\frac{H_N}{18}+\frac{1+T_{N+1}}{36},
\qquad 0\leq T_{N+1}\leq\frac14.
\]

Thus adding every spectral parameter and auxiliary spin improves constants but retains logarithmic growth. This is an optimization within the specified transfer span, not an upper bound on physical transport or on all conserved operators.

A faster variational rate needs additional dynamical information. The [midpoint-current calculation](../work/slow-charge-current.md) and [cross-shell analysis](../work/cross-shell-current-bound.md) prove a [uniform positive current cost](../work/midpoint-peripheral-spectrum.md) across the entire transfer span, including arbitrary spectral smearing, auxiliary-spin mixtures, and constant affine endpoint gauges. [Occupied-site centering](../work/centroid-current-gauge.md) also retains a positive cost. Ordinary internal spectral derivatives reduce to endpoint gauges. [Uniform transverse cut insertions](../work/internal-gauge-parity.md) are orthogonal to the current correction needed, while [linear antisymmetric cut insertions](../work/antisymmetric-cut-current.md) retain an explicit positive four-spin residual. More general internal gauges remain unexcluded.

A distinct [two-carrier gauge](../work/two-carrier-current-gauge.md) improves the full scalar-current norm. Its primitive is the rapidity derivative of the fused $R$ phase at a cut, and its one-step current cross is an exact expression in the mixed-spin kernel. Repeating the transformation and using the [centered source/detector Dirichlet bound](../work/scalar-dirichlet-current.md) gives

\[
\sup_k\|\kappa_{a,N}^{g}(k)\|_k^2
\leq C\left[N^{-1}+a^{-1}+\frac{N}{a^2}\right].
\]

Choosing $N\asymp a$ gives a squared current norm $O(a^{-1})$. The [local collision contraction](../work/scalar-collision-contraction.md), exact target-row algebra and quantum divergence identities control the entire signed Fourier tail. A temporary source-endpoint change is restored in the full fiber norm, so the final estimate applies to the actual continuity current. The primitive has squared fiber norm $O(a^6\log a)$, and the HS tail length is $O(a^3)$ with polynomial prefactors. These costs enter the lower-bound optimization explicitly.

The [temporal spin gauge](../work/temporal-gauge-bootstrap.md) gives an exact simplification: at equal Abel frequencies, its separated density-norm and current-gradient contributions sum to $Cz^2\|f\|_2^2/4$, where $C$ is the scalar-charge susceptibility. The explicit spatial gauges give the $1/7$ lower response power stated above. An [alternate Abel construction](../work/abel-scalar-current-bound.md) also controls the finite-profile contact with a two-frequency argument. The [bootstrap analysis](../work/response-bootstrap.md) explains why response divergence alone does not construct a better slow current: it imposes a lower cost on its primitive, and repeated averaging cannot improve the available return majorant without new information.

The [two-cluster construction](../work/cluster-memory-bound.md) retains an arbitrarily long internal spin cluster exactly and produces a contact Schur complement. Its boundary response requires a full operator Weyl inverse. Replacing that inverse by the scalar spin return is unjustified. There is a sharp domain obstruction: an overlapping scalar cluster can annihilate, erasing a separation label, so the naive contact product is not closable even in the spin Liouvillian graph norm. This occurs already for the local chirality charge in the relevant spin/parity sector.

An [exact unitary-Lax identity](../work/operator-density-bound.md) gives a stronger operator statement: every anchored partial density has operator norm at most $3/4$, uniformly in auxiliary spin and truncation range. It controls physical contact multiplication directly. The label-erasure example shows why this alone does not control the contact trace after taking the translation quotient. The remaining mixed current–scalar-charge response is a concrete common obstacle for the cluster, temporal-gauge, and fusion descriptions.

## An exact oriented boundary variable

The unitary density identity also supplies a constructive advance beyond scalar variational bounds. The [boundary-spin algebra](../work/boundary-spin-algebra.md) defines bounded operators $\boldsymbol B_{s,\lambda;x}$ in the right half-chain, obeying the exact spin-$s$ algebra and Casimir. The proof takes finite unitary trains, uses the exact charge norm to show that all auxiliary-spin second moments are transferred into the physical tail, and passes multiplication to the bounded Hilbert–Schmidt limit. The anchored charge density is exactly

\[
q_{a,\lambda;x}=\frac a{\lambda^2+a^2}
\boldsymbol\sigma_x\cdot\boldsymbol B_{s,\lambda;x+1},
\qquad a=s+\frac12.
\]

At $\lambda=a$, its shifted normalization $2q_a+1/(2a)$ is a Hermitian unitary. This is a statement about the unprojected anchored density; reflection-odd combinations need not retain that spectrum. The boundary algebra lives in the tracial von Neumann closure, with exponentially small Hilbert–Schmidt tails, rather than an asserted operator-norm-local tail.

The [spatial scaling theorem](../work/boundary-spin-spatial-law.md) now proves that the full finite-dimensional quantum moment law of $\boldsymbol B_{\lfloor a^2y\rfloor}/a$ converges to stationary spherical Brownian motion with generator $\Delta_{S^2}/4$. An auxiliary-rank Casimir supermartingale bounds squared commutators by $O(a^{-2})$ uniformly in separation, so crossed operator products have the same classical limit as spatially ordered ones.

The [weak-field extension](../work/boundary-spin-biased-law.md), for $h=b/a$ and $|b|<1/8$, gives the spatial generator

\[
\frac14\Delta_{S^2}+\frac b2\nabla n_z\cdot\nabla
-\frac b2(\boldsymbol e_z\times\boldsymbol n)\cdot\nabla,
\]

with invariant density proportional to $e^{2bn_z}$. A [weighted Hardy estimate](../work/biased-charge-kernel.md) sharpens the density-transfer gap to $1/(16a^2)$ and justifies this natural field window. The same note derives exact all-spin biased contact and diagonal Gram formulas, while the mixed-field Gram bound remains open.

There is also an [exact integrable transformation](../work/boundary-spin-transform.md). The local exchange with the carrier defines a trace-preserving full-chain automorphism; its half-chain restriction leaves the finite boundary-spin algebra as its relative commutant. Explicit RLL and [boundary-divergence identities](../work/boundary-transform-dynamics.md) prove that these transformations commute with each other and with the XXX time evolution. At the fundamental swap point the transformation is lattice translation, and its rapidity derivative recovers the Hamiltonian generator. Its static spin cross-kernel is explicit, but projecting that kernel onto one-spin observables cannot be iterated as a Markov dynamics: higher-weight amplitudes retain coherence.

The [joint-carrier theorem](../work/joint-boundary-spin-law.md) extends this to every finite set $a_i\sim\xi_i/\delta$, $\lambda_i\sim y_i/\delta$. In the spatial direction toward decreasing lattice position, the limiting orientations satisfy

\[
dN_i=\frac{\xi_i(I-N_iN_i^{\mathsf T})+y_iR_{N_i}}{\xi_i^2+y_i^2}\,dW
-\frac{N_i}{\xi_i^2+y_i^2}\,du,
\qquad R_n v=v\times n.
\]

Cross-label quantum commutators vanish in the limit. Synchronous contraction gives a unique joint stationary law. For two distinct labels, $z=N_i\cdot N_j$ has density proportional to $(B-2Az)^{-2}$, where $A=\xi_i\xi_j$ and $B=\xi_i^2+\xi_j^2+(y_i-y_j)^2$; its first moment reproduces the mixed-spin kernel exactly in the continuum limit.

The same theorem identifies $W$ with the scaled microscopic Pauli field, so the physical spin field is $W/2$. An [explicit inverse stochastic differential](../work/orientation-noise-reconstruction.md) recovers $W$ from two distinct carrier paths. The [orientation-noise transformation](../work/orientation-noise-transform.md) also preserves Gaussian noise and has an exact Burke-type cut independence: its output is Brownian in its own filtration, independent of the terminal carrier. These are spatial equilibrium statements and give a concrete nonlinear static spin functional. They are not an identification with independent Bethe-string counts.

The [physical-time law](../work/boundary-spin-time-law.md) is separately exact:

\[
\delta B_x=i\left[h_{x-1,x}+\frac{S_x\cdot B_{x+1}}{\lambda^2+a^2},B_x\right]
=j_{x-1}-\theta_{s,\lambda}(j_{x-1}).
\]

Its initial drift velocity is of order $a^{-1}$ across a spatial correlation length of order $a^2$, yielding a finite initial advective response on $t\sim a^3$. The orthogonal-force spectral moment is larger than the squared drift frequency, so these data do not close an advective equation. A positive spectral-filter inequality connects the boundary return to the physical spin resolvent, but the residual memory and long-time limiting covariance remain unproved.

The [linear reconstruction theorem](../work/linear-carrier-reconstruction.md) gives a stronger bridge. Normalize zero-rapidity carriers by $3B_a/[2(a^2-1/4)]$ and average over $n$ dyadically separated giant sizes $a_i\sim\eta2^{-i}/\delta$. For a smooth spatial packet $f$, the limiting squared error from the physical Pauli packet is at most

\[
\frac{31}{30n}\|f\|_2^2
+\frac{32\eta^4}{9n^2}\|f'\|_2^2.
\]

Unitarity makes the resulting correlation error uniform over every physical time, including the proposed $\delta^{-3}$ scale. Taking the microscopic limit first and then $n\to\infty$ gives an exact equivalent target in terms of the carrier resolvent matrix. A future carrier time limit would therefore address the original weak spin profile directly; no convergence of stochastic reconstruction integrals in physical time has to be assumed.

## What the continuum parameter flow does and does not determine

The continuum Gaussian-noise transformations have an [explicit two-sphere refactorization](../work/orientation-refactorization.md), commute pathwise, and satisfy a parametric Yang–Baxter identity. Their [scalar charge phases](../work/boundary-charge-phase.md) also arise directly from microscopic cell charges:

\[
\mathcal Q_i=\frac{\xi_i^2}{\xi_i^2+y_i^2}\int N_i\cdot dW.
\]

Each normalized phase is Brownian and independent of its own orientation path. Distinct-label phases have a non-Gaussian collective cell law. This supplies a joint static charge field consistent with the exact Gaussian physical spin, beyond an independent frozen-count ansatz.

Differentiating the continuum maps is singular. The [stationary tangent](../work/noise-transform-tangent.md) exists in $L^p$ for $p<2$ and has an explicit heavy-tailed law, but no finite variance. The [microscopic matching calculation](../work/rapidity-flow-limit.md) proves that the corresponding derivative norm diverges logarithmically with auxiliary size, even after nonzero Schwartz spatial smearing. Finite-tail derivatives and derivatives tested smoothly in rapidity do converge. Strong stationary $L^2$ generator matching does not.

The fundamental Hamiltonian tangent lies in the additional quantum boundary regime $a=1$, corresponding to $\xi=\delta$ in giant scaling. Neither fixed-positive-$\xi$ parameter-flow convergence nor the spatial Burke identity controls this regime on physical time $\delta^{-3}$. The [mixed boundary streaming matrix](../work/boundary-streaming-matrix.md) makes another part of the gap explicit: finite-family first-time forms require genuine label mixing, and every fixed projection leaves a larger residual-force second moment. A closed finite-mode transport equation cannot be inserted on the basis of the static law alone.

There is a [weak initial-current matching result](../work/weak-current-form.md). On every fixed common-cut carrier polynomial, the singular continuum tangent requires the fundamental Casimir factor $3/4$ to match the microscopic current. Its operator is an explicit commutator of the common-noise vector fields. Fixed smooth physical-noise cylinders instead have vanishing current pairings, while the microscopic flux norm diverges. This identifies a distributional current form, rather than an $L^2$-continuous Gaussian current or a closed time generator.

A [closed rapidity flow](../work/regularized-rapidity-flow.md) is now constructed at every fixed positive carrier label. The centered maps $\mathcal T_{\xi,h}\mathcal T_{\xi,0}^{-1}$ commute and have a dense invariant derivative domain in $L^p$, $1<p<2$. Their Poisson resolvents converge, yielding a unique Gaussian-preserving Koopman group $G_\xi$ and a closed skew-adjoint $L^2$ generator on a different spectral core. The original linear packets need not lie in that generator's $L^2$ domain.

The [stationary quantum tangent theorem](../work/stationary-quantum-tangent.md) connects this group to an actual microscopic charge flow. Its key identity represents the stationary derivative by a finite two-spin matrix $-i[2H_J,S_A]$, where $H_J$ is the harmonic number of the total auxiliary spin. A Sylvester regularization and exact block estimates give a uniform weak-$L^2$ tail and convergence in every tracial $L^p$, $1<p<2$. Commuting Duhamel and Poisson bounds then prove compact-time-uniform covariance and bounded multitime convergence for the flow generated by $-Q_a/\xi_\delta$, with $\xi_\delta=\delta a\to\xi>0$. Smooth physical spin packets and their averaged resolvents are included by truncation.

This is a dynamical limit for giant conserved-charge flows. The [calibrated boundary family](../work/boundary-charge-dispersion.md) is

\[
H_{\delta,a}^{\rm reg}
=\frac{Q_a}{2(\delta a)^3\gamma_a},
\qquad
\gamma_a=\frac{4a^2-1}{3a^2}.
\]

At $a=1$ it is exactly $\delta^{-3}H$; at fixed $\xi=\delta a>0$ its continuum clock is $G_\xi(-3t/(8\xi^2))$. Its corrected dressed giant-string energy differs from the physical one by $O(\xi^2)$ on every positive target-label compact set, uniformly through the joint parameter regime. This is a dispersion comparison, not a proof that the corresponding spin covariances agree near the fundamental boundary.

The [temporal Lax equation](../work/regularized-time-lax.md) gives this regularized flow an explicit endpoint-gauge connection and finite fractional-moment current energy. Brownian dilation reduces its singular small-label clock to a long-time, small-momentum problem for the single flow at $\xi=1$. Its packet covariance has a controlled short-time modulus, while the second spectral moment is infinite. The [centered-current kernel calculation](../work/centered-current-kernel.md) resolves a contact issue: centering makes the same-cut pairing zero, but a fast spatial boundary layer restores the same limiting future response and full derivative contact. With the $3/4$ clock correction, this gives an initial spatially tested microscopic generator form; it does not yet give a finite-time corner comparison.

The singularity is unavoidable in a stronger topology. The [exact local-charge kernel](../work/giant-local-charge-kernel.md) gives an $L^p$ cylinder-generator norm of at least $c_p/\xi$ for $1<p<2$, even after translation or fixed-axis rotation subtraction. Its divergent quadratic component has an [independent Gaussian spatial limit](../work/ultraviolet-generator-fluctuation.md) after multiplication by $\xi$. These facts keep the physical comparison at the scalar covariance or resolvent level.

The domain restrictions are also explicit. Positive-label carriers lie in Gaussian Sobolev $H^s$ exactly for $s<1$, where [ordinary cylinder approximation does not close the physical current form](../work/carrier-gaussian-core.md). An [area-shift regularization](../work/area-current-regularization.md) realizes the same Lie-bracket insertion but is singular relative to canonical enhanced Wiener measure. Neither restriction contradicts the new spectral-core group construction.

A [controlled microscopic transform product](../work/critical-transform-product.md) gives a more direct time representation. With

\[
T_h=\theta_{1/2,-h/2}\theta_{1/2,h/2}^{-1},
\qquad
A_\delta[\varphi]=\delta\sum_x\varphi(\delta^2x)\sigma_x^z,
\]

exact commutation of the charge flows and spin continuity give

\[
\|(T_h^m-\alpha_{2mh})A_\delta[\varphi]\|_2
\leq C|2mh|h^2\delta^2\|\varphi'\|_2.
\]

Thus $h=\delta$ and $m\asymp\delta^{-4}$ approximate physical time $t=\tau\delta^{-3}$ with an $O(\delta)$ covariance error. Fixed higher-order symmetric products improve the step requirement. The missing quantity is the input/output covariance of this growing product: all its carriers have the quantum boundary label $\xi=\delta$, outside the fixed-positive-label Brownian theorem.

The [giant-generator projection estimate](../work/giant-generator-obstruction.md) makes one limitation precise. The projection of $H$ onto the entire real-rapidity charge span with auxiliary size at least $A$ has norm $O(A^{-1})$, even allowing arbitrary coefficients. Positive giant labels therefore cannot approximate $H$ in susceptibility norm. This rules out that strong-generator replacement, while leaving singular unitary limits on coarse observables open.

The [linear stochastic Lax construction](../work/stochastic-spin-lax.md) provides another static description. Its spinor direction gives the orientations, and its centered lognorm gives the scalar charge phase. Finite-cell analytic matrix elements have a positive zero process with mean intensity exactly matching the zero-field giant-string particle intensity. The stationary projective line itself is not holomorphic in the spectral parameter.

The [fluctuation comparison](../work/lax-bethe-fluctuation.md) now proves agreement of the full dressed thermodynamic covariance, including its nonlocal part. In inverted upper-half-plane coordinates $\zeta=x+ia$, put $L=-\Delta+2/a^2$. Both the long-cell zero covariance and the giant Yang–Yang Hessian give

\[
\Sigma(\phi,\psi)=\frac1{2\pi}
\left\langle L^{-1}\Delta\phi,L^{-1}\Delta\psi\right\rangle_{L^2}
\]

for compactly supported smooth label tests. An explicit mixed third-cumulant calculation also agrees for centered transfer-charge potentials, including the nonlinear change of available-state density. This cubic statement concerns the charge phases; their bounded endpoint difference from zero potentials is not enough to transfer an extensive third cumulant of zero counts.

There is also a [direct finite-chain spectral bridge](../work/finite-transfer-lax.md). For a chain of length $N\sim T\varepsilon^{-2}$ and centered spectral parameter $\mu=z/\varepsilon$, the normalized fundamental transfer eigenvalue, sampled with tracial multiplicity, converges to $\operatorname{Tr}M_z(T)$. The proof establishes characteristic-function convergence and tightness in the compact-open holomorphic topology, so the periodic-transfer zero divisor converges locally as well. This is a microscopic commuting-spectrum limit. Periodic-transfer zeros, randomized-boundary zeros, and Baxter roots remain distinct objects; the centered Baxter relation links candidate logarithmic derivatives to the Lax spectral curve.

The [periodic spectral analysis](../work/periodic-lax-spectrum.md) goes further. Fixed trace levels share the randomized-boundary process's bulk intensity and long-cell covariance; the discriminant combines two correlated level sets and has doubled intensity. The actual centered Baxter logarithmic derivative converges to the selected algebraic branch on nonreal exterior sectors, using a backward Riccati estimate. The spectral curve has infinitely many nonreal branch points. Full-plane Baxter-root control and an identification of interior spectral cuts remain open.

The [Brownian path-transform comparison](../work/brownian-pitman-reduction.md) supplies two exact spatial reductions. The Lax singular radius has a drifted Pitman law, and two sequential carriers give a hyperbolic Jacobi diffusion with an explicit spectral gap. Adjacent carrier workloads are independent exponentials at one cut, but their joint spatial quadratic variation retains a torsion angle. Thus these reductions do not identify a closed scalar Brownian queue or provide a KPZ formula.

## Exact cut-chain dynamics and observable reconstruction

At each fixed quantum auxiliary size, [reverse-role absorption](../work/finite-window-primitivity.md) constructs the physical half-chain algebra from independent cut-spin factors. The charge flow becomes a [nearest-neighbor spin-$s$ chain](../work/cut-rapidity-chain.md) with bond Hamiltonian $2aH_J$, up to a scalar, where $H_J$ is the harmonic number of the pair's total spin. This identifies the full fixed-auxiliary charge dynamics. It does not make the original Hamiltonian local in those coordinates.

The [discrete Euler theorem](../work/euler-carrier-drift.md) and [cut reconstruction](../work/cut-carrier-reconstruction.md) further prove an observable equivalence. At fixed $a$, coarse cut spins and coarse physical spins agree in tracial $L^2$ after the spatial conversion $x=4\chi_a r$. The error remains unchanged by any physical time evolution. The resulting normalized two-point Schwartz profiles agree for arbitrary diverging time sequences, without assuming a local Hamiltonian in the cut coordinate or a rate uniform in $a$.

There is a separate direct [continuum Euler proof](../work/continuum-carrier-drift.md), so the analogous classical statement does not exchange that fixed-$a$ limit with a semiclassical limit. The [continuum packet theorem](../work/continuum-spin-chain-packet.md) gives the all-time long-wave identification used in the conditional reduction above, including the reflection caused by the backward spatial coordinate.

The [selected logarithmic flow](../work/sequential-ishimori-flow.md) has collision-free coordinate trajectories. [Inverse Darboux reconstruction](../work/sequential-carrier-reconstruction.md) makes its cut algebra reducing for the Gaussian time group. The [discrete Hasimoto map](../work/ishimori-ablowitz-ladik.md) then yields focusing Ablowitz–Ladik coordinates with iid complex Cauchy law. This retains the missing torsion and phase. It is a selected critical-endpoint flow; uniqueness among every possible infinite-chain solution is not claimed.

The Cauchy state has an [exact normalized-transfer Lyapunov exponent](../work/ablowitz-ladik-spectral-law.md), $r\coth(2r)-1/2$ with $r=\log|\lambda|$. The [norming-data calculation](../work/lax-norming-dynamics.md) gives time equations for boundary amplitudes, projective ratios and zero residues, while the full spatial monodromy path reconstructs the physical noise. These formulas provide time-sensitive spectral observables, but do not evaluate the long-time spin profile.

The [thermodynamic ring theorem](../work/critical-ring-limit.md) now identifies the finite-periodic model with the selected flow. Periodic chains with iid initial spins converge in smooth local path law to that deterministic stationary solution, and their fixed local spin spectral measures converge. The proof combines local collision control with a [measure-preserving periodic Bäcklund branch](../work/periodic-backlund-branch.md), [exponential fixed-parameter projective convergence](../work/periodic-backlund-limit.md), and [conditional-operator selection](../work/commuting-chain-selection.md). Simultaneous transformation invariance forces every subsequential two-time operator to equal the selected group. This avoids a general critical ODE uniqueness theorem and does not exchange a small-step limit with the thermodynamic limit.

The [critical uniqueness estimate](../work/critical-chain-uniqueness.md) remains relevant to broader uniqueness: it gives integrated stiffness of order at most $N(\log N)^{2+\varepsilon}$ almost surely and $O_{\mathbb P}(N\log N)$, while the positive-temperature uniqueness class is almost surely empty at the iid endpoint. The ring-selection theorem does not assert uniqueness outside its equivariant stationary class.

A genuine long-time estimate is available for the regularized flow: its [time-integrated current bound](../work/regularized-current-resolvent.md) is $\|I_T\|_2^2\leq CT\sqrt{\log(e+T)}$, with a corresponding momentum-integrated resolvent bound. The instantaneous current's infinite variance is handled by truncation and a bounded-spin corrector. This remains too weak to select the KPZ scale or function.

The adopted [classical cusp theorem](https://github.com/TheorySwampland/research-atlas-cache/blob/e2eebb6e4c082f76f1e357648eac7e90867335c5/problem/0098-xxx-stationary-kpz-scaling/attempt/20261030-current-spectrum/work/critical-spin-cusp.md) proves the exact small-time increment $\|G_tX-X\|_2^2\sim(2\kappa^2/3)\sum_j|v_j-v_{j+1}|^2t^2\log(1/|t|)$ for every finite real spin packet $X=\sum_jv_j\cdot n_j$. Its truncated second spectral moment has the matching sharp logarithmic coefficient. The same attempt proves that finite signed linear gauges already optimize the elementary current certificate, and that no nonconstant smooth finite cylinder lies in the $L^2$ generator domain. Its nonlocal time-regularized residual is in $L^2$; a still-open uniform spatial Fejér bound for that residual would improve the actual point-current variance to $O(T)$. The finite-packet cusp has no uniform growing-width remainder that would supply this estimate.

The [quantum extension](../work/uniform-quantum-current.md) now gives, for the accelerated spin-$s$ cut chain with $a=s+1/2$,

\[
\boxed{\|I_{a,T}\|_2^2\leq CT\sqrt{\log(e+\min(a,T))},\qquad a\geq1,\ T\geq2,}
\]

with an absolute constant. Spectral truncation, independence within each bond parity and the bounded-spin corrector make the estimate uniform through the divergent instantaneous-current variance. It yields a positive momentum-resolvent sum rule and convergence of integrated-current second moments to the selected classical flow at every fixed time. No rate uniform in growing time follows. On the index-chain KPZ scale $T\asymp N^{3/2}$, the resulting packet estimate is still too weak to prove the required fundamental-to-giant comparison.

A separate [quantitative construction](../work/growing-spin-classical-comparison.md) does reach a growing-time semiclassical window. For normalized cut-spin packets of length $N$, the quantum spin-$s$ and selected classical covariances agree at times $t=TN^{3/2}$, uniformly over bounded $T$, whenever

\[
\boxed{N\longrightarrow\infty,\qquad N^{15}=o(\log\log\log a),\qquad a=s+1/2.}
\]

The [uniform rapidity discretization](../work/uniform-rapidity-discretization.md) first approximates the actual time groups by $m=O(N^{15/2})$ centered steps of size $h=N^{-6}$, with covariance error $O(N^{-1/15})$. An [exact finite network](../work/finite-rapidity-network.md) expresses each word covariance using independent auxiliary spins and $O(N^{15})$ coherent fused vertices. A common polynomial approximation of the quantum and classical vertex, together with an elementary product-spin trace estimate, supplies an explicit sufficient large-spin threshold. The iterated logarithm is a conservative mathematical window, not a proposed transport scale.

The physical-source transfer can now be made on the same diagonal. An [exact prefix identity](../work/prefix-channel-saturation.md) expresses its full squared reconstruction error as a finite-channel total-spin return. A [spin-harmonic channel comparison](../work/spatial-channel-comparison.md) controls that return and proves growing-spin physical-to-cut reconstruction whenever $N^2\log(e+N)=o(\log\log a)$, a weaker requirement than the growing-time window. Both estimates can therefore be combined. For example, take $N_\delta$ asymptotic to $[\log\log\log(1/\delta)]^{1/16}$ and round $a_\delta$ near $\sqrt3/(2\delta\sqrt{N_\delta})$ as specified in the [conditional reduction](../work/kpz-profile-reduction.md). The calibrated charge matches the selected classical regularized source on the critical physical scale for every sufficiently small $\delta$. The fundamental difference flow $H-K_{a_\delta}$ and the classical long-time profile remain open; this new result is not a comparison with $H$ itself.

## Positive spectral data and the retained spin source

The finite periodic chain now has two complementary exact descriptions. The [action-angle representation](../work/periodic-spin-spectral-measure.md) writes its stationary spin covariance as a positive frequency measure. The frequencies are action derivatives of the Hamiltonian; the weights are Fourier coefficients of the reconstructed spins. Global rotation reduces the axial harmonics to $0,\pm1$, but leaves the internal angle dependence. Conditioning on the conserved monodromy trace and total spin removes the known conserved projection at nonzero momentum; it does not exclude every zero-frequency atom.

The [Potapov representation](../work/potapov-spin-ensemble.md) gives an explicit iid-spin ensemble for a Hermitian matrix, its real poles and positive rank-one norming residues. The full data reconstruct the spins by polynomial peeling. The residues satisfy a closed rational commutator evolution, and a normalized matrix factorization represents finite time. This supplies a stationary finite-dimensional spin integral without an unknown change-of-variable Jacobian. Its conserved spectral poles are not the temporal frequencies of the covariance measure. The ring theorem now justifies the thermodynamic passage for local spin correlations and fixed-scale Schwartz tests, with volume sent to infinity before time. The subsequent long-time profile is unproved.

A [thermodynamic source calculation](../work/thermodynamic-norming-source.md) evaluates information beyond the counting spectrum. Write a residue as $R_a=(w_a/2)(I+m_a\cdot\sigma)$ and put $\alpha_a=1-2(1+\lambda_a^2)/(Lw_a)$. The exact conditional projection of a physical spin is $\mathbb E[n_0\mid\lambda,R_a]=\alpha_a m_a$. The sum of the component projection masses has thermodynamic density

\[
\frac{d\lambda}{9\pi(1+\lambda^2)}.
\]

The [refined temporal estimate](../work/norming-source-temporal-regularity.md) bounds the relative frequency tail on $\Lambda\leq|\lambda|\leq2\Lambda$ by $C\min\{1,r^2\log(e+r^{-1})\}$, where $r=\kappa/[\Omega\sqrt{1+\Lambda^2}]$. It supplies every fractional temporal moment below two. The full second moment has no uniform thermodynamic bound: its derivative energy, truncated to closing-bond denominator at least $\epsilon$, has an explicitly positive coefficient multiplying $\log(2/\epsilon)$. These statements concern positive measures of overlapping conditional projections, summed in a direct-sum space, and do not identify the physical spin's spectral measure.

The proposed simple way to combine those projections is now excluded. For a fixed smooth compact spectral filter, let $F_{L,f}=\sum_a f(\lambda_a)\alpha_a m_a^z$ and $M_f=(9\pi)^{-1}\int |f(\lambda)|^2/(1+\lambda^2)\,d\lambda$. The [coherence theorem](../work/norming-source-coherence.md) proves

\[
\boxed{\liminf_{L\to\infty}L^{-1/2}\|F_{L,f}\|_2^2\geq\frac{M_f}{\sqrt{3\pi}},}
\]

while the direct-sum mass tends to $M_f$ and the local-spin contact remains finite. Thus the proposed uniform cross-pole Gram bound fails. Optimizing a fixed finite filter family still captures only $O(L^{-1/2})$ local-spin variance. The proof conditions on a long initial spin segment and identifies the leading conditional source as an explicit transported-axis integral.

The [exact transported-source calculation](../work/transported-source-capacity.md) resolves the whole deterministic-parameter linear span. Its Fourier Gram is diagonal with entries $G_L(m)/3$, where $G_L(m)$ is the occupation sum of a lazy walk appearing solely as a static coefficient identity. The optimal projection of $n_0^z$ has squared norm $1/[3G_L(0)]\sim\sqrt\pi/(3\sqrt{3L})$, even with volume-dependent spectral coefficients. This is not a general failure of a spectral route: macroscopic packets have an explicit nonzero limiting compression kernel, and the full nonlinear matrix data reconstruct the spin exactly. Improved diagonal temporal regularity alone does not repair the divergent coherent norm.

There is now a bounded replacement. The [norming-frame theorem](../work/norming-frame-reconstruction.md) proves, for every fixed smooth compact filter and fixed cut,

\[
\boxed{\frac1L\sum_a f(\lambda_a)m_{a,j}m_{a,j}^{\mathsf T}
\longrightarrow\frac{c_f}{3}I_3\quad\text{in }L^2,
\qquad c_f=\int\frac{f(\lambda)}{\pi(1+\lambda^2)}\,d\lambda.}
\]

The proof combines deterministic pole interlacing with a square-root-volume eigenaxis variation estimate, then uses independent Haar limits at every pair of distinct spectral parameters. Acting on $n_j$ replaces the conserved average $\alpha_a$ by its local amplitude $a_{a,j}=n_j\cdot m_{a,j}$ and reconstructs the physical spin strongly. Its normalized finite-packet temporal spectral measure approaches the actual spin spectral measure in total variation, with an error uniform over the same ring's evolution time. This source replacement does not interchange the thermodynamic and long-time limits.

The [local-density balance](../work/norming-density-current.md) gives $\dot a_j=J_j-J_{j+1}$ and the exact equilibrium current law

\[
J_j=v_\lambda a_{j-1}+\kappa\sqrt{1-a_{j-1}^2}\,Z_j,
\qquad v_\lambda=\frac{2\kappa\lambda}{1+\lambda^2},
\qquad p_Z(z)=\frac1{2(1+z^2)^{3/2}}.
\]

Here $Z_j$ is independent of the preceding spatial history, but is not fresh noise in physical time. The vector source has an additional cut-transport and precession torque. For an even high-label filter the frame reconstructs the full physical spin current, while the remaining torque coefficient is of order $\Lambda^{-2}$. Thus slow pole precession does not provide a slow physical current: the residual in the displayed current law retains the leading physical flux.

A complementary [transported-source construction](../work/transported-current-drift.md) uses geometrically weighted deterministic-parameter fields and subtracts their shifted spatial mean. The resulting source has physical one-spin projection exactly $n_j$, and its full static cross-label covariance is spatially white with an explicit kernel. Its full weak generator form couples only equal or neighboring sites and is evaluated analytically. At spectral parameters $\lambda=\Lambda/\delta$, physical momentum $k=\delta^2p$ and geometric regulator $e^{-\nu\delta^2}$, the form divided by $\delta^3$ has an explicit finite limit containing both a momentum drift and a real antisymmetric coupling between spectral parameters. This is an actual signed temporal first-moment form, rather than only a one-spin projection. The [exact covariant time law](../work/transported-source-time-law.md), however, retains endpoint currents and a rotating left frame; its positive full-source spectral estimate remains much broader. A small signed first moment does not bound positive spectral width, and the complementary temporal response remains unresolved.

An [exact neighboring-anchor cancellation](../work/compensated-source-current.md) now gives positive control of the full compensated packet. Its squared time increment is bounded by $C[T^2\delta^4\log(e/\delta)+(T\delta^{7/3})^{4/3}]$. This controls frequencies above $\delta^2\sqrt{\log(1/\delta)}$, improving the previous order-$\delta$ full-source estimate but still missing the required $\delta^3$ scale. The [complementary-force calculation](../work/compensated-source-force.md) resolves the omitted fresh-spin spherical harmonics explicitly. Degrees at least three lie outside the entire translated source span, and their positive Gram dominates the static source Gram. Same-cut label averaging cannot remove them; cancellation between neighboring spatial anchors must be retained.

The full weak kernel also admits an [explicit selfadjoint completion](../work/transported-form-resolvent.md), realized as one spin coordinate coupled to two half-lines. Its positive spin resolvent is evaluated exactly. At fixed regulator it is diffusive; tuning the regulator to make the clock cubic produces a $|p|^{9/4}$ Fourier cusp rather than the target's nonzero quadratic term. This excludes that closed surrogate as the KPZ profile, while leaving the actual spin dynamics unresolved. The physical complementary response can change the resolvent without changing the already computed static Gram or signed first moment.

The [complete continuum force optimization](../work/compensated-force-capacity.md) now shows that deterministic label mixing cannot remove the remaining high-angular force at nonzero momentum while retaining unit spin contact. Its sharp cost is at least $c_*p^2$, where $c_*=(2\sqrt2-2)/(2\sqrt2-1)$; for controlled microscopic families this retains an order-$\delta^2$ force. This is an ultraviolet statement, not a lower bound on positive low-frequency spectral mass. The [actual singular-source memory](../work/singular-source-memory.md) instead defines a positive Schur remainder directly from compressed full resolvents, without assuming an $L^2$ force. For a unit source $X_\delta$, bounded critical memory is exactly a domain-lifting problem: find $Z\perp X_\delta$ with bounded norm and $X_\delta+Z$ in the actual generator domain, whose full generator is $O(\delta^3)$. Existing smoothing lifts cancel the divergent harmonic energy but only give squared generator norm $O(\delta^4\log(1/\delta))$. They yield a genuine all-frequency resolvent floor, still too small at the target scale.

The local marked scalar density has a further [oriented interpretation](../work/twisted-spin-flow.md): a spatial unitary twist and a common moving frame turn it into a spin component of a local flow combining the Ishimori current with a chiral vector current. Its finite-ring magnetic current curve is exactly $j_\theta(h)=\kappa\sin\theta[\coth h-h\operatorname{csch}^2h]$. The [hierarchy calculation](../work/twist-hierarchy.md) identifies the chiral generator with the phase of the rank-one monodromy trace, proves its commutation with the usual modulus Hamiltonian, and constructs commuting critical selected groups through positive-label tangents. These exact dynamical structures do not by themselves establish a Galilean limit or the physical spin profile.

The commuting group does provide a [controlled current gauge and source filter](../work/commuting-flow-current-gauge.md). A chiral Abel filter $Q_\eta=\eta(\eta-B)^{-1}$ preserves physical spin-packet correlations under every Ishimori time, with error bounded by $C\delta^2\eta^{-1}\sqrt{\log(e+1/\eta)}$. Thus $\eta_\delta\gg\delta^2\sqrt{\log(1/\delta)}$ is an admissible shrinking filter window. Filtered compensated trials retain their physical-spin contact and have no larger norm. The exact current rectangle identity also supplies a square-integrable primitive and a positive decomposition of the regularized current. It does not yet bound the filtered vector force at frequency $\delta^3$.

The [initial chiral Euler calculation](../work/chiral-euler-source.md) identified a static Gaussian residual of size $\sqrt{\log N}$ after subtracting drift two. The [iterated-current theorem](../work/chiral-euler-iteration.md) now supplies the missing time cancellation: on the same step sequence $\epsilon_N=N^{-1}$ it proves continuous speed-two transport with error $O((\log N)^{-1/8})$, uniformly under every common Ishimori time. Its full-tail contraction and subpolynomial corrector radii control the actual finite-momentum packet; the divergent instantaneous residual is not replaced by a formal derivative of a fixed-radius limit.

There is an exact scalar-sector benchmark for cross-flow smoothing. The [twist-character spectral theorem](../work/twist-invariant-spectrum.md) makes the joint $A/B$ spectrum radial for a globally rotation-invariant twist character. Its covariance is a mixture of $J_0$, and its resolvent is a radial integral of $(z^2+r^2)^{-1/2}$. Such sources have no nonzero temporal atom and cannot be nonzero $L^2$ time coboundaries. Character decomposition also gives absolute continuity away from zero and a weak long-time limit modulo common invariants throughout the rotation-invariant algebra. For centered bond energy, perpendicular-flow Abel smoothing of its actual $A$ derivative has squared norm at most $C\eta$. Energy correlations are identical under the two flows and remain reflection-even, so the chiral group cannot translate every sector at the nonzero spin drift. The vector spin retains the temporal frame and is not covered by this scalar spectral theorem.

The [full scalar-filter optimization](../work/scalar-cross-flow-capacity.md) tracks a cost omitted by a smoothing-only argument: narrowing the perpendicular Abel filter loses the source contact unless a joint invariant component survives. It evaluates the optimal positive capacity of every trial $h(H_B)f$ from the actual radial measure. This does not furnish a source-preserving slow vector lift. A new [bounded energy–spin source](../work/energy-spin-source.md) is outside the transported-source span, has an explicit finite-range Gram, and retains $2/3$ of long-wave physical-spin variance. Its scalar energy derivative is controlled, but its exterior vector commutator remains in the actual domain-lifting problem.

There are now two exact physical-vector formulations of that remainder. The [frame resolvent](../work/vector-frame-resolvent.md) represents the spin-one sector by three invariant body components and an explicit matrix connection. Its chiral current lies along the internal rotation axis; eliminating the transverse components leaves a positive exterior-spin Schur response. The twist-covariant pair has nonzero vector curvature, explaining why scalar radiality cannot simply be applied. Independently, the [nonlinear current-area identity](../work/chiral-current-area.md) decomposes the ordinary chiral-filtered current into a controlled $L^2$ term and an explicit temporal-area force with a bounded first factor. Neither formulation yet bounds the remaining positive response on the cubic scale.

The [two-time energy equation](../work/two-time-energy-toda.md) supplies an exact Toda identity and a quantitative local nondegeneracy law for the two exterior tangent forces. The [antiparallel-pair calculation](../work/antipodal-chiral-scattering.md) then gives a controlled finite-ring local limit: both fast times become perpendicular straight motions on a flat cylinder. In that frozen-exterior limiting system, an Abel filter genuinely regularizes the vector current's logarithmically divergent norm. Almost angular trajectories cause an explicit logarithmic upper loss. The full chain still requires estimates through the transfer of a singular bond toward a neighboring puncture and under evolution of the exterior spins; the local result is not a full-flow regularization theorem.

A [flat frame extension](../work/flat-frame-response.md) retains the complete ordered temporal rotation at every real spectral label. After Cauchy averaging over that label, it gives a positive dressed-current norm of order $O(z)$ and an explicit ordinary-current remainder. A new [spatial matrix corrector](../work/frame-corrector-mixing.md) controls the actual Wilson line more sharply:

\[
\|V_{A,\lambda}(T)-I\|_p+\|V_{B,\lambda}(T)-I\|_p
\leq C_p\left[
\frac{\sqrt{|T|}\log(e+|T|)^{1/4}}{\sqrt{1+\lambda^2}}
+\frac{|T|}{1+\lambda^2}\right],\qquad1<p<2,
\]

in unit clocks. An exact Lax identity and a spatial matrix martingale estimate retain all ordering. A shrinking angle window $\epsilon=z^\alpha$, $1/2<\alpha<1$, now permits both removal of the frame for bounded sources and positive perpendicular-flow smoothing. This proves, on the entire physical $L^2$ space,

\[
\boxed{P_{\ker A}=P_{\ker B}=P_{\ker A\cap\ker B},\qquad
G_A(t),G_B(t)\rightharpoonup P_{\ker A\cap\ker B}
\quad(|t|\to\infty).}
\]

The long-time step averages the joint physical spectrum over a shrinking angular window; it does not assume that spectrum itself is radial. The result excludes nonzero temporal eigenvalues and establishes a limit for every fixed local covariance. It does not show that the common invariant subspace consists only of constants, establish absolute continuity outside the scalar invariant sector, or give the momentum-uniform rate needed for KPZ. Equality of the invariant sigma-algebras also implies that the ordinary $B$-filtered physical current tends to zero in $L^p$, $1<p<2$: its invariant projection is already zero under $A$ by the integrated-current bound. Projection equality alone gives no rate or $L^2$ regularity. The dressed singular current still has an explicit frame remainder, so its positive $O(z)$ bound is not transferred by this bounded-source argument.

A [quantitative cutoff and frame transfer](../work/quantitative-cross-current.md) now supplies an actual rate for that ordinary current. In unit clocks, with $Q_\eta=\eta(\eta-B)^{-1}$,

\[
\|Q_\eta g_0\|_p\leq C_p\eta^{\xi_p}\log(e/\eta)^{1/4},\qquad
\xi_p=\frac{2-p}{28-10p}>0,\qquad1<p<2.
\]

The proof uses a bounded anchor-current cutoff fixed exactly by the twist, a first radial frequency moment bounded by $CR\log(e+R)^{1/3}$, and the known direct $A$-current average. It also gives the symmetric $A$-filtered $a$ estimate and ordinary Cesàro rates. This is uniform in a single cut's position, not a susceptibility bound.

The [positive-response conversion](../work/cross-current-positive-response.md) extracts every integrated-current moment below order four from the existing tail argument. For $J_z=(z-A)^{-1}g_0$ it gives the explicit full physical estimate

\[
\boxed{\|Q_\eta J_z\|_2^2
\leq C\min\left\{z^{-1}\sqrt{L_z},\,
\eta^{1/26}z^{-3/2}(L_\eta L_z)^{1/4}\right\},\qquad
L_s=\log(e/s).}
\]

Its positive small-frequency consequence yields $|H_B|^{-\sigma}J_z\in L^2$ for every $\sigma<(11-4\sqrt7)/18$ at fixed $z>0$. It also bounds the retained nonlinear area force after the same regularization. These are genuine vector response bounds. They neither prove $Q_\eta g_0\in L^2$ nor improve the unfiltered point-current growth bound: the $z$ loss and spatial summation cost remain too large in the source-preserving KPZ window.

A separate [spatial truncation argument](../work/fejer-current-growth.md) now controls the actual time-averaged current $R_{h,j}=h^{-1}\int_0^hG_A(t)g_j\,dt$:

\[
\sup_{k_0}\,n\left\|\frac1n\sum_{j=1}^ne^{-ik_0j}R_{h,j}\right\|_2^2
\leq C_\kappa\left[\log(e+n)+\|R_{h,0}\|_3\right].
\]

The right side is $C_\kappa\log(e+n)$ uniformly for $h\geq1$. The proof retains adjacent-current dependence and interpolates only the truncated tail. It yields local spatial spectral mass $O(\epsilon\log(e/\epsilon))$, fractional spatial primitives of order below $1/2$, and a full physical-spin packet increment bound $C h^2\log(e+N)/N^2$. Its normalized resolvent deficit is at most $C\log(e+N)/(N^2z^2)$. The bounded Fejér criterion from the cache is still open: the retained truncated-current time covariance carries the remaining logarithm.

The frame comparison is sharper for long-wave packets. The earlier [packet theorem](../work/packet-frame-comparison.md) required $|\lambda_N|/(\sqrt N\sqrt{\log N})\to\infty$. The [critical-frame Ward calculation](../work/critical-frame-ward.md) now removes that logarithmic excess for cubic-time packet covariances: $|\lambda_N|/\sqrt N\to\infty$ suffices. Fixed $\lambda_N=\Lambda\sqrt N$ still retains a nontrivial gauge and temporal frame. The [exact spatial corrector Gram](../work/frame-corrector-spatial-gram.md) explains why point estimates cannot simply be summed: when $m/(1+\lambda^2)\to0$, its susceptibility is asymptotic to $m^2/[2(1+\lambda^2)]$, despite point variance of order $m/(1+\lambda^2)$.

At a fixed critical label, the [spatial twist itself has an explicit limit](../work/critical-spatial-twist.md): for $\lambda=\Lambda\sqrt N$, it is an invertible nonlinear Brownian SU(2) gauge, with input/output covariance factor $e^{-4|x|/(3\Lambda^2)}$. The new continuous Euler theorem now replaces its $B$ time $2\tau N/\Lambda$ by the profile shift $f(\cdot+4\tau/\Lambda)$, with error $O((\log N)^{-1/8})$ through the common $A$ time $\tau N^{3/2}$. The temporal Wilson line remains. The [Euler filter consequence](../work/chiral-euler-filter.md) also identifies the exact retained multiplier at filter width $\eta=\alpha/N$ and shows that source preservation is equivalent to $N\eta_N\to\infty$ for a fixed nonzero Schwartz packet; the previous logarithmic loss is removed.

The local scattering mechanism also has an [actual stopped-chain estimate](../work/stopped-chiral-current.md). Moving-cylinder errors are $O(\epsilon T^2)$ and the residence bound is $C(T^{-1}+\epsilon T)$ on the controlled strip. This gives summable positive first-encounter current averages over initial dyadic shells. An [exact stationary crossing measure](../work/current-crossing-intensity.md) gives upcrossing intensity $\kappa\pi R/[4(1+R^2)]$ at almost every current level $R$, for either time and every mixed direction, with the exterior entry bias retained. Finite high-current excursions have mean duration at most $4/(\kappa\pi R)$. Neither deterministic-time stationarity nor this first-moment law controls the state-dependent exit and reentry term of the full Abel integral.

The [incoming-flux estimate](../work/scattering-pulse-bound.md) uses the actual entry-angle bias to improve the stopped impulse's second moment from linear to logarithmic growth in the rescaled horizon. Slowly expanding exterior cutoffs give a [stationary decomposition of the full current](../work/stationary-current-pulse.md), $g=r+p$, with $r\in L^2$ and short entry pulses of finite diagonal impulse intensity. The [actual rapid-return theorem](../work/actual-pulse-return-bound.md) controls the remaining escape-weighted response through the open-chain spectral marker, directional tracking, and exact first-failure flux. Its polynomial-shell estimate first proved all inverse-logarithmic decay rates. The later [power-cutoff theorem](../work/power-current-decay.md) supplies a fixed positive exponent $\gamma_0$ with $\|Q_\eta^Bg\|_2\leq C\eta^{\gamma_0}$, as well as an absolute high-amplitude source tail. The same positive-power decay holds for Cesàro averages. The filtered current's spatial spectral density now has exponential integrability, but a bounded zero-momentum susceptibility and the cubic-scale profile remain open.

There is also an exact [continuous-field representation](../work/two-time-spin-field.md): at each lattice site, $2\kappa An_j=n_j\times(A^2+B^2)n_j$, the traveling-wave Landau–Lifshitz equation on the two-time plane. The spin and its two first derivatives reconstruct both spatial neighbors. Countable observations in an arbitrarily small joint-time window therefore generate the entire chain probability space, using only first $L^p$ derivatives. Two tangent combinations have an explicit independent complex-Cauchy conditional law. The second-order equation is a local differential identity; its singular quadratic terms cannot be averaged without further justification. This representation retains the original random solution and orientation data, but does not evaluate its statistical long-time limit.

The [invariant-spin calculation](../work/invariant-spin-projection.md) separates another remaining issue. If $r=\|Pn_0\|_2^2$ and $q=\|(S-I)Pn_0\|_2^2$ in vector normalization, spatial spectral domination gives $q\geq2r-(2/\pi)\sin(\pi r)$. Thus vanishing of the positive gradient-source zero-frequency resolvent is equivalent to eliminating the local invariant spin mass. Neither finite-ring conditioning on monodromy data nor commutation with Bernoulli carrier shifts proves that vanishing. The same note excludes two concrete shortcuts: if finite-range $C^2$ primitives have $A\phi+B\psi\in L^2$, that derivative must be zero; and every weighted bilocal Yangian trial retaining a fixed spin-gradient source has a nonvanishing residual detected by a bounded three-spin witness. Time-filtered and nonlinear quasilocal primitives remain possible.

The corresponding [matrix append kernel](../work/potapov-kernel-comparison.md) has an exact fractional-linear Weyl update and a singular matrix-beta-I $(1,1)$ innovation. The spectrum alone is not a Markov state: the residue directions affect the next spectral law. Even with these directions retained, appending an independent spin fails to intertwine periodic Ishimori time by an explicit boundary torque. Standard full-rank matrix Whittaker kernels therefore cannot be identified with this process without an additional construction.

The [boundary compensation analysis](../work/boundary-intertwining-obstruction.md) also rules out a full exact conditional-expectation intertwining with feedback from fresh boundary variables. Norm saturation forces the old deterministic chain to be an autonomous factor. Matching all three conditional unit-spin means pointwise has the same consequence by Jensen's equality case. Equality only of stationary two-point functions, non-isometric source kernels, and asymptotic bulk comparisons are not excluded.

A separate [axial kernel calculation](../work/axial-stochasticization.md) excludes replacing each deterministic vertex by fresh azimuthal averaging: the physical two-point function changes after two vertex applications, and that stochastic circuit freezes on the Hamiltonian time scale. The [full pair Koopman spectrum](../work/pair-koopman-spectrum.md) retains the omitted phase and gives exact source weights, but does not close the many-bond dynamics. These are restrictions on specific proposed reductions, not counterexamples to the XXX conjecture.

## What the first microscopic blocks show

The [third-weight calculation](../work/weight-resolvent-asymptotic.md) solves the momentum fiber through weight three as a half-line Jacobi problem. It gives explicit two-sided bounds for the full density resolvent. The truncated model has a zero-frequency atom of weight

\[
Z_3(k)=1-|k|+O(k^2),
\]

with a gap of at least \(|\sin(k/2)|\) to its nonzero spectrum. Its explicit dressed zero mode, however, leaks into the next sector with squared norm

\[
\|P_4\mathcal L v_k\|^2=\frac{|k|}{2}+O(k^2).
\]

The leakage is larger than the \(|k|^3\) scale that would suggest a \(|k|^{3/2}\) frequency. Its leading operator is spin-current acceleration crossed with a distant spin. The [next local return](../work/current-acceleration-return.md) constructs an explicit weight-five correction reducing that leading leakage by \(13/19\). A Yangian-derived annihilator also proves that a correction suppressing it to the smaller scale must have range at least of order \(|k|^{-1}\). Fixed-range completion cannot do this; nonlocal dressing is necessary.

A separate [fusion-path representation](../work/fusion-path-dynamics.md) connects the SU(2) static law to a coherent rank-one tensor channel. The [local defect vertex](../work/fusion-defect-resolvent.md) obeys an exact rational Yang–Baxter identity, but a single spin defect branches into a pair. Two thirds of the local spin source norm remains in adjacent total-spin sectors at large volume. Vacuum cancellation, a spatial Bessel law, and large spin therefore do not close the finite-momentum temporal contraction.

The [permutation-loop representation](../work/permutation-loop-source.md) keeps both quantum histories and the spin's marked cycle. Replacing it by the positive tagged-permutation probability discards a nonzero interference term already in a five-site chain: its central autocorrelation differs at order $t^{12}$ by $1/353894400$. A saved [exact integer-arithmetic recurrence](../work/permutation-source-coefficient.py) reproduces that coefficient. This rejects the proposed positive replacement, not positivity of the actual spatial correlation. In a separate [thermal-transfer calculation](../work/thermal-transfer-endpoint.md), the static infinite-temperature transfer becomes rank one while its spectral-projector norm grows exponentially with the Trotter number. The local spin source also breaks a vacuum paired-charge identity. A regulated mixed-time resummation must retain these source terms before taking the endpoint limit.

A [controlled thermal regulator](../work/thermal-state-transfer.md) now specifies a sufficient window for such a resummation. Gibbs and tracial spin correlations agree in the required weak spatial topology when $\beta(t)^2t\to0$, or in the scaled averaged resolvent when $\beta_\varepsilon=o(\varepsilon^{3/4})$. The proof retains the noncommuting boundary correction in a local Gibbs-density estimate and uses real-time locality. It does not supply a thermal form-factor asymptotic uniform in that window, nor permit substituting the singular endpoint term by term.

The [energy-current bias identity](../work/boost-identity.md) also fixes the correlation first-moment response to \(t/4\) after susceptibility normalization. It is a separate exact constraint, not a profile identification.

## The complete linear giant surrogate has a different profile

At a weak nonzero homogeneous field, the [giant-string measure](../work/giant-string-measure.md) gives an explicit susceptibility density \(W\) of mass \(1/4\). Its normalized free-streaming velocity law satisfies

\[
P(|v|>R)\sim\frac4{9R^2},
\qquad
1-\widehat P(k)\sim\frac49k^2\log\frac1{|k|}.
\]

The [full diffusion calculation](../work/giant-diffusion.md) retains diagonal and off-diagonal mode coupling, with a screened continuum scattering kernel and a nonnegative pair form. The [spin-channel analysis](../work/spin-diffusion-resolvent.md) proves the global diagonal form bound \(M_D=\int Wd<\infty\), constructs a specified minimal contraction semigroup, and derives

\[
\boxed{|F_{\mathrm{lin}}(k,T)-\widehat P(kT)|
\leq4M_Dk^2T.}
\]

Thus diffusion does not remove the logarithmic Fourier singularity at fixed \(T>0\). The surrogate's subsequent long-time profile is ballistic \(P\); its \(T^{2/3}\)-scaled distribution tends to zero. This excludes the complete frozen-background **linear** giant theory as a source of the required KPZ profile, not merely a diagonal diffusion approximation.

This result is not a microscopic counterexample. The [zero-field boundary calculation](../work/zero-field-boundary.md) separates the observation parameter \(\varepsilon\) from the actual field \(\gamma\varepsilon\). Its spin weight obeys

\[
W_\gamma(\xi,y)=\gamma^2W(\gamma\xi,\gamma y),
\qquad
\int W_\gamma=\frac14,
\qquad
\int_KW_\gamma\longrightarrow0
\]

on every fixed compact giant-label set as \(\gamma\downarrow0\). The physical Gaussian spin variance remains finite. Setting the field to zero inside the finite-label formula loses the spin mode; susceptibility resides in a singular boundary or collective orientation sector. No theorem identifies the original zero-field quantum correlation with the excluded finite-field linear surrogate.

## A controlled field-to-zero comparison

There is now a microscopic way to specify a sufficient regulator window. The [weak-field transfer bound](../work/weak-field-transfer.md) proves that connected spin correlations in \(e^{2h(t)M}\) and in the product trace agree against every Schwartz test on the \(t^{2/3}\) spatial scale if

\[
h(t)^2t\longrightarrow0.
\]

The argument combines spin-flip symmetry, an exact even-state density norm, uniform fourth moments of normalized spin packets, and locality. Equivalently, at \(k=\varepsilon p,\ z_{\rm micro}=\varepsilon^{3/2}z\), a field \(h_\varepsilon=o(\varepsilon^{3/4})\) can be removed from the averaged resolvent.

This transfers a finite-field result only if that result is proved uniformly in the specified window. The conventional \(h\asymp t^{-1/3}\) prescription is outside the comparison established here. Improving the window requires additional dynamical estimates.

An [exact field-response hierarchy](../work/field-response-hierarchy.md) specifies those missing estimates. After dividing out the static susceptibility, the quadratic magnetic response is a particular four-point function coupling a one-spin source to a vector three-spin cloud. SU(2) removes every tensor rank except one, and conservation removes its collective component and total spatial mass. The resulting state-comparison bound still scales as $h^2N$ on $N$ sites. An improved field window therefore needs dynamical bounds on this transfer and its higher-order remainder; symmetry alone does not provide it.

There is a complementary [microscopic finite-field bound](../work/field-drude-bound.md). The quantitative charge tails allow the biased-state Gram and current contact to be compared uniformly with their tracial values. A growing sparse family in the thermodynamic-first Mazur inequality gives

\[
\mathscr D(h)\geq ch^2\log(1/|h|),
\]

where $\mathscr D(h)$ is the current spectral atom without a temperature prefactor. Its positive contribution to the second moment gives $M_{2,h}(t)\geq4\mathscr D(h)t^2$ at every time. Hence $h(t)=b t^{-1/3}$ with fixed $b\ne0$ forces $M_{2,h(t)}(t)/t^{4/3}\geq c_b\log t$. This rules out uniform second-moment control in that critical field window, agreeing with the giant-velocity tail obstruction. It does not disprove Schwartz-test convergence or the original zero-field statement, and it does not determine $\mathscr D(0)$.

## Nonlinear information and the missing collective law

The [nonthermal boost](../work/nonthermal-boost.md) is controlled within TBA for small bounded perturbations on compact giant shells: an energy-current bias shifts all rescaled velocities by the same amount while preserving leading occupations and scattering. This constrains the velocity functional, but the drift is a fast-background datum. The explicit family

\[
j_m=m(\phi+b),\qquad
j_\phi=\frac{m^2+\lambda\phi^2}{2}+b\phi
\]

has common-frame covariance for every \(\lambda\). Hence the boost does not select the slow self-coupling without an additional identification and closure.

The [current-Hessian calculation](../work/giant-vertex.md) supplies nonlinear data rather than an assumed coupling:

\[
\mathcal V_m(a,b)=
\mathcal T(a,b)\sqrt{N(a)N(b)}
[V(a)-V(b)]
\left[\frac{q(a)}{r(a)}-\frac{q(b)}{r(b)}\right].
\]

It vanishes on equal-velocity pairs. Its square divided by relative speed gives the full finite Onsager pair integral. The instantaneous vertex and its natural spin/current projection, however, have logarithmically divergent norms at the small-string edge. The projected mixed coefficient depends on the cutoff. This is a concrete nonlinear resummation problem; it does not prove a logarithmic time correction in the quantum chain.

The [boundary dynamics calculation](../work/spin-boundary-dynamics.md) retains a finite-string conserved moment and derives its complete material-pressure force and residual memory. The force has a nonzero functional curl, so it is not generically a closed scalar pressure. At zero field the scalar boundary regulator has susceptibility \(1/12\), rather than the physical component's \(1/4\), and its velocity tangent is singular. These are quantitative indications of the missing orientation and residual-sector dynamics. Time smoothing controls the tangent at a fixed positive field ratio, but not uniformly in the zero-field boundary limit.

The invariant fluctuation law must also be constructed. On cells \(L=\ell h^{-2}\), the [exact spin calculation](../work/critical-cell-fluctuation.md) gives

\[
h(M_L-L\tanh h/2)\Longrightarrow{\cal N}(0,\ell/4).
\]

A fixed giant-label bin contains only order-one particles on that cell. Independent counts with frozen dressed charges match the variance but have a nonzero fourth cumulant. The [full SU(2) cell law](../work/giant-static-law.md) provides an exact collective completion for the physical radius and magnetization, including magnetic descendants of order \(h^{-1}\). The Yang–Yang entropy and magnetic-tilt dilation show how available-state density and dressed charge must vary together. They do not yet give a joint spatial giant-label measure or its nonlinear spin functional.

The local energy-current density is not a ready replacement for that missing slow variable. Its [exact current Hessian](../work/local-current-hessian.md) couples to energy and further conserved charges. Likewise, the [two-field](../work/hydrodynamic-route.md) and [matrix Burgers](../work/matrix-route.md) models remain conditional descriptions; neither their symmetries nor known neighboring stochastic models establish the required microscopic profile.

## Current assessment and continuation

The adopted current-spectrum results strengthen microscopic transport and identify sharp limitations of positive schedules and finite linear classical gauges. Actual spatial Fejér control reaches a logarithmic bound; the resumed work also closes the pulse return-memory estimate and proves continuous chiral Euler transport. Quantum source reconstruction has a polynomial large-prefix regime and a compatible regularized-current comparison. The fixed-flux target has a positive half-filled determinant representation with all regulator errors specified. The critical fundamental comparison, local invariant spin mass, spatially summed regularized-current bound, and exact limiting shape remain separate unresolved issues.

Two directions remain concrete:

1. Compare the physical fundamental-spin resolvent with a calibrated giant charge, or evaluate the direct source. The new strong Abel-current comparison controls regularized quantum/classical sources on the polynomial prefix diagonal, but not their propagation at time $N^{3/2}$. The alternative fixed-flux route still asks for the asymptotic of a positive typical-spin pair sum of explicit determinant sources in the hydrodynamic window. The latest focused pass found no order-one estimate there.
2. Control the classical joint space/time response beyond point-current smoothing. Remove the logarithm from the retained-current spatial covariance, obtain a useful susceptibility bound for the now square-integrable perpendicular current, or evaluate the area–spin correlations in the critical-frame Ward identity. The continuous chiral translation and its sharp filter window are now proved. The temporal Wilson line and the selected Ishimori dynamics still carry the unevaluated cubic-scale profile.

Any candidate result must be compared with the exact averaged-resolvent target, including its momentum dependence and one time-independent scale. An alternative profile becomes a counterexample only after it is established for the actual zero-field Hamiltonian covariance.

The earlier focused primary-source assessment remains a bounded literature assessment. The targeted searches supporting the present local-flow and fixed-flux tools do not constitute a new exhaustive open-status audit. The microscopic long-time asymptotic remains unproved. Owner resumed the goal after the earlier quota pause recorded below.

## Quota-limited continuation

Owner requested a pause after the weekly quota reached about 1%. The live quota read returned 100% used, so that natural batch was closed and committed as `c26ef87`. Owner subsequently resumed the goal. This section records the earlier stopping point; the resumed result below supersedes its then-open current-iteration and return-memory gaps.

Two new static source theorems improve the earlier reconstruction window: [fixed-order comparison](../work/fixed-order-spatial-comparison.md) gives $N^{13}=o(\log a)$, while [polynomial large-prefix reconstruction](../work/polynomial-prefix-reconstruction.md) gives $N/a^{26}\to\infty$. The latter overlaps the late-current size condition on the static side. The growing-time comparison remains unproved there. The [typical spin-edge calculation](../work/periodic-spin-edge-source.md) resums descendants and gives a positive order-$L^{-1/2}$ compact-window contribution, but does not evaluate the order-one hydrodynamic sum. Small spectral families and ground-state excitation truncations are now excluded quantitatively in [the determinant source](../work/fixed-flux-form-factor.md).

The classical branch retains an [exact radial current Gram](../work/radial-current-gram.md), [large-radius local-current contraction](../work/large-radius-bond-current.md), and [dilation master identity](../work/dilation-master-flow.md). Growing corrector iterations remain uncontrolled. The [adjacent-gap transfer](../work/adjacent-gap-transfer.md) preserves the longitudinal momentum sign and common phase in the local crossover; the [defect spectral invariant](../work/defect-spectral-invariant.md) supplies an exactly conserved correction on a fixed ring with an isolated simple zero. Neither gives uniform many-transfer control. The [crossover flux calculation](../work/crossover-flux-law.md) supplies the actual stationary measure and compact-pulse energy bound. The [return-roof analysis](../work/pulse-return-roof.md) supplies a positive inverse-roof bound and a polynomial-horizon conditional closure; its actual rapid-return flux hypothesis is not proved. Finite flux, individual impulse variance, and bulk $L^p$ decay alone are insufficient.

The [local Potapov clock](../work/local-potapov-clock.md) supplies a Brownian spectral field and a coherent marked clock law. The [spectral-window source](../work/spectral-window-source.md) evaluates its covariance kernel: critical-width averaging retains positive reconstruction error, while wider rescaled windows reduce the error at inverse-width order in the stated iterated limit. Fixed-time coupling still contains the temporal Wilson line. None of these spectral results identifies the long-time profile. The final [handoff](../HANDOFF.md) records completed companion notes, unresolved claims, and the stopping state. Every subagent has completed or been interrupted. All new derivations await independent review.

## Resumed result

The [continuous chiral Euler theorem](../work/chiral-euler-iteration.md) now proves, in unit clocks,

\[
\sup_{|t|\leq T,\ s\in\mathbb R}
\|G_B(Nt)G_A(s)Z_N(f)-G_A(s)Z_N(f(\cdot+2t))\|_2
\leq C_{f,T}[\log(e+N)]^{-1/8}.
\]

Its [full-tail current contraction](../work/iterated-current-contraction.md) uses the exact algebra of the transported source, a quadratic radius recursion, and an actual finite-momentum packet estimate. The [filter consequence](../work/chiral-euler-filter.md) gives the multiplier $\alpha/(\alpha-2ip)$ at width $\alpha/N$ and the sharp source-preserving condition $N\eta_N\to\infty$. The [Ward identity](../work/critical-frame-ward.md) identifies a bounded quadratic area source for the retained frame response; its area–spin matrix elements are not evaluated.

The [actual pulse-return theorem](../work/actual-pulse-return-bound.md) closes a separate dynamical problem:

\[
\nu_n(\tau_n<2^{-n}n^A)\leq C2^{-n}n^{-q},
\qquad
\|\eta(\eta-B)^{-1}g_j\|_2
\leq C_s[\log(e/\eta)]^{-s}
\]

for every fixed $A,q,s>0$ in their stated ranges. The proof combines [uniform root isolation](../work/quantitative-defect-root.md), the [actual open-window marker](../work/buffered-defect-marker.md), [directional tracking](../work/uniform-defect-tracking.md), [original-entry exclusions](../work/pulse-entry-tracking-flux.md), and [remote failure flux](../work/defect-buffer-flux.md). The [initial crossover flux](../work/initial-crossover-flux.md) is a complementary entry estimate. The source cutoff, horizon, window length, and later fine margins are chosen in a noncircular order. This result controls ordinary point-current averages, including Cesàro averages, but does not establish a spatial susceptibility bound.

[Quantitative spectral-frame reconstruction](../work/quantitative-spectral-frame.md) now gives an operator bound $C(\log L/L)^{1/8}$ for every normalized deterministic ring packet, with no packet-support restriction. Covariance and bounded temporal spectral-test errors are uniform over all Fourier modes and all same-ring times. [Shrinking-window transport](../work/shrinking-window-transport.md) retains the common Wilson line on growing space-time boxes. This removes a source-replacement error at KPZ observation scales; it does not compute the spectral measures or supply growing-time thermodynamic convergence.

The [packet-generator cutoff theorem](../work/packet-generator-cutoff.md) shows why instantaneous stationary generator matching fails on the large-prefix diagonal: its normalized quantum Gaussian variance is at most $1/13$ of the classical value. The [Abel regularization](../work/abel-packet-regularization.md) removes that ultraviolet part with a vanishing positive critical-response error and a growing temporal derivative domain. A separate [strong Abel-current comparison](../work/abel-current-source-comparison.md) places both models in the product-harmonic Hilbert space and proves regularized-source matching uniformly in packet width. A slow filter diagonal is compatible with $N=a^{27}$. Neither result propagates that common source through the target time $N^{3/2}$.

The original conjecture is still unresolved. The continuation produced the later batches below; these analytic derivations await independent review.

## Power and spatial continuation

The [cutoff-uniform pulse calculation](../work/power-cutoff-pulse.md) and [power-window tracking](../work/power-window-defect-tracking.md) upgrade the preceding return estimate without substituting new scales into a nonuniform theorem. For a sufficiently small fixed $a>0$ they prove

\[
\nu_n(\tau_n<\epsilon_n^{1-a})\leq C\epsilon_n^{1+3a/2},
\qquad \epsilon_n=2^{-n}.
\]

The [power-current theorem](../work/power-current-decay.md) consequently gives fixed $\theta,\gamma_0>0$ such that

\[
\sup_{0<\eta\leq1}
\|Q_\eta^B(|g_j|\mathbf1_{\{|g_j|>R\}})\|_2\leq CR^{-\theta},
\qquad
\|Q_\eta^Bg_j\|_2\leq C\eta^{\gamma_0}.
\]

One permitted choice is $\theta=a/8192$ and $\gamma_0=3\theta/[52(1+4\theta)]$. These are sufficient positive exponents, not proposed transport exponents. The absolute estimate also yields uniform $L^{2+\delta}$ bounds for $Q_\eta^B|g_j|$ when $\delta<2\theta$, and controls bounded matrix coefficients inside the time integral.

The [spatial-spectrum theorem](../work/filtered-current-spatial-spectrum.md) combines that absolute source tail with the flat spatial spectrum of a radially truncated bond current. The actual density $\rho_\eta(k)$ obeys $\sup_{\eta\leq1}\int e^{c\rho_\eta(k)}dk<\infty$ and $\|\rho_\eta\|_q\leq Cq\eta^{2\gamma_0/(2q-1)}$. Its normalized current-packet variance is at most $C\min\{N\eta^{2\gamma_0},\log(e+N)\}$. A [complete repeated-carrier localization](../work/repeated-carrier-locality.md) independently gives an algebraic conditional-block approximation of this current. Its exponent remains below $1/2$, so direct spatial-tail summation does not establish finite susceptibility. The [temporal carrier estimate](../work/filtered-current-carrier-freezing.md) controls freezing the actual large-radius rotation inside the same Abel integral; it does not replace the remaining spatial response by an independent carrier.

The [horizontal corrector theorem](../work/ishimori-euler-freeze.md) now proves

\[
\sup_{|t|\leq T,\ s\in\mathbb R}
\|G_A(Nt)G_B(s)Z_N(f)-G_B(s)Z_N(f)\|_2
\leq C_{f,T}[\log(e+N)]^{-1/8}.
\]

Together with the chiral theorem, this identifies the selected joint Euler spin law. It does not identify the longer $N^{3/2}$ Ishimori time scale. On chiral Euler time, the [actual critical Wilson rotation](../work/chiral-brownian-frame.md) converges to Brownian spatial holonomy driven by the same initial spin field. The [frame–spin covariance](../work/chiral-frame-spin-spectrum.md) includes an evaluated cross-anchor term. For profiles supported on one side of the anchor, its positive temporal spectrum is the velocity-two translation spectrum convolved with a Lorentzian of width $8\gamma^2$. Flatness also transports the $A$-frame cut under chiral time uniformly in every common $A$ horizon. The critical $A$-frame law remains unevaluated.

There is a new [finite-spin relative-source estimate](../work/quantum-relative-source.md) and [complete quantum contraction](../work/quantum-current-contraction.md). For the specified transported fixed-carrier residual, the overlap-grouped error is $C_bL/c$ with controlled word localization and the entire remote multiplicity channel retained. This is a useful quantum counterpart of the classical contraction. Its source and varying-probe iteration differ from the actual difference current under repeated fixed-probe evolution, so the selected Poisson response is still not bounded by this result.

The next unresolved estimates are spatial concentration at zero momentum, retained critical-time source propagation, and the $A$-frame/area response. None of the new classical or finite-spin results proves or disproves the specified XXX scaling function.

## Quantum source continuation

The [rooted quadrupole calculation](../work/quadrupole-prefix-reconstruction.md) first reduces the sufficient reconstruction power from $26$ to $4$. The [reversed-source theorem](../work/reversed-quadrupole-source.md) further improves the physical-to-cut window to

\[
\boxed{a\to\infty,\qquad N/[a^2\log^2(e+aN)]\to\infty.}
\]

The normalized source is a bounded physical spin contracted with a normalized carrier quadrupole. Its translates are orthogonal, and one finite physical channel propagates its approximate eigenvector uniformly through all equal-probe rows. The sharper reversed detector retains its five-dimensional quadrupole subspace under the complete train. Both estimates include the forward composite source, full remote tail and finite-padding correction. Writing $R=N/[a^2\log^2(e+aN)]$, the actual Euler-source error is at most $C(R^{-1/10}+N^{-1})$.

In particular $a=\sqrt N/(\log N)^q$ is admissible for every fixed $q>1$. Then $\log a/\log N\to1/2$, so the earlier normalized generator central-limit laws have the same variance: that particular cutoff discrepancy no longer obstructs this diagonal. This is still a source theorem, uniform under a common physical evolution, rather than a comparison of two different Hamiltonian evolutions. It does not prove the proposed second-order semiclassical propagation estimate or the fundamental scalar comparison.

The [retained-carrier channel](../work/retained-carrier-channel.md) supplies a different positive quantum result. For the actual difference current $j_{D_a}$ and a probe $c\geq Ca^2$,

\[
|\langle j_{D_a},\theta_c^rj_{D_a}\rangle_2|
\leq2^{-r}\|j_{D_a}\|_2^2,
\qquad
\left\|\frac1n\sum_{r<n}\theta_c^rj_{D_a}\right\|_2^2
\leq C/n.
\]

The positive point-Poisson response is uniformly bounded, including after a unit spectral phase. The exact repeated-interaction channel retains the source's dependence on the carriers and all rank-one multiplicities; the rapidity derivative is taken only after a uniform finite-difference estimate. These are ordinary point tracial norms. A spatial sum, or the momentum-dependent phase of a comoving probe, cannot be inserted into them without an additional estimate.

The [area–spin contact](../work/area-spin-contact.md) evaluates the cubic weak coupling as $2\sqrt3\int f g'$, identifies the anchor dipole, and constructs a translation-covariant bilocal replacement. The [filtered area theorem](../work/filtered-bilocal-area.md) puts that source in the actual $A$ and $B$ graph domains and gives $\sup_{\eta\leq1}\|AQ_\eta^B\mathcal Y_N\|_2\leq CN^{-1}\sqrt{\log N}$. Its singular residual is included through three-site orthogonality and the absolute current tail. The force remains above the cubic scale, and filtering is not asserted to preserve the weak derivative contact. Qualitative Euler freezing of this area already follows from the spin Euler theorem; the additional result is its quantitative graph estimate.

A distinct [Gaussian current-algebra exploration](../work/gaussian-current-algebra.md) identifies the adjacent-chaos action of the Brownian gauge and tests a homogeneous quadratic half-wave candidate. An explicit nonzero cubic Fourier coefficient violates the required commutator in the corresponding differentiable candidate class. Anchoring and linear Wick contractions do not remove it. This excludes that proposed regular quadratic closure, not the microscopic conjecture, a general current-algebra representation, or singular weak limiting dynamics.

## Latest quota-limited batch

Before the 2026-11-15 resumption, Owner renewed the request to work until about 1% weekly quota remained, then save the natural batch and pause. Live reads moved from 6% to 2% to 0%; new derivation stopped at the final read and that batch was saved for the requested pause, with the original conjecture unresolved and all new results awaiting independent review.

The [linear-bath theorem](../work/linear-bath-current-average.md) strengthens the actual difference-current point estimate to $c\geq2a$:

\[
\left\|\frac1n\sum_{r<n}\theta_c^rj_{D_a}\right\|_2^2
\leq\frac Cn\left[1+\frac{\log^2(en)}{a^2}\right].
\]

It uses the exact scalar carrier eigenvalue and a finite-spin Hilbert-holomorphic rapidity strip. The logarithmic loss stays explicit; a method countermodel shows why the supplied diagonal contraction and analyticity alone cannot remove it. The full retained-channel theorem at $c\geq Ca^2$ remains valid. Neither is a spatial/comoving response bound.

The [exact bond expansion](../work/second-order-bond-liouvillian.md), supported by [two-spin spectral localization](../work/two-spin-spectral-localization.md), proves that the first calibrated semiclassical commutator error is second order. For a regular source supported on $u\geq2\delta$, its actual-generator error is at most $Ca^{-2}\delta^{-14}\|f\|_{H^4}$. The explicit second-order correction cancels on bare spin coordinates in the regular interior after clock calibration. This is not an uncut current approximation. The [rank-one bond normal form](../work/rank-one-bond-normal-form.md) constructs a local third-order conjugating operator. The [periodic full-pair extension](../work/periodic-bond-normal-form.md) retains every pair multiplicity and identifies a commuting resonant correction. The nonzero adjacent-bond remainder is still uncontrolled; no global propagating normal form is obtained.

The classical passage branch evaluates the [complete vector impulse](../work/full-passage-current-impulse.md), including its phase, and proves a gap-uniform absolute bound. The [actual phase cocycle](../work/full-passage-phase-cocycle.md) has a rank-one transfer contraction at most $1/2$; its martingale decomposition controls finite-memory, weighted passage sums without a renewed-phase assumption. The [actual passage theorem](../work/actual-passage-current-bound.md) transfers that estimate to a controlled train with the original sharp shell and geometry cutoff.

The [short-window response inequality](../work/short-window-spatial-response.md) and [initial root-field calculation](../work/initial-defect-root-field.md) provide exact positive transfer, static root probabilities, and an ideal cross-root bound. They do not finish the full stationary spatial estimate. The [local seam gauge](../work/passage-seam-gauge.md) identifies the precise obstruction to one proposed repair: differentiating its finite exterior dependence creates a fresh singular boundary current. Its stopped interior error cannot be promoted to an unconditional finite-range $L^2$ error. Actual boundary response, complete volume-weighted diagonal/source coverage, and endcap control remain open. The earlier positive-power point-current theorem is unaffected.

That batch's final agent audit found no running subagent, and its requested goal pause followed synchronization. Owner has since resumed the research; the current result and continuation target are indexed in [the handoff](../HANDOFF.md).
