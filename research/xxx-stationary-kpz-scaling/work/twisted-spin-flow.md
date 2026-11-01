# A spatial twist and a stationary local spin flow

Date: 2026-11-01. Status: exact coordinate construction and equilibrium current calculation, not independently reviewed. No numerical computation was performed.

The local scalar norming density is one component of a specified local spin flow after a spatial gauge transformation and a common rotating frame. The resulting flow combines the Ishimori current with a chiral vector current. It preserves the iid sphere state and has an explicit current in every finite-ring product magnetic state. This retains the orientation behind the scalar density, rather than replacing its spatial current residual by temporal noise.

The construction does not determine either flow's long-time spin profile. In particular the change of spin frame is nonlocal in space and time; its autocorrelation cannot be substituted for the original physical-spin autocorrelation.

## Spatial twist group

For $\theta\in\mathbb R$, let

\[
C_\theta(n)=\cos(\theta/2)I-i\sin(\theta/2)n\cdot\sigma.
\]

Given a bilateral spin configuration, define $U_0^\theta=I$ and, in both directions,

\[
U_{j+1}^\theta=C_\theta(n_j)U_j^\theta,
\qquad
(D_\theta n)_j\cdot\sigma
=(U_j^\theta)^\dagger(n_j\cdot\sigma)U_j^\theta.
\tag{1}
\]

Each coordinate uses only a finite interval between $j$ and the reference cut. Although the spinor matrices are $4\pi$-periodic, their adjoint action in (1) is $2\pi$-periodic. The transformations form a group:

\[
\boxed{D_\phi D_\theta=D_{\theta+\phi},\qquad
D_0=I,\qquad D_\theta^{-1}=D_{-\theta}.}
\tag{2}
\]

To prove this, put $q=D_\theta n$ and use

\[
U_j^{\theta+\phi}(n)
=U_j^\theta(n)U_j^\phi(q).
\tag{3}
\]

At $j=0$ this is immediate. The recurrence follows because the two rotations about $n_j$ commute and
$C_\phi(q_j)=(U_j^\theta)^\dagger C_\phi(n_j)U_j^\theta$. The same recurrence proves (3) for negative indices. Substitution proves (2).

The transformation preserves the product uniform sphere measure. On the nonnegative half-chain this is the triangular fresh-spin argument: conditional on the preceding spins, the next spin is rotated by a fixed orthogonal matrix. On the negative half-chain use the inverse recurrence. The rotation by $C_\theta(n_j)$ leaves its own spin unchanged, so the transformed negative-index spin is a rotation of the fresh $n_j$ depending only on the sites closer to the reference cut. The two arguments together prove the product law for every finite window.

It also preserves each adjacent scalar product exactly:

\[
\boxed{(D_\theta n)_j\cdot(D_\theta n)_{j+1}
=n_j\cdot n_{j+1}.}
\tag{4}
\]

Indeed the additional rotation between the two frames is about $n_j$. Thus the twist retains each logarithmic bond energy, not just its equilibrium mean. It need not preserve a periodic closing condition: a finite-ring twist generally has a nontrivial terminal holonomy. No periodic conjugacy is asserted.

There is an exact transformation of the full complex spectral label. Put $c=\cos(\theta/2)$, $s=\sin(\theta/2)$ and $L_z(n)=zI+i n\cdot\sigma$. Direct multiplication gives

\[
\boxed{
(U_{j+1}^\theta)^\dagger L_z(n_j)U_j^\theta
=(c+s z)L_{\phi_\theta(z)}((D_\theta n)_j),
\qquad
\phi_\theta(z)=\frac{c z-s}{s z+c}.
}
\tag{4a}
\]

This real Möbius transformation preserves the upper half-plane, fixes the physical rank-one label $i$, and satisfies $\phi_\theta'(i)=e^{-i\theta}$. The endpoint gauges are unitary, so the future stable projective direction at a nonreal label transforms by the same gauge. This identifies the spatial carrier label exactly. Passing the relation to a full temporal Bäcklund conjugacy also requires its cut-frame rotation; that additional step is not suppressed here.

## The local flow after removal of the common frame

Let the original selected stationary Ishimori flow have coefficient $\kappa>0$:

\[
\dot n_j=\kappa(G_{j+1}-G_j),
\qquad
G_j=\frac{n_{j-1}\times n_j}{1+n_{j-1}\cdot n_j}.
\tag{5}
\]

For $\theta\in(0,2\pi)$, set $\lambda=\cot(\theta/2)$ and use the exact temporal Lax connection

\[
B_j=i b_j\cdot\sigma,
\qquad
b_j=\frac\kappa{1+\lambda^2}
\frac{n_{j-1}+n_j-\lambda(n_{j-1}\times n_j)}
{1+n_{j-1}\cdot n_j}.
\tag{6}
\]

As derived in [the covariant time law](transported-source-time-law.md),

\[
\dot U_j^\theta=B_jU_j^\theta-U_j^\theta B_0.
\tag{7}
\]

Let $V(t)\in\mathrm{SU}(2)$ solve $\dot V=B_0(t)V$, $V(0)=I$, and define the spin in the moving frame by

\[
q_j(t)\cdot\sigma
=V(t)^\dagger(U_j^\theta(t))^\dagger
(n_j(t)\cdot\sigma)U_j^\theta(t)V(t).
\tag{8}
\]

All coefficients are pathwise integrable on finite time intervals. This follows directly from the selected flow's local noncollision property, or from the stationary $L^p$, $p<2$, bound on (6). Equation (8) therefore defines a global local-coordinate path.

The exact local equation is

\[
\boxed{
\dot q_j=\mathcal J_j^\theta(q)-\mathcal J_{j+1}^\theta(q),
\qquad
\mathcal J_j^\theta(q)
=\kappa\frac{
\sin\theta(q_{j-1}+q_j)-\cos\theta(q_{j-1}\times q_j)}
{1+q_{j-1}\cdot q_j}.
}
\tag{9}
\]

Here is a direct derivation that fixes both signs. First put $\widetilde q=D_\theta n$ without $V$. Its left bond, expressed in the frame $U_j^\theta$, is the ordinary bond of $\widetilde q_{j-1},\widetilde q_j$, whereas its right cross-product current is rotated through $\theta$ about $\widetilde q_j$. Differentiating (1) gives

\[
\dot{\widetilde q}_j+2b_0\times\widetilde q_j
=\kappa\operatorname{Rot}_{\widetilde q_j}(\theta)
\frac{\widetilde q_j\times\widetilde q_{j+1}}{d_{j+1}}
-\kappa\frac{\widetilde q_{j-1}\times\widetilde q_j}{d_j}
+2\widetilde b_j\times\widetilde q_j,
\tag{10}
\]

with $d_j=1+\widetilde q_{j-1}\cdot\widetilde q_j$ and $\widetilde b_j$ given by (6) in these spins. Use

\[
\cos\theta=\frac{\lambda^2-1}{1+\lambda^2},
\qquad \sin\theta=\frac{2\lambda}{1+\lambda^2},
\]

and the tangent identity

\[
\frac{q_{j-1}-(q_{j-1}\cdot q_j)q_j}{d_j}
-\frac{q_{j+1}-(q_j\cdot q_{j+1})q_j}{d_{j+1}}
=\frac{q_{j-1}+q_j}{d_j}
-\frac{q_j+q_{j+1}}{d_{j+1}}.
\]

Equation (10) becomes (9) plus the common rotation. Conjugating by $V$ in (8) cancels that rotation and proves (9). At $\theta=0$ equation (9) is the original flow, and at $\theta=\pi$ it reverses the Ishimori clock.

## A selected stationary group

The construction gives a deterministic flow on the initial $q$ configuration. Given $q(0)$, choose $n(0)=D_{-\theta}q(0)$, apply the established selected original flow, and then (8). Restarting at any intermediate time gives the same continuation: the original dynamics and the twist are equivariant under a common rotation, and uniqueness of the finite-dimensional frame equation supplies the required rotation cocycle. Thus the maps compose as a group. No general uniqueness theorem for all infinite-chain solutions of (9) is needed.

Its product-uniform stationarity can be proved without assuming that a path-dependent rotation preserves a product measure. Enlarge the initial state by an independent Haar frame $V(0)$. The extended system consisting of the original selected spin flow and $\dot V=B_0V$ preserves the product of the spin law and Haar measure: conditional on the entire spin path, the frame is multiplied by a prescribed unitary matrix. The map $(n,V)\mapsto\operatorname{Ad}(V^\dagger)D_\theta n$ pushes this product measure to the iid sphere law. Equivariance makes the future image depend only on that initial image, as in the preceding restart argument. It is therefore a deterministic stationary factor of the extended system, and its evolution is (9).

Changing the spatial reference cut changes the anchored twist by a common rotation. The same equivariance and frame argument gives translation covariance of the selected process. The construction retains each bond angle by (4), so noncollision and continuity of every local coordinate are inherited from the original selected path.

## The marked scalar density is an ordinary component

Choose an independent uniform initial direction $m_0(0)$ and evolve it by the connection $B_0$. Propagate it spatially by the unitary factors $C_\theta(n_j)$:

\[
m_j(t)\cdot\sigma
=U_j^\theta(t)V(t)(m_0(0)\cdot\sigma)
V(t)^\dagger(U_j^\theta(t))^\dagger.
\tag{11}
\]

Then

\[
\boxed{n_j(t)\cdot m_j(t)=q_j(t)\cdot m_0(0).}
\tag{12}
\]

Thus the stationary one-parameter cocycle extension of [the norming-density current](norming-density-current.md) is an actual spin component of (9), after an independent initial global rotation. Its scalar continuity current is the corresponding component of $\mathcal J_j^\theta$.

This identifies the deterministic dynamics behind that marked local law. It does not make directions at different spectral parameters independent, nor identify the finite-volume pole-weighted temporal measure with an arbitrary independent mark. The finite-ring norming identities and their thermodynamic one-time law remain distinct statements unless a marked path-limit comparison is proved.

## Finite-ring conservation and stationary magnetic state

Equation (9), considered directly with periodic indices, has a complete smooth flow whenever no adjacent pair is antipodal. It conserves total spin by telescoping and conserves

\[
\mathcal E(q)=-\sum_j\log\frac{1+q_j\cdot q_{j+1}}2.
\tag{13}
\]

For the chiral part, put $L_j=\nabla_{q_j}\log d_j$ and $R_j=\nabla_{q_j}\log d_{j+1}$, where the gradients are tangent to the sphere. Its velocity is $L_j-R_j$. The derivative of (13) is proportional to

\[
-\sum_j(L_j+R_j)\cdot(L_j-R_j)
=-\sum_j(|L_j|^2-|R_j|^2)=0,
\]

because the two endpoint tangent gradients of each bond have equal squared norm. The Ishimori part conserves the same energy by its spin Hamiltonian form. Each summand in (13) is nonnegative, so finite conserved total energy bounds every bond denominator below and gives completeness.

The chiral vector field has zero product-sphere divergence. Indeed

\[
\Delta_{S^2}\log(1+p\cdot q)=-1
\quad(q\ne-p),
\]

so its two bond contributions have canceling divergence at every site. The Ishimori part is divergence free as well. Together with conservation of total spin, this proves invariance on every finite ring of every product magnetic state

\[
\boxed{d\mu_h(q)=\prod_j
\frac{h}{4\pi\sinh h}e^{h q_j^z}\,d\Omega(q_j),}
\tag{14}
\]

with the continuous uniform limit at $h=0$. Here $d\Omega$ has mass $4\pi$. This finite-ring statement does not assert an infinite-volume biased version of the selected critical flow.

## Exact equilibrium current curve

Under (14), the single-site mean and susceptibility are

\[
m(h)=\coth h-\frac1h,
\qquad
\chi(h)=m'(h)=\frac1{h^2}-\operatorname{csch}^2h.
\tag{15}
\]

Exchange symmetry of two independent neighboring spins makes their mean cross-product current vanish. Their chiral current is integrable, and its exact mean is

\[
\boxed{
j_\theta(h):=\mathbb E_h[(\mathcal J_j^\theta)^z]
=\kappa\sin\theta\bigl[\coth h-h\operatorname{csch}^2h\bigr]
=\kappa\sin\theta[m(h)+h\chi(h)].
}
\tag{16}
\]

To evaluate it, let $S=p+q=r\omega$ for two independent unbiased spins. Its radial density is $r/2$ on $[0,2]$, its direction is uniform, and $1+p\cdot q=r^2/2$. The magnetic tilt is $e^{hS_z}$ and its partition factor is $(\sinh h/h)^2$. Consequently

\[
\mathbb E_h\frac{p_z+q_z}{1+p\cdot q}
=\frac1{(\sinh h/h)^2}
\int_0^2\frac{d}{dx}\left.\frac{\sinh x}{x}\right|_{x=hr}dr
=\coth h-h\operatorname{csch}^2h,
\]

which proves (16). The apparent singularity at $h=0$ is removable.

Writing this curve in terms of its mean magnetization gives

\[
\boxed{j_\theta(m)
=\kappa\sin\theta\left(2m-\frac65m^3+O(m^5)\right).}
\tag{17}
\]

The zero-field differential current coefficient is therefore $2\kappa\sin\theta=4\kappa\lambda/(1+\lambda^2)$. It is twice the coefficient of the preceding-density term in the conditional current decomposition; both same-site and preceding-site contacts contribute. This is an exact equilibrium coefficient, not a proved Euler limit or a KPZ self-coupling. In particular the quadratic term vanishes by spin-reversal symmetry.

## Remaining dynamical question

The spatial twist turns the marked scalar density into a component of a local stationary vector flow. It supplies an oriented microscopic family with an exact current curve and a natural small angle $\theta\sim2/\lambda$. It does not justify replacing the marked current residual by noise or discarding the common frame when returning to the physical spin.

At the giant-label scale, the chiral perturbation is small while its accumulated drift can be order one on the cubic clock. The [hierarchy calculation](twist-hierarchy.md) identifies the chiral field as the phase Hamiltonian of the finite-ring rank-one trace, constructs commuting critical groups, and proves that the rotating-frame realization here equals their mixed flow:

\[
G_\theta^{\rm twist}(t)
=G_A(\kappa t\cos\theta)G_B(\kappa t\sin\theta).
\tag{18}
\]

The proof retains the configuration-dependent common rotation in the exact Bäcklund conjugacy, identifies the rotation-invariant quotient dynamics, and lifts that equality through the actual local spin equation. It also identifies the ordinary periodic mixed-flow limit with this selection. This does not make $G_B$ a spatial translation. A Galilean or resolvent comparison for the original physical spin still requires control of the spatial and temporal frame. The positive long-time spin response and the original quantum KPZ conjecture remain unresolved.
