# Selection of a stationary chain by commuting transformations

Date: 2026-10-30. Status: exact selection lemma and its finite-ring application, not independently reviewed. No numerical computation was performed.

Simultaneous invariance under the commuting Bäcklund maps can identify a stationary path solution without proving uniqueness of every critical-chain ODE solution. The argument uses conditional expectation and the known selected group. It needs local generator membership in $L^p$, $1<p<2$, but does not require local cylinder functions to be a generator core.

## Selection lemma

Let $(E,\mu)$ be a probability space and let $G_t=e^{tA}$ be a strongly continuous group of measure-preserving Koopman operators on $L^p(\mu)$, with $1<p<\infty$. Let $(X_t)_{t\in\mathbb R}$ be a stationary $E$-valued path process with one-time law $\mu$. Define its two-time conditional operator by

\[
K_t f(x)=\mathbb E[f(X_t)\mid X_0=x].
\tag{1}
\]

Each $K_t$ is a contraction on $L^p(\mu)$. A semigroup property is not assumed. Suppose the following properties hold.

* The maps $t\mapsto K_t f$ are strongly continuous on $L^p$.
* There are invertible measure-preserving transformations $B_h$ such that the path law is invariant under applying $B_h$ to all its time coordinates simultaneously. The group $G_s$ lies in the strong-operator closure of finite products of these maps, their inverses, and any other such simultaneous symmetries.
* A dense subspace $\mathcal D\subset L^p(\mu)$ lies in $D(A)$, and its observables satisfy the path integral equation

\[
f(X_t)-f(X_0)=\int_0^t(Af)(X_r)\,dr
\quad\text{in }L^p,
\qquad f\in\mathcal D.
\tag{2}
\]

Then

\[
\boxed{K_t=G_t\quad\text{for all real }t.}
\tag{3}
\]

To prove this, let $V_hf=f\circ B_h$. Simultaneous invariance and measure preservation give

\[
K_tV_h=V_hK_t.
\tag{4}
\]

This follows first by pairing against bounded test functions at time zero, and then by density and $L^p$ contractivity. The same commutation holds for inverses and products, and passes to strong limits. Consequently $K_tG_s=G_sK_t$.

A bounded operator commuting with a strongly continuous group preserves its generator domain and commutes with its generator. Thus

\[
K_tD(A)\subset D(A),\qquad AK_tf=K_tAf.
\tag{5}
\]

Condition on $X_0$ in (2). Strong continuity of $K_rAf$ gives

\[
\partial_tK_tf=K_tAf=AK_tf,
\qquad f\in\mathcal D.
\tag{6}
\]

The curve $K_tf$ is continuous in the graph norm, by (5). The product rule is therefore valid and yields

\[
\frac{d}{dt}\bigl(G_{-t}K_tf\bigr)
=G_{-t}\bigl(\partial_tK_tf-AK_tf\bigr)=0.
\tag{7}
\]

Since $K_0=I$, equation (3) holds on $\mathcal D$ and extends to all $L^p$ by density. The proof has not extended the path equation from $\mathcal D$ by a graph-core argument; commutation supplies the required domain control directly.

## Determinism for a unit-spin chain

For $E=(S^2)^{\mathbb Z}$, suppose $G_t$ is the Koopman group of a measurable spin flow $\Phi_t$, whose coordinate paths are continuous. Apply (3) to all three components of a spin:

\[
\mathbb E[X_t(j)\mid X_0]=\Phi_t(X_0)(j).
\tag{8}
\]

Both vectors on the two sides have unit length before conditional expectation. Therefore

\[
\mathbb E\!\left[
|X_t(j)-\Phi_t(X_0)(j)|^2\mid X_0\right]
=1-|\Phi_t(X_0)(j)|^2=0.
\tag{9}
\]

Countably many sites and rational times, followed by path continuity, give

\[
\boxed{X_t=\Phi_t(X_0)\quad\text{for all }t\text{ almost surely}.}
\tag{10}
\]

This uses bounded spin coordinates, so proving (3) in $L^p$ with $p<2$ creates no difficulty. More generally, norm saturation gives the same determinism for any separating collection of bounded observables.

## Application to the selected critical chain

The [closed rapidity construction](regularized-rapidity-flow.md) supplies the selected group as a strong limit of deterministic products of centered rapidity transformations. The [cut reconstruction](sequential-carrier-reconstruction.md) makes these transformations automorphisms of the iid spin-chain probability algebra. The [local chain equation](sequential-ishimori-flow.md) places the bounded spin coordinates, and hence smooth bounded finite-coordinate cylinders, in its $L^p$ generator domain for $1<p<2$.

Any stationary smooth solution of the same local equation with iid one-time marginals satisfies (2) on that cylinder algebra. Its current has finite $p$th moment for $p<2$, so the path integral is a Bochner integral in $L^p$. Continuous coordinate paths give strong continuity of $K_t$ first on bounded cylinders and then on all $L^p$. If its path law is simultaneously invariant under the same rapidity transformations, the selection lemma therefore identifies it with the selected group.

This is uniqueness within a specified equivariant stationary class. It does not assert uniqueness among all infinite-chain solutions or all stationary iid path laws.

## How finite-ring invariance can pass to the limit

The [periodic Bäcklund branch](periodic-backlund-branch.md) is a measure-preserving symplectic map for each fixed nonzero real rapidity step. It preserves the monodromy trace polynomial. Since the periodic logarithmic Hamiltonian is a function of the endpoint trace invariants, symplecticity and energy preservation imply that the map commutes with the periodic Hamiltonian flow. The stationary finite-ring path law is consequently invariant under applying this map to every time slice.

For a fixed parameter $h\ne0$, let $B_h^{(L)}$ be the periodic map and $B_h$ the actual infinite cut transformation. A sufficient static convergence statement is the following: for every bounded local cylinder $f$, the observables $f\circ B_h^{(L)}$ and $f\circ B_h$ admit common bounded local approximants $f_{h,R}$ such that

\[
\lim_{R\to\infty}\limsup_{L\to\infty}
\|f\circ B_h^{(L)}-f_{h,R}\|_{L^p(\mu_L)}=0,
\qquad
\lim_{R\to\infty}
\|f\circ B_h-f_{h,R}\|_{L^p(\mu)}=0.
\tag{11}
\]

Uniform boundedness of the approximants can be imposed by clipping without worsening their errors. For a product of finitely many bounded local observables at arbitrary fixed times, the error after substitution of the approximants is bounded by the sum of the one-time $L^1$ errors. Stationarity supplies the same marginal bound at each time. The remaining approximated test is local and bounded, so it passes through the [smooth local path limit](critical-ring-limit.md). This proves simultaneous $B_h$ invariance of every subsequential path law.

A countable family of $h$ values sufficient for the strong product construction is enough; strong continuity of the maps may extend it to all parameters. Integer shifts are already simultaneous symmetries, so centering a map by its shift at $h=0$ preserves this argument.

If (11) is established with the branch and direction conventions of the selected cut transformation, the selection lemma identifies every finite-ring subsequential limit. Tightness then gives convergence of the full sequence to the selected deterministic flow, and the local spectral-measure convergence in the ring-limit note holds without subsequence selection.

The [periodic eigenline comparison](periodic-backlund-limit.md) now establishes (11), including the branch and direction conventions of the actual infinite cut transformation. Its exponentially small mean-square error and the existing finite-tail reconstruction give the required common local approximants. Combined with the finite-ring commutation theorem, this completes the application and proves full convergence to the selected flow in [the ring-limit theorem](critical-ring-limit.md).

No uniformity as $h\to0$ is required by the conditional-operator argument: one first passes each fixed transformation through the path limit, and only then uses the already constructed strong product limit on the infinite probability space. The general critical ODE uniqueness question remains separate.
