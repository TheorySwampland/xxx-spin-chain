# The auxiliary-index Ishimori dynamics

Date: 2026-10-29. Status: exact consequence of the closed rapidity group and carrier refactorization, with stationary energy estimates; not independently reviewed outside this exploration. No numerical computation was performed.

## Result

At one fixed spatial cut, the sequential carriers of a single positive label obey an exact nearest-neighbor logarithmic spin-chain equation under the regularized time flow. Put

\[
T=\mathcal T_{\xi,0},\qquad
n_j=N_{\xi,0}(T^jW),\qquad j\in\mathbb Z.
\]

Every finite collection of these spins is independent and uniform on \(S^2\). Under the [closed centered rapidity group](regularized-rapidity-flow.md),

\[
\boxed{
\frac{d}{d\tau}n_j
=\frac1\xi n_j\times
\left[
\frac{n_{j+1}}{1+n_j\cdot n_{j+1}}
+\frac{n_{j-1}}{1+n_{j-1}\cdot n_j}
\right].
}
\tag{1}
\]

The equation is initially obtained in every \(L^p\), \(1<p<2\). A local energy-flux estimate excludes antipodal bond collisions at every finite time, and upgrades the selected trajectories to classical \(C^1\) coordinate solutions almost surely.

The index \(j\) counts successive noise transformations. It is not the physical spatial coordinate \(u\). Equation (1) therefore supplies a concrete auxiliary-chain representation of the regularized time dynamics, without identifying its spin structure factor with the physical XXX structure factor.

The representation also gives a long-scale estimate within this auxiliary chain: a smooth normalized spin packet of index length \(N\) remains frozen in \(L^2\), uniformly for times of order
\(\xi N/(\log N)^{1/2+\varepsilon}\), for every \(\varepsilon>0\). This is a nearly ballistic lower bound on the auxiliary transport time, not a KPZ estimate or a physical-space transport bound.

## Sequential independent spins

The Burke half-chain factorization gives, at a cut,

\[
\mathcal F^W_{\rm past}
=\sigma(n_0)\vee\mathcal F^{TW}_{\rm past},
\qquad n_0\perp\mathcal F^{TW}_{\rm past}.
\]

Iterating proves that \(n_0,n_1,\ldots,n_m\) are independent uniform spins. For an arbitrary finite interval of integer indices, first apply the Gaussian-measure-preserving map \(T^{j_{\min}}\) and then use the same argument. Thus the complete finite-dimensional index law is product uniform measure.

The rapidity group commutes with \(T\) and preserves the Gaussian input measure. Hence this product law holds at every regularized time \(\tau\). This proves stationarity of the inherited chain solution; it does not assume an independent existence theorem for an infinite chain at the critical product state.

## Refactorization and the coincident-label domain

For equal carrier radii, the exact refactorization map preserves the sum of the two carrier vectors. In noise coordinates this is

\[
N_{\xi,h}(W)+N_{\xi,0}(\mathcal T_{\xi,h}W)
=N_{\xi,0}(W)+N_{\xi,h}(\mathcal T_{\xi,0}W).
\tag{2}
\]

The [stationary rapidity tangent](noise-transform-tangent.md) exists in \(L^p\), \(p<2\). The coincident companion identity gives

\[
Z_j:=\left.\partial_hN_{\xi,h}(T^jW)\right|_0
=\frac{n_j\times n_{j+1}}
{\xi(1+n_j\cdot n_{j+1})}.
\tag{3}
\]

Let \(S_h=\mathcal T_{\xi,h}T^{-1}\). Rearranging (2) and dividing by \(h\) shows that

\[
\frac{n_0(S_h\Omega)-n_0(\Omega)}h
\longrightarrow Z_0(\Omega)-Z_{-1}(\Omega)
\quad\hbox{in }L^p.
\]

The generator-domain criterion in the closed-flow construction therefore places the coincident-label spin itself in the \(L^p\) generator domain. Commutation with the index shift yields

\[
\boxed{\mathsf A_\xi n_j=Z_j-Z_{j-1}.}
\tag{4}
\]

This avoids evaluating the temporal Lax connection at its coincident spectral pole. Define

\[
g_j=\frac{n_j\times n_{j+1}}{1+n_j\cdot n_{j+1}}.
\tag{5}
\]

Then (4) is \(\dot n_j=(g_j-g_{j-1})/\xi\), which is exactly (1).

The bond current has finite moments precisely below two:

\[
\mathbb E|g_j|^p
=\Gamma(1+p/2)\Gamma(1-p/2),\qquad0<p<2.
\tag{6}
\]

In particular \(\mathbb E|g_j|=\pi/2\), while its variance is infinite. The \(L^p\) group identity gives an absolutely continuous version of each coordinate on compact time intervals before the collision argument below.

## Hamiltonian convention and source relation

On a finite periodic chain use the Poisson bracket

\[
\{F,G\}_\xi
=\frac1\xi\sum_j n_j\cdot
(\nabla_jF\times\nabla_jG)
\]

and the nonnegative logarithmic Hamiltonian

\[
\boxed{
\mathcal H=\sum_j h_j,
\qquad
h_j=-\log\frac{1+n_j\cdot n_{j+1}}2.
}
\tag{7}
\]

Then \(\dot F=\{F,\mathcal H\}_\xi\) gives (1), with the displayed sign and factor. Spin length, total spin, and the finite-volume Hamiltonian are conserved.

This is the integrable logarithmic lattice spin model introduced by [Ishimori, *An Integrable Classical Spin Chain*](https://doi.org/10.1143/JPSJ.51.3417). A rigorous primary reference is [Angelopoulos–Killip–Visan, *Invariant measures for integrable spin chains and integrable discrete NLS*](https://arxiv.org/abs/1807.08801), equations (9)–(10). Their displayed time convention is \(\dot S_j=-2S_j\times[\cdots]\); it agrees with (1) after \(t_{\rm AKV}=-\tau/(2\xi)\). Their Theorem 1.2 assumes inverse temperature \(\beta>0\). The independent uniform state here is the excluded \(\beta=0\) endpoint, so their uniqueness theorem is not imported into the present critical construction.

The indexed current is also the centered physical-noise current at adjacent levels. If \(W_j=T^jW\), then

\[
\partial_\tau dW_j=-2\xi\,\partial_uZ_{j-1},
\qquad
dW_{j+1}-dW_j=-2\xi\,\partial_un_j.
\tag{8}
\]

The two conservation laws are compatible because of (4). These identities keep the physical spatial coordinate \(u\) distinct from the auxiliary index \(j\).

## Local energy flux

Let \(z_j=n_j\cdot n_{j+1}\). On a nonsingular interval, differentiating (7) using (4) gives

\[
\boxed{
\dot h_j=\mathcal F_{j-1}-\mathcal F_j,
\qquad
\mathcal F_j
=\frac{n_{j+1}\cdot(g_j\times g_{j+1})}{\xi}.
}
\tag{9}
\]

Equivalently,

\[
\mathcal F_j
=\frac{n_j\cdot(n_{j+1}\times n_{j+2})}
{\xi(1+z_j)(1+z_{j+1})}.
\]

At every fixed time, \((1+z_j)/2\) is uniform on \([0,1]\), so \(h_j\) has the exponential distribution of mean one. Conditional on the middle spin, the two neighboring tangent-current directions are independent and uniform. Therefore

\[
\boxed{
\mathbb Eh_j=1,
\qquad
\mathbb E|\mathcal F_j|=\frac\pi{2\xi}.
}
\tag{10}
\]

The second formula uses \(\mathbb E|g|=\pi/2\) and the mean absolute sine of the relative tangent angle, \(2/\pi\). In particular the local energy flux is integrable, although the spin current is not square integrable.

Stopping before a bond reaches level \(h_j=R\), the chain rule and (9) give

\[
\mathbb P\!\left(\sup_{0\leq\tau\leq T}h_j(\tau)\geq R\right)
\leq\frac{1+\pi T/\xi}{R}.
\tag{11}
\]

Letting \(R\to\infty\) excludes an antipodal collision on that bond. The flux integral is finite almost surely on every compact time interval by (10), so the stopped identity passes to the full interval. Countably many bonds and integer time intervals can be handled simultaneously.

Since every denominator remains positive on every compact interval and each spin path is continuous, the right side of (1) is then continuous. The inherited paths are consequently \(C^1\) coordinate solutions for all finite times, almost surely. This is an upgrade of the \(L^p\) generator equation, not an assumption about critical-chain well-posedness.

## A quantitative collision bound

The previous estimate can be sharpened. Conditional on \(h_j=h\),

\[
|g_j|=\sqrt{e^h-1},\qquad
\mathbb E\bigl[|\mathcal F_{j-1}|+|\mathcal F_j|\mid h_j=h\bigr]
\leq\frac{2\sqrt{e^h-1}}\xi.
\tag{12}
\]

Choose a smooth increasing cutoff that is zero below \(R-1\), one above \(R\), and has bounded derivative supported in that band. Its total positive variation bounds the event of reaching \(R\). Applying the chain rule and then stationarity, the flux contribution is bounded by

\[
\frac{CT}\xi\int_{R-1}^R
\sqrt{e^h-1}\,e^{-h}\,dh
\leq\frac{CT}\xi e^{-R/2}.
\]

The initial-band probability is \(e^{-(R-1)}\). Thus, for \(R\geq1\),

\[
\boxed{
\mathbb P\!\left(\sup_{0\leq\tau\leq T}h_j(\tau)\geq R\right)
\leq C(1+T/\xi)e^{-R/2}.
}
\tag{13}
\]

For example, a dyadic-time Borel–Cantelli argument gives an almost-sure logarithmic upper bound on the maximal local bond energy over long intervals, with any coefficient larger than two. This controls local singular excursions. It supplies no uniform Lipschitz constant over the infinite index chain and does not by itself prove uniqueness among all critical infinite-chain solutions.

## A long-scale auxiliary spin estimate

Let \(f\) be a smooth compactly supported index profile and define one normalized component packet

\[
F_N=\frac1{\sqrt N}\sum_j f(j/N)n_j^\alpha.
\]

Its generator is the boundary-difference current

\[
\mathsf A_\xi F_N
=\frac1{\xi\sqrt N}
\sum_j\bigl[f(j/N)-f((j+1)/N)\bigr]g_j^\alpha.
\tag{14}
\]

At each fixed time, \(g_j\) is a martingale difference in the index filtration: conditional on spins through \(n_j\), averaging the next independent uniform spin makes its tangent direction vanish. For \(3/2\leq p<2\), the scalar martingale type-\(p\) inequality and (6) give

\[
\boxed{
\|\mathsf A_\xi F_N\|_p^p
\leq\frac{C_f}{2-p}\,\xi^{-p}N^{1-3p/2}.
}
\tag{15}
\]

The martingale inequality follows by expanding \(|x+y|^p\), dropping its conditional linear term, and bounding the remainder by \(C|y|^p\), with a constant uniform for \(p\in[3/2,2]\). The coefficient sum in (14) is \(O(N^{1-p})\), which gives the power of \(N\) in (15).

The time evolution is an \(L^p\) isometry, so

\[
\|G_\xi(\tau)F_N-F_N\|_p
\leq |\tau|\,\|\mathsf A_\xi F_N\|_p.
\tag{16}
\]

Choose \(p_N=2-1/\log N\). For every \(\varepsilon>0\), (15)–(16) imply that the increment tends to zero uniformly for

\[
|\tau|\leq\frac{\xi N}{(\log N)^{1/2+\varepsilon}}.
\]

The packet's static fourth moment is bounded uniformly in \(N\), by independence and boundedness of the spins. Interpolation therefore upgrades this conclusion to

\[
\boxed{
\sup_{|\tau|\leq \xi N/(\log N)^{1/2+\varepsilon}}
\|G_\xi(\tau)F_N-F_N\|_2\longrightarrow0.
}
\tag{17}
\]

Its norm tends to \(\|f\|_2/\sqrt3\). For instance, with
\(z_N=(\log N)^{1/2+2\varepsilon}/(\xi N)\), the auxiliary packet resolvent satisfies

\[
\boxed{
z_N\langle F_N,(z_N-\mathsf A_\xi)^{-1}F_N\rangle
\longrightarrow\frac13\int f^2.
}
\tag{18}
\]

To obtain (18), split the Laplace integral at the time in (17). The first part is frozen, while the remaining part is bounded by its exponentially small Laplace weight. This gives actual low-frequency information for long auxiliary-index packets. It does not reach the slower \(N^{3/2}\) transport time suggested by KPZ, and it does not identify those packets with physical-space spin packets.

## A finite-block commutation obstruction

The sequential spatial Markov generator and the auxiliary time generator should not be identified after deleting boundary terms. There is already an exact two-spin counterexample.

At \(\xi=1\), let \(L_2\) be the two-step spatial generator from [the sequential source note](sequential-carrier-source.md), put \(w=n_1\cdot n_2\), and let

\[
g=\frac{n_1\times n_2}{1+w}.
\]

The open two-spin time generator has
\(A_2n_1=g\), \(A_2n_2=-g\), and \(A_2w=0\). The spatial formulas give

\[
L_2g=-g,\qquad
L_2n_1=-n_1,\qquad
L_2n_2=2n_1-(1+2w)n_2.
\]

Consequently, pointwise away from the antipodal set,

\[
\boxed{
[L_2,A_2]n_1=0,
\qquad
[L_2,A_2]n_2=-2n_1\times n_2.
}
\tag{19}
\]

The current \(g\) is not an \(L^2\) vector, so (19) is an algebraic generator identity on nonsingular test regions rather than a commutator theorem for closed \(L^2\) operators. It nevertheless rules out treating the finite open compression as commuting. A full compatibility or memory reduction must retain the omitted auxiliary boundary terms.

## Scope of the reduction

Equation (1) is an exact local infinite system obeyed by the trajectories selected by the original Gaussian-noise flow. The construction proves existence of that stationary solution at the critical independent-spin state and gives the collision estimate (13). It does not prove that the same-cut bi-infinite spin sequence alone determines the complete input noise, or that every critical infinite-chain solution with that initial sequence is unique. Those are separate factor/completeness questions.

The physical spatial field can be reconstructed from suitable spatial carrier paths, and the two coordinates are tied by (8). A physical spin resolvent still needs that reconstruction and its residual information; the auxiliary index cannot simply be substituted for physical distance. The exact lattice equation, its local energy control, and the auxiliary packet estimate (18) provide a concrete dynamical representation on which a further physical-space memory estimate can be based. They do not establish the stationary KPZ profile of either model.
