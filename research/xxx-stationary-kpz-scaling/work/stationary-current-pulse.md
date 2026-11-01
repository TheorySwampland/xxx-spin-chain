# A stationary pulse decomposition of the full chiral current

Date: 2026-11-01. Status: analytic multi-encounter decomposition and exact positive return-response criterion for the actual selected chain, not independently reviewed. No numerical computation was performed.

The full singular current can be split into a square-integrable stationary remainder and a stationary sequence of short first-entry pulses. The pulse sequence has finite total entry intensity and finite diagonal squared-impulse intensity. Both statements retain the actual exterior flux bias. They require no independence between successive entries.

The remaining finite-variance question is exactly an escape-weighted response of the actual Poincaré return map. This reduction controls the late part of long encounters, permanently trapped local pieces, bad exterior geometry, and the initial pulse overhang. It leaves coherent accumulation of different pulses in one specified positive quantity; it does not prove that quantity finite.

The later [actual rapid-return theorem](actual-pulse-return-bound.md) bounds this response through directional defect tracking and stationary first-failure flux. It proves ordinary perpendicular-current $L^2$ regularity and inverse-logarithmic decay, without changing the decomposition or assuming independent renewals.

## Source scale and slowly varying localization

Write $V_t$ for the selected chiral group, $g=g_0$, and $\beta=|g|$. Fix $0<a<1/2$, and set

\[
R_n=2^n,\qquad \epsilon_n=R_n^{-1},
\qquad T_n=\epsilon_n^{-a},\qquad h_n=\epsilon_nT_n.
\tag{1}
\]

Use disjoint current shells $E_n=\{R_n\leq\beta<2R_n\}$ for sufficiently large $n$. Their probabilities are $O(\epsilon_n^2)$ and the current is at most $2\epsilon_n^{-1}$ on each shell.

The exterior compact set must expand with $n$, rather than leaving a fixed exceptional set carrying infinite current variance. Choose $b_n=n^{-K}$ with fixed $K>1$. At the central configuration $(p,u,v,w)=(n_{-1},n_0,n_1,n_2)$, let $G_n$ require

\[
1+p\cdot u>2b_n,\quad 1-w\cdot u>2b_n,
\quad 1+p\cdot w>2b_n,
\]

\[
1+n_{-2}\cdot p>2b_n,
\qquad 1+w\cdot n_3>2b_n.
\tag{2}
\]

Conditional on the central spin $u$, its bond angle, and hence its current radius, the exterior spins are independent uniform variables. A union bound therefore gives

\[
\boxed{
\mathbb P(G_n^c\mid u,\beta)\leq Cb_n,
\qquad
\mathbb E[|g|^2\mathbf1_{E_n\cap G_n^c}]\leq Cb_n.
}
\tag{3}
\]

The good event uses $u,w$, rather than the small azimuth-dependent correction in $v+w$. On $E_n$, $v=-u+O(\epsilon_n)$, so (2) implies a lower bound for the actual right-adjacent denominator as well. More importantly, conditioning on (2) does not change the uniform central tangent direction used by the residence estimate.

Choose scattering domains $D_n$ containing $E_n\cap G_n$ in their interior. They have the invariant-$K$ and strip construction of [the incoming-flux pulse bound](scattering-pulse-bound.md): use puncture separation and outer-bond cutoffs of order $b_n$, a strip of width $L_n=O(\log n)$, and a $K$ interval with lower endpoint a fixed positive power of $b_n$ and upper endpoint a fixed constant. For example the source values have $K\gtrsim b_n^2$ and $K\lesssim1$, so a lower endpoint of order $b_n^4$ leaves an interior margin. The two central-adjacent denominators are consequences of the strip and puncture separation, not additional fast active faces. Regular boundary levels may be chosen in fixed constant-factor intervals; coarea supplies such choices without changing any estimate.

All constants in the local comparison, pair Jacobian, and flux bounds can be taken polynomial in $n$. Here is why this uniformity is sufficient and available. One may normalize the real cylindrical coordinate by

\[
x=\frac12\log\frac{1+p\cdot u}{1-w\cdot u}.
\]

The differential of its harmonic conjugate, and the cotangent components $P$, are given by the round-sphere rotation of $\nabla x$ and the conformal factor $cF$. Their derivatives use finitely many rational operations on the retained spins, denominators bounded below by powers of $b_n$, and factors bounded by $e^{O(L_n)}$. A finite smooth parameter atlas gives the same estimates at chart changes. The needed comparison uses only finitely many derivatives. Thus its constants, the source bound $|\epsilon_ng|$ in $D_n$, and its flux constants are bounded by $Cn^M$ for some fixed finite $M$. The value of $M$ is immaterial against the exponential scales in (1).

Accordingly, with constants $C_n\leq Cn^M$, the actual forward and backward residence times in $D_n$ obey the stopped estimate

\[
\mathbb P(\sigma_n^\pm>\epsilon_nT\mid\text{retained initial data})
\leq C_n(T^{-1}+\epsilon_nT)
\tag{4}
\]

for the ranges used here. The backward statement follows from the same moving-cylinder calculation with the time direction reversed. Since $a<1/2$, $T_n$ lies below its allowed comparison horizon for all sufficiently large $n$, despite the polynomial constants. The total entry flux $\nu_n$ is at most $C_n\epsilon_n$, and the actual stopped impulse bound is

\[
\boxed{
\int_{\Sigma_n^{\rm in}}
\left(\int_0^{h_n\wedge\ell_n}|g(V_tx)|\,dt\right)^2d\nu_n(x)
\leq C_n\epsilon_n\log(e+T_n).
}
\tag{5}
\]

Here $\ell_n$ is the first exit time from $D_n$. Equation (5) uses the absolute impulse, since the proof of the pulse estimate bounds the current by its magnitude before averaging the residence time. It therefore remains valid when its source is multiplied by any indicator bounded by one. The slower boundary faces contribute $O(C_n\epsilon_n^2T_n^2)$, absorbed into (5).

## The late-age part is square integrable

For a state inside $D_n$, let $\operatorname{age}_n$ be the time since its most recent entry into $D_n$. Set the age to $+\infty$ when the entire past remains in $D_n$. Define

\[
f_n=g\mathbf1_{E_n\cap G_n},
\qquad
p_n=f_n\mathbf1_{\{\operatorname{age}_n\leq h_n\}},
\qquad
r_n=f_n-p_n.
\tag{6}
\]

These are stationary measurable functions of the actual configuration, using the selected invertible flow to define its past. They are not finite-cylinder corrections. The backward version of (4), with $\beta$ fixed in its shell, gives

\[
\boxed{
\|r_n\|_2^2
\leq C_n(T_n^{-1}+\epsilon_nT_n)
\leq C_n(\epsilon_n^a+\epsilon_n^{1-a}).
}
\tag{7}
\]

This also controls states permanently trapped in the local domain: their age is infinite and they are included in $r_n$. No assertion that such states are absent is needed.

The current shells are disjoint. Combining (3) and (7), and absorbing the finitely many low-current shells into the remainder, proves an exact decomposition

\[
\boxed{
g=r+p,\qquad
r\in L^2,\qquad
p=\sum_np_n\in L^q\quad(1\leq q<2).
}
\tag{8}
\]

Indeed the squared remainder norm is bounded by a finite low-current contribution plus

\[
C\sum_n b_n+\sum_n C_n(\epsilon_n^a+\epsilon_n^{1-a})<\infty.
\]

The decomposition is rotation covariant, so both vector terms have mean zero. It controls the entire current, including the increasingly rare exterior degeneracies, rather than only the part on a fixed good set.

## Stationary pulse process

At an entry $x\in\Sigma_n^{\rm in}$, attach the current pulse

\[
j_x(s)=\mathbf1_{\{0\leq s<h_n\wedge\ell_n(x)\}}
f_n(V_sx).
\tag{9}
\]

The sum of these pulses along the stationary entry process is exactly $p(t)$. Different domains need not have independent entry processes. At any fixed time, however, the nonzero source values belong to disjoint current shells; within one domain its excursions do not overlap.

Let $\Sigma$ be the labeled union of all these incoming sections and $\nu=\sum_n\nu_n$ its actual flux measure. Then

\[
\boxed{
\nu(\Sigma)<\infty,
\qquad
\int_\Sigma\left(\int_0^\infty|j_x(s)|\,ds\right)^2d\nu(x)<\infty.
}
\tag{10}
\]

The first bound follows from $\sum_nC_n\epsilon_n<\infty$, and the second from (5). Thus the superposed entry process is locally finite almost surely and its diagonal squared-impulse intensity is finite. By stationarity, for any observation interval of length $T$, the expected sum of squared absolute pulse impulses of entries in that interval is at most $CT$.

This is a positive second-moment statement for the actual full-chain pulse process. It is not a bound on the squared sum of different pulses. Such a bound would require retaining their covariance.

## Exact flux transport through exits

The exit law is not a fresh equilibrium law, but it can be represented exactly. For any one of these domains, let $E:\Sigma^{\rm in}\to\Sigma^{\rm out}$ be its first-exit map, $\ell$ its interior duration, and $\nu^{\rm in},\nu^{\rm out}$ the incoming and outgoing coarea flux measures. Stationarity gives

\[
\boxed{E_*\nu^{\rm in}=\nu^{\rm out}.}
\tag{11}
\]

One proof counts entries and their matched exits in a long time interval. For bounded nonnegative exit marks, only excursions crossing an endpoint of that interval can contribute to a discrepancy. The equivalent flow-tube identity avoids any bound on that discrepancy:

\[
\int_{D_{\rm finite}}F\,d\mu
=\int_{\Sigma^{\rm in}}\int_0^{\ell(x)}F(V_tx)\,dt\,d\nu^{\rm in}(x).
\tag{12}
\]

Reversing the tube gives the same formula from the outgoing boundary and proves (11). Here $D_{\rm finite}$ excludes a component that stays in the domain for all times. Such a component has no incoming or outgoing flux and was retained in the remainder in (7).

Consequently the undiscounted exit composition $h\mapsto h\circ E$ is an isometry between the two flux Hilbert spaces. With a discount it is a contraction. The bulk exit-state bias has the explicit positive formula

\[
\boxed{
\int_{D_{\rm finite}}e^{-2\eta\sigma_+(x)}
|h(V_{\sigma_+(x)}x)|^2d\mu(x)
=\int_{\Sigma^{\rm out}}
\frac{1-e^{-2\eta\ell_-(y)}}{2\eta}|h(y)|^2d\nu^{\rm out}(y).
}
\tag{13}
\]

It follows by integrating the remaining time to exit along each reversed tube. The right side retains the preceding excursion length; ordinary deterministic-time stationarity would not supply this law. These identities apply also with the value $+\infty$ for a nonnegative integrand.

## The actual return operator

Let $P:\Sigma\to\Sigma$ send an entry of the superposed process to its next entry, and let $\tau(x)>0$ be the intervening time. On the visiting part of the stationary flow, entries are bi-infinite almost surely in the flux law. The map $P$ preserves $\nu$, and

\[
\int_\Sigma\tau\,d\nu
=\mu(\text{orbits visiting }\Sigma)\leq1.
\tag{14}
\]

These are the same flow-tube identities for the entire interval between consecutive entries. They do not assert ergodicity or independence of the return states.

For a fixed $\eta>0$, define the discounted pulse mark and return operator

\[
J_\eta(x)=\int_0^\infty e^{-\eta s}j_x(s)\,ds,
\qquad
(T_\eta h)(x)=e^{-\eta\tau(x)}h(Px).
\tag{15}
\]

Equation (10) gives $J_\eta\in L^2(\nu)$, uniformly bounded in that norm as $\eta$ varies. The operator $T_\eta$ is an $L^2(\nu)$ contraction. Its undiscounted part is a unitary composition with the actual return map, so all exterior bias and later memory are retained.

The future pulse sum at an entry is

\[
H_\eta(x)=\sum_{m\geq0}
e^{-\eta[\tau(x)+\cdots+\tau(P^{m-1}x)]}
J_\eta(P^mx),
\tag{16}
\]

and satisfies $H_\eta=J_\eta+T_\eta H_\eta$. The sum has its canonical almost-everywhere meaning from the actual future pulse integral. Absolute summability follows from $p\in L^1$ and the fact that pulse magnitudes at a given time sum to $|p(t)|$. Trace values at a section are taken from this flow integral, not from an arbitrary representative of an $L^p(\mu)$ function.

Put $\tau_-(y)=\tau(P^{-1}y)$ and define the nonnegative escape-weighted response

\[
\boxed{
\mathcal E_\eta(H_\eta)
=\int_\Sigma(1-e^{-2\eta\tau_-(y)})|H_\eta(y)|^2d\nu(y).
}
\tag{17}
\]

This expression is well defined with value in $[0,\infty]$, even if $H_\eta\notin L^2(\nu)$.

## Complete Abel-current reduction

At a typical time zero, split the pulse contribution into pulses that entered before zero but have not yet finished, and pulses whose entries occur at or after zero. The former, denoted $O_\eta$, is square integrable. For each $n$ at most one past pulse from that domain can remain active. Its remaining duration is at most $h_n$, and the bulk stopped-current estimate gives

\[
\|O_{\eta,n}\|_2^2\leq C_n\eta^2\epsilon_n^2T_n.
\]

Minkowski and $a<1/2$ imply

\[
\boxed{\|O_\eta\|_2\leq C\eta.}
\tag{18}
\]

For the future-entry part, use the reversed flow tube ending at the next entry. Equation (13), now for a complete inter-entry interval, gives exactly

\[
\boxed{
\|\text{future-entry part of }Q_\eta^Bp\|_2^2
=\frac\eta2\,\mathcal E_\eta(H_\eta).
}
\tag{19}
\]

The identity is valid with $+\infty$ on both sides. On an orbit that never visits $\Sigma$, the pulse source vanishes.

Since $Q_\eta^Br\in L^2$ by contraction and the initial overhang is in $L^2$, equations (8), (18), and (19) prove the exact criterion

\[
\boxed{
Q_\eta^Bg\in L^2
\quad\Longleftrightarrow\quad
\mathcal E_\eta(H_\eta)<\infty.
}
\tag{20}
\]

The unresolved part of the full Abel current is therefore an actual positive return response of a square-integrable pulse mark. Late interior current, trapped local configurations, bad exterior geometry, and the initial pulse segment are no longer separate uncontrolled terms in this construction.

When $H_\eta\in L^2(\nu)$, the response has the familiar positive Poisson form

\[
\mathcal E_\eta(H_\eta)
=\|H_\eta\|_2^2-\|T_\eta H_\eta\|_2^2
=2\operatorname{Re}\langle J_\eta,H_\eta\rangle-\|J_\eta\|_2^2.
\tag{21}
\]

For a bounded regularization $0<r<1$, $H_{\eta,r}=(I-rT_\eta)^{-1}J_\eta$ is always in $L^2$, and

\[
\operatorname{Re}\langle J_\eta,
(I+rT_\eta)(I-rT_\eta)^{-1}J_\eta\rangle
=\|H_{\eta,r}\|_2^2-r^2\|T_\eta H_{\eta,r}\|_2^2\geq0.
\tag{22}
\]

A uniform upper bound on (22) as $r\uparrow1$ is sufficient for (20), by the escape-weighted lower semicontinuity and the canonical convergence of the discounted series. The contraction property of $T_\eta$ and the finite diagonal mark norm alone do not give such a bound: returns can accumulate coherently. No renewal approximation, spectral gap, or pulse decorrelation has been inserted.

The result is a controlled multi-encounter reduction, not a proof of the remaining return estimate or of KPZ scaling. It isolates the actual pulse covariance that a continuation must bound, with its source, entry measure, escape weight, and deterministic return dynamics all specified.
