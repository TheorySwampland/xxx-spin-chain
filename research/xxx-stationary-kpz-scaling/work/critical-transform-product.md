# A controlled transform product at the critical time scale

Date: 2026-10-29. Status: analytic commuting-flow approximation and matching obstruction, not independently reviewed. No numerical computation was performed.

The physical XXX evolution on the proposed $x\sim\delta^{-2}$, $t\sim\delta^{-3}$ scale can be approximated in tracial $L^2$ by a growing product of exact boundary-spin transformations. A symmetric fundamental-carrier step has error $O(th^2\delta^2)$ on coarse spin packets. Choosing its rapidity step $h=\delta$ therefore gives an $O(\delta)$ critical-time error with $O(\delta^{-4})$ steps.

This is a controlled microscopic product representation. It does not yet connect that product to the Brownian transformation at fixed positive giant labels. The product uses the fundamental label $\xi=\delta$, and its number of factors diverges. Two exact generator obstructions show why replacing this boundary regime by a bounded positive-label path is invalid.

## Commuting fundamental flow

Write

\[
X(u)=X_{1/2}(u),\qquad \delta_Q=i[Q,\cdot],
\qquad \delta_H=i[H,\cdot].
\]

The exact [boundary transformation](boundary-spin-transform.md) satisfies

\[
\partial_u\theta_{1/2,u}
=-\delta_{X(u)}\theta_{1/2,u},
\qquad X(0)=2H,
\qquad \theta_{1/2,0}=\tau_1.
\tag{1}
\]

All these transformations and their charge flows commute. For real $h$ define the symmetric step

\[
\boxed{
T_h=\theta_{1/2,-h/2}\theta_{1/2,h/2}^{-1}.
}
\tag{2}
\]

The lattice shifts cancel at $h=0$, so $T_0=I$. Differentiating (2) gives

\[
\boxed{
\partial_hT_h
=\frac12\left[\delta_{X(-h/2)}+\delta_{X(h/2)}\right]T_h.
}
\tag{3}
\]

Thus its physical-time tangent is $2\delta_H$. The symmetric spectral interval removes the first odd rapidity correction. Because the flows commute, there are no Baker–Campbell–Hausdorff commutator errors.

## Uniform short-range remainder

The required near-zero interaction estimates are explicit. At fundamental auxiliary size $a=1$, the density matrix product has spin-one internal matrices

\[
\mathbb X^0(u)=\frac{u^2}{1+u^2}I,
\qquad
\mathbb X^\alpha(u)=\frac{\pm iu}{1+u^2}J^\alpha,
\qquad
b(u)=\frac1{2(1+u^2)^2}.
\]

The sign depends on the fixed auxiliary orientation and is irrelevant for these bounds. On the complex disk $|u|\leq1/8$,

\[
\sum_{\alpha=0,x,y,z}\|\mathbb X^\alpha(u)\|
\leq\frac{25}{63}<1.
\]

Summing the endpoint matrix elements gives the operator-norm density estimate

\[
\|q_r(u)\|_{\rm op}\leq5(25/63)^{r-2}.
\]

Cauchy's estimate on a radius-$1/16$ disk then yields, for real $|u|\leq1/16$,

\[
\boxed{\|q_r''(u)\|_{\rm op}\leq2560(25/63)^{r-2}.}
\tag{4}
\]

Consequently the symmetric interaction remainder

\[
D(v)=\frac12[X(-v/2)+X(v/2)]-2H
\tag{5}
\]

satisfies, for every fixed nonnegative integer $p$,

\[
\boxed{
\sum_{r\geq2}r^p\|D_r(v)\|_{\rm op}
\leq C_pv^2,
\qquad |v|\leq1/8.
}
\tag{6}
\]

For example the pointwise Taylor estimate in (4) gives
$\|D_r(v)\|\leq320v^2(25/63)^{r-2}$.

Every range term is SU(2) scalar. The spin continuity current $J_{D(v)}$ may therefore be constructed by summing the commutators of interactions crossing one fixed bond with the spin on one side of that bond. A range-$r$ term contributes at most a polynomial factor in $r$: at most $r-1$ translates cross the bond, and the partial spin sum has norm at most $r/2$. Equation (6) proves

\[
\boxed{
\|J_{D(v)}\|_{\rm op}
+\sup_k\|J_{D(v)}(k)\|_k
\leq Cv^2.
}
\tag{7}
\]

The fiber bound follows from the same absolutely summable range series with the additional square-root support factor. Thus the remainder is controlled in the current norm relevant for a slowly varying spin packet, not only in a local interaction norm.

## Coarse spin packet

For a Schwartz function $\varphi$, let

\[
A_\delta[\varphi]
=\delta\sum_x\varphi(\delta^2x)\sigma_x^z.
\tag{8}
\]

Its tracial norm tends to $\|\varphi\|_2$. The continuity equation for $D(v)$ gives

\[
\delta_{D(v)}A_\delta
=2\delta\sum_x
[\varphi(\delta^2(x+1))-\varphi(\delta^2x)]J_{D(v),x},
\]

up to the fixed current-orientation convention. Cauchy–Schwarz on each sampling cell gives

\[
\sum_x|\varphi(\delta^2(x+1))-\varphi(\delta^2x)|^2
\leq\delta^2\|\varphi'\|_2^2.
\]

Together with (7), this proves the uniform microscopic bound

\[
\boxed{
\|\delta_{D(v)}A_\delta[\varphi]\|_2
\leq Cv^2\delta^2\|\varphi'\|_2.
}
\tag{9}
\]

The factor $\delta^2$ is the conservation-law cancellation lost in a naive extensive operator-norm estimate.

## Critical-time product estimate

Remove the leading physical flow by defining $E_h=\alpha_{-2h}T_h$. Equations (3) and (5) give

\[
\partial_hE_h=\delta_{D(h)}E_h.
\]

All the generators and transformations commute. Their tracial actions are unitary, so integration and (9) give

\[
\|(T_h-\alpha_{2h})A_\delta[\varphi]\|_2
\leq C|h|^3\delta^2\|\varphi'\|_2.
\]

Telescoping $m$ identical commuting unitary steps does not amplify this error exponentially in physical time. Instead,

\[
\boxed{
\|(T_h^m-\alpha_{2mh})A_\delta[\varphi]\|_2
\leq C|2mh|h^2\delta^2\|\varphi'\|_2.
}
\tag{10}
\]

At $t=\tau\delta^{-3}$, the error is bounded by $C|\tau|h^2/\delta$. If $h=h_\delta=o(\delta^{1/2})$, it vanishes uniformly for $\tau$ in compact intervals. Rounding the step count changes physical time by at most $2|h|$; the additional packet error is $O(|h|\delta^2)$ by the original spin continuity equation.

For the concrete choice $h_\delta=\delta$,

\[
\boxed{
m_\delta(\tau)\asymp\frac{|\tau|}{2\delta^4},
\qquad
\sup_{|\tau|\leq T}
\|T_\delta^{m_\delta(\tau)}A_\delta
-\alpha_{\tau\delta^{-3}}A_\delta\|_2
\leq C_{T,\varphi}\delta+o(\delta).
}
\tag{11}
\]

Negative times use inverse steps. By Cauchy–Schwarz, the same error controls every coarse two-point covariance with a bounded-norm test packet. Thus (11) is a controlled replacement in the topology used to study the requested two-point limit.

## Giant-carrier tests under the same product

There is a corresponding estimate for the exact carrier observables. For every scalar conserved charge $Q$ in this fundamental near-zero family, its spin current $J_Q$ and the exchange identity imply the generalized height law

\[
\boxed{
\delta_QB_{a,\lambda;x}
=J_{Q,x-1}-\theta_{a,\lambda}(J_{Q,x-1}).
}
\tag{12}
\]

To derive it, apply $\delta_Q$ to
$\theta_{a,\lambda}(S_x)-S_x=B_{x+1}-B_x$.
The transformations commute with the $Q$ flow, so the difference of the two continuity equations makes the discrepancy in (12) spatially constant. Its zero mean and shift ergodicity make it zero. The exponentially operator-local fundamental interaction and the exponentially HS-local fixed-auxiliary carrier place all terms in the relevant generator domain.

For $Q=D(v)$, (7), (12), and trace isometry give

\[
\|\delta_{D(v)}(B_x/a)\|_2\leq Cv^2/a.
\]

Thus a point carrier has product error

\[
\boxed{
\|(T_h^m-\alpha_t)(B_x/a)\|_2
\leq C|t|h^2/a,
\qquad t=2mh.
}
\tag{13}
\]

If $\delta a\to\xi>0$ and $t=\tau\delta^{-3}$, pointwise carrier matching requires $h=o(\delta)$ under this bound.

For a spatially smeared carrier, use the Riemann normalization

\[
N_\delta[g]=\frac{\delta^2}{a}
\sum_xg(\delta^2x)B_{a,\lambda;x}^z.
\]

The fiber version of (12) bounds its remainder derivative by $Cv^2\delta\|g\|_2/a$. Consequently

\[
\boxed{
\|(T_h^m-\alpha_t)N_\delta[g]\|_2
\leq C_g|t|h^2\delta/a.
}
\tag{14}
\]

For fixed positive $\xi=\lim\delta a$, this has the same $h^2/\delta$ critical condition as the physical spin packet, with an additional factor $\xi^{-1}$. This comparison is uniform in physical time; it does not assume a limiting time equation for the carrier.

## Higher-order cancellation

Exact commutativity also permits higher-order real-parameter products. For any fixed integer $r\geq1$, choose integer weights $w_j$, $1\leq j\leq r$, with

\[
\sum_{j=1}^rw_jj^{2\ell+1}=0
\quad(1\leq\ell<r),
\qquad \sum_{j=1}^rw_jj\ne0.
\]

Such weights follow from finite Vandermonde interpolation after clearing denominators. Define

\[
P_h=\prod_{j=1}^rT_{jh}^{w_j},
\qquad c_r=2\sum_jw_jj.
\tag{15}
\]

Negative weights mean inverse automorphisms. The even fundamental Taylor expansion and the moment cancellations make one step's effective interaction differ from $c_rhH$ by $O(h^{2r+1})$ in every weighted range norm. For example,

\[
P_h=T_h^8T_{2h}^{-1},\qquad c_2=12,
\]

cancels the cubic charge correction. Repeating the packet argument gives

\[
\boxed{
\|(P_h^m-\alpha_t)A_\delta[\varphi]\|_2
\leq C_r|t|h^{2r}\delta^2\|\varphi'\|_2,
\qquad t=c_rmh.
}
\tag{16}
\]

For any fixed order $r$, critical packet matching therefore requires only $h=o(\delta^{1/(2r)})$. Point carrier tests require $h=o(\delta^{1/r})$ at fixed positive giant size. Constants depend on the fixed order; no estimate uniform as $r\to\infty$ is asserted.

## Why the fixed-positive-label Brownian limit cannot yet be inserted

Every factor in (2) or (15) has auxiliary size $a=1$. In giant coordinates its label is

\[
\xi=\delta,
\qquad y=\delta\lambda=O(\delta h).
\tag{17}
\]

This lies on the finite-spin boundary of the label plane, not in a compact subset of $\xi>0$. Its normalized carrier commutator remains of order one: $1/a=1$. The established Brownian orientation/noise transformation requires $a\to\infty$ and controls fixed finite label families. It therefore covers neither the label regime (17) nor the growing number of factors in (11).

This is not repaired merely by collecting many fundamental carriers into one large spin. Their exact cut algebra is the full tensor product of the auxiliary factors with product trace. For $M$ spin-$1/2$ factors, the maximal-spin $M/2$ sector has normalized trace weight $(M+1)/2^M$. Replacing that full algebra by one fused maximal-spin carrier discards almost all the auxiliary trace. A controlled decomposition retaining the other sectors would be required.

The composite-channel inverse bounds proved elsewhere do control particular spatial tails for a growing carrier family. They do not identify the critical mixed input/output covariance of the product (11). In particular a power of the one-spin compressed static kernel is not that covariance: the higher-operator components generated at one step can return at later steps.

## Obstruction to a stable positive-giant generator replacement

There is an independent static obstruction to substituting only fixed-positive giant labels for the fundamental generator. The [giant-generator obstruction](giant-generator-obstruction.md) proves, for the entire closed real-rapidity span of charges with shifted auxiliary size $a\geq A$,

\[
\boxed{
\|P_{a\geq A}H\|_0\leq C/A,
\qquad
\inf_{Q\in\mathcal T_{a\geq A}}\|H-Q\|_0^2
\geq\frac3{16}-\frac{C}{A^2}.
}
\tag{18}
\]

This estimate allows arbitrary real spectral smearings and arbitrary coefficients. The proof uses the exact order-two auxiliary innovation recurrence to reduce the projection to two boundary directions, followed by a finite-degree polynomial estimate. It does not merely observe that a high innovation is orthogonal to a low one.

Thus a generator-norm approximation of $H$ by the region $\xi\geq\xi_0>0$ is impossible as $\delta\to0$. All rapidity flows commute, so product compositions add their charge derivations; commutator terms cannot generate the missing low-auxiliary component.

There is a more direct constraint on strong generator matching on the coarse spin packet. Let $G_i=Q_{a_i,\lambda_i}/\xi_i$ denote a scaled giant rapidity generator, and let $P_{\rm adj}$ project onto the adjacent physical spin-current sector. Its exact span-two coefficient gives

\[
P_{\rm adj}\,\delta_{G_i}A_\delta
=\left[\frac83\delta
\frac{\xi_i^2}{(\xi_i^2+y_i^2)^2}+O(\delta^3)\right]
\delta_HA_\delta.
\]

For labels bounded away from $\xi=0$, the coefficient is $O(\delta)$. Strong matching to $\delta^{-3}\delta_H$ therefore requires a total rapidity-speed budget

\[
\boxed{\sum_i|v_i(\delta)|\geq c\delta^{-4}.}
\tag{19}
\]

The same statement holds for a speed measure. Bounded-variation positive-label paths fail this necessary condition. A singular speed budget would additionally need cancellations of their nonlocal generator components, which are not controlled by the finite-label spatial theorem.

Equations (18)–(19) concern strong generator approximations. They do not prove impossibility of a singular unitary-flow limit on coarse observables: small fast spectral tails can dominate generator norms while disappearing from bounded-time covariances. The logarithmic rapidity-tangent divergence in [the matching note](rapidity-flow-limit.md) is another reason to distinguish these topologies.

## Remaining dynamical target

The exact controlled product (10) or its higher-order version (16) reduces critical-time spin correlations to a specific growing sequence of commuting microscopic transformations, with an error that vanishes on coarse spin and smeared carrier tests. This is a concrete representation of the desired physical dynamics.

What is missing is its critical static input/output limit, retaining the fundamental label boundary and the returning higher-operator sector. An alternative synthesis using only positive giant labels would have to overcome the strong-generator obstructions and provide estimates uniform in its singular composition or speed budget. Neither fixed-label Brownian spatial convergence nor Gaussian preservation determines that limit. The stationary KPZ profile remains unresolved.
