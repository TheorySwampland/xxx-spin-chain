# The selected thermodynamic limit of critical periodic spin chains

Date: 2026-10-30. Status: stationary path convergence and source-spectral consequence, not independently reviewed. No numerical computation was performed.

Finite periodic Ishimori chains with product-uniform initial spins converge in smooth local path law to the deterministic stationary flow selected by the Gaussian-noise construction. Their fixed local spin spectral measures converge as well. The proof first constructs subsequential stationary limits, then identifies all of them through the commuting periodic Bäcklund transformations. It does not require uniqueness among every possible infinite-chain solution at the critical iid state.

## Finite ring and uniform collision estimate

On a ring of length $L\geq5$, use

\[
\dot n_j=\kappa n_j\times\left[
\frac{n_{j+1}}{1+n_j\cdot n_{j+1}}
+\frac{n_{j-1}}{1+n_{j-1}\cdot n_j}\right],
\qquad \kappa>0,
\tag{1}
\]

with iid uniform initial spins. The product sphere law is invariant under this Hamiltonian flow. The nonnegative conserved finite energy

\[
H_L=\kappa\sum_{j\bmod L}h_j,
\qquad h_j=-\log\frac{1+n_j\cdot n_{j+1}}2
\tag{2}
\]

prevents any antipodal collision on that ring. Thus its coordinate paths are smooth for all real times.

The local energy-flux calculation in [the selected-chain construction](sequential-ishimori-flow.md) applies with the same constants, independently of $L$. Write

\[
g_j=\frac{n_j\times n_{j+1}}{1+n_j\cdot n_{j+1}},
\qquad
\dot h_j=\kappa\left[n_j\cdot(g_{j-1}\times g_j)
-n_{j+1}\cdot(g_j\times g_{j+1})\right].
\tag{3}
\]

At each fixed time, $h_j$ has the exponential distribution of mean one. Conditional on $h_j=h$, the expected absolute sum of the two flux terms is at most $2\kappa\sqrt{e^h-1}$. Apply the chain rule to a smooth increasing cutoff across the band $[R-1,R]$. If $h_j$ reaches $R$ on $[-T,T]$, either it begins above $R-1$ or the cutoff has positive variation at least one. Stationarity therefore gives

\[
\boxed{
\sup_{L\geq5}\mathbb P_L\left(
\sup_{|t|\leq T}h_j(t)>R\right)
\leq C(1+\kappa T)e^{-R/2},\qquad R\geq1.
}
\tag{4}
\]

Only a fixed collection of neighboring spins enters this calculation. Its bound does not use a total-energy estimate growing with $L$.

## Smooth local path tightness

Extend each ring periodically to integer labels, and consider its law on

\[
\mathcal X=\prod_{j\in\mathbb Z}C^\infty_{\rm loc}(\mathbb R;S^2)
\tag{5}
\]

with the topology of uniform convergence of every time derivative on every compact time interval, at each finite set of labels. This is a separable complete metrizable path space.

Fix an interval of labels $I$, a derivative order $m$, and a time interval $[-T,T]$. Differentiating (1) $m$ times uses only spins in a buffer whose width grows by at most one per differentiation. On the event that all bond energies in a sufficiently large fixed buffer are at most $R$ throughout $[-T,T]$, every denominator is bounded below by $2e^{-R}$. Smoothness of the rational vector field and induction on the derivative order give a deterministic bound

\[
\max_{j\in I}\max_{0\leq r\leq m+1}
\sup_{|t|\leq T}|\partial_t^r n_j(t)|
\leq C_{I,m,R,\kappa}.
\tag{6}
\]

The probability of the complementary event is at most the buffer size times the right side of (4). Choose a separate sufficiently large $R$ for each member of a countable collection of label intervals, time intervals and derivative orders, with summable failure probabilities. Arzelà–Ascoli and a diagonal argument give a compact subset of (5) carrying probability at least $1-\varepsilon$, uniformly for all sufficiently large rings. The finite number of smaller rings is immaterial. Hence these path laws are tight.

In particular, every sequence $L\to\infty$ has a subsequence converging weakly on (5) to a path law $\mathbb P_\infty$.

## Identification of every subsequential path law

For any finite set of distinct labels and any fixed time, the ring marginal is exactly product uniform once $L$ is large enough. Evaluation is continuous in (5). Therefore the limit has iid uniform spins at every fixed time. Time stationarity and integer-shift invariance also pass to the limit.

The function $h_j$ is continuous into $[0,\infty]$, assigning $+\infty$ to an antipodal pair. The event $\sup_{|t|\leq T}h_j(t)>R$ is open in the local uniform path topology. The open-set portmanteau inequality and (4) yield the same upper bound in the limit. Letting $R\to\infty$, then taking countably many $j$ and positive integer $T$, proves

\[
\boxed{
\inf_{|t|\leq T}\bigl[1+n_j(t)\cdot n_{j+1}(t)\bigr]>0
\quad\text{for every finite }j,T,
\quad\mathbb P_\infty\text{-almost surely}.
}
\tag{7}
\]

On each such nonsingular compact local path set, the vector field in (1) is continuous. Convergence in (5) passes the coordinate equation to the limit. Thus almost every limiting path is a classical smooth solution of the infinite system (1), with the collision estimate (4).

Equivalently, one may use a Skorokhod realization of the converging path laws on the Polish space (5), pass (1) pointwise on the nonsingular event, and then discard that auxiliary realization. No assertion of convergence for a particular coupling of finite and infinite initial configurations follows from this argument.

## Consequence for local spin spectral measures

Let $f$ have finite support on $\mathbb Z$, and define

\[
X_f(n)=\sum_j f_j n_j^z,
\qquad
C_{L,f}(t)=3\,\mathbb E_L[
\overline{X_f(n(0))}X_f(n(t))].
\tag{8}
\]

For large $L$, $C_{L,f}(0)=\sum_j|f_j|^2$. Time stationarity makes $C_{L,f}$ a continuous positive-definite function, so it is the Fourier transform of a positive temporal measure $\nu_{L,f}$ of that mass. This is also the measure supplied by the [finite-ring action-angle representation](periodic-spin-spectral-measure.md).

The bounded local source and path-law convergence give

\[
C_{L,f}(t)\longrightarrow C_{\infty,f}(t)
\tag{9}
\]

uniformly on compact time intervals along the selected subsequence. For example, the map from a path to $\overline{X_f(n(0))}X_f(n(\cdot))$ is a bounded continuous map into $C([-T,T])$, and its image laws have uniformly bounded norm. The same conclusion follows by weak convergence at individual times plus the uniform local modulus furnished by (4)–(6).

Continuity at zero and the fixed total mass then give weak convergence of the finite positive temporal measures,

\[
\boxed{\nu_{L,f}\Longrightarrow\nu_{\infty,f}.}
\tag{10}
\]

The normalized local Laplace resolvents converge as well, by bounded convergence in time with the exponential Laplace weight. Polarization supplies mixed local sources. This statement concerns fixed local packets before any hydrodynamic growth of their support; it gives no uniform estimate for a packet whose size grows with $L$ or with time.

## Identification by the commuting transformation

Solving the same coordinate equation does not by itself identify a path limit. The additional structure is supplied by three exact transformation results.

First, the [periodic Bäcklund construction](periodic-backlund-branch.md) is an almost-everywhere product-measure-preserving symplectic diffeomorphism for every fixed nonzero real rapidity step. It preserves the spectral Hamiltonian and commutes globally with the finite-ring time flow. Its simultaneous action on all time coordinates therefore preserves the stationary ring path law.

Second, [the periodic eigenline estimate](periodic-backlund-limit.md) identifies its local limit with the actual infinite cut transformation. At fixed step $h\ne0$ and carrier radius $\xi>0$, the periodic and future-stable Bloch vectors satisfy

\[
\mathbb E|M_{\rm per,L}-M_{\rm future}|^2
\leq4\rho_h^L,
\qquad
\rho_h=\frac{\chi_h}{\sinh\chi_h}<1,
\qquad
\chi_h=\log\frac{|h+2i\xi|}{|h|}.
\tag{11}
\]

Common bounded local approximants pass this transformation through every subsequential path limit. The same one-time approximation error applies at every time by stationarity, so no finite-time propagation estimate is needed here. Each limit path law is invariant under simultaneously applying every member of a countable family of the infinite transformations sufficient to generate the selected flow.

Third, [the conditional-operator selection lemma](commuting-chain-selection.md) applies. Let $K_t f=\mathbb E[f(X_t)\mid X_0]$. The simultaneous invariance makes $K_t$ commute with the centered Bäcklund maps, hence with the selected group $G_s$ obtained from their strong products. For smooth local cylinders, the stationary current lies in $L^p$, $1<p<2$, and the coordinate equation gives $\partial_tK_tf=K_tAf$. Commutation supplies $AK_tf=K_tAf$, so differentiation of $G_{-t}K_tf$ proves $K_t=G_t$. Unit-spin conditional norm saturation then makes every future coordinate deterministic given the initial configuration.

The selected group has coefficient $1/\xi$ in its index equation. Choose $\xi=1$ and rescale its time by $\kappa$ to obtain (1); equivalently, any fixed positive radius gives the same vector field after clock calibration. Thus every subsequential law constructed above is the selected stationary law. Tightness and uniqueness of the subsequential limit prove

\[
\boxed{
\mathbb P_L\Longrightarrow\mathbb P_{\rm selected}
\quad\text{on }\prod_{j\in\mathbb Z}C^\infty_{\rm loc}(\mathbb R;S^2),
\qquad L\to\infty.
}
\tag{12}
\]

In particular, (9)–(10) now hold along the full sequence and for the selected flow. The proof does not interchange $h\to0$ with $L\to\infty$: it first inherits each fixed transformation, then uses the already constructed infinite-space strong product limit.

The positive-temperature uniqueness hypothesis still fails at the iid endpoint, as quantified in [the critical uniqueness note](critical-chain-uniqueness.md). Equation (12) bypasses that hypothesis through equivariance. General uniqueness outside the resulting equivariant stationary class remains unproved.

## Ordered spin-profile limit

For a fixed time $t$, let $c_L(r,t)=3\mathbb E_L[n_r^z(t)n_0^z(0)]$, with ring labels in a centered fundamental interval. The one-spin functions are orthonormal after multiplying by $\sqrt3$, so compression of the time Koopman operator gives

\[
\sum_{r\bmod L}|c_L(r,t)|^2\leq1,
\qquad
\sum_{r\in\mathbb Z}|c_{\rm I}(r,t)|^2\leq1.
\tag{13}
\]

Local path convergence identifies every fixed $r$ coefficient. For any Schwartz $\varphi$ and any fixed $\ell>0$, Cauchy–Schwarz bounds the tail outside $|r|\leq R$ by the $\ell^2$ norm of $\varphi(r/\ell)$ there, uniformly in $L$. Consequently

\[
\boxed{
\lim_{L\to\infty}\sum_{r\bmod L}
c_L(r,t)\varphi(r/\ell)
=\sum_{r\in\mathbb Z}c_{\rm I}(r,t)\varphi(r/\ell).
}
\tag{14}
\]

The index-profile hypothesis in [the XXX reduction](kpz-profile-reduction.md) can therefore be studied using the exact periodic spectral integral with the ordered limits $L\to\infty$ first and $t\to\infty$ second, taking $\ell=bt^{2/3}$ at each fixed $t$. No convergence rate in $L$, no uniformity for growing observation time, and no KPZ asymptotic follows from this theorem.
