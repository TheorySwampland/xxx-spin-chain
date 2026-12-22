# The chiral flow near an antiparallel pair

Date: 2026-11-01. Status: analytic finite-ring singular limit and exact solution of its local limiting system, not independently reviewed. No numerical computation was performed.

The large instantaneous spin current has a concrete local dynamics after the exterior spins are retained. On the inverse-current time scale, a nearly antiparallel pair under the chiral flow converges to a geodesic system on a flat cylinder. Generic limiting trajectories leave any bounded cylindrical strip; a codimension-one family is periodic and carries a nonzero mean vector current. The exit time has an inverse-linear tail when the initial tangent direction is uniform. In this frozen-exterior limiting model, a positive Abel filter does regularize the divergent vector-current norm; the resonance contributes an explicit logarithmic loss.

This identifies both a possible fast cancellation mechanism and its resonant exception. The result is a controlled local limit on fixed rescaled time intervals. It does not bound the selected infinite-chain current resolvent, continue a singularity through successive bonds, or justify replacing the evolving exterior spins by a frozen environment for macroscopic times.

## Scaling at one bond

Use the selected hierarchy's chiral equation, or the same equation on a finite ring,

\[
\dot n_j=\kappa(a_{j-1}-a_j),\qquad
a_j=\frac{n_j+n_{j+1}}{1+n_j\cdot n_{j+1}},\qquad \kappa>0.
\tag{1}
\]

For a central pair write

\[
p=n_{-1},\quad u=n_0,\quad v=n_1,\quad w=n_2,
\qquad q=u+v=\epsilon Q,\qquad t=\epsilon\tau.
\tag{2}
\]

The unit-spin constraints give

\[
1+u\cdot v=\frac{\epsilon^2|Q|^2}{2},\qquad
u\cdot Q=\frac{\epsilon|Q|^2}{2}.
\tag{3}
\]

Thus a finite nonzero limit of $Q$ is tangent to the sphere at $u$. The central current and the exact scaled equations are

\[
\epsilon g_0=\frac{2u\times Q}{|Q|^2},\qquad
g_0=\frac{u\times v}{1+u\cdot v},
\tag{4}
\]

\[
\frac{du}{d\tau}
=-\frac{2\kappa Q}{|Q|^2}
+\epsilon\kappa\frac{p+u}{1+p\cdot u},
\qquad
\frac{dQ}{d\tau}
=\kappa\left[
\frac{p+u}{1+p\cdot u}
-\frac{v+w}{1+v\cdot w}\right].
\tag{5}
\]

No internal-pair approximation has been made in (3)–(5). In particular the exterior terms in the second equation are leading terms; deleting them would change the limiting dynamics.

Fix distinct punctures $-p\ne w$ and set

\[
F(u)=(1+p\cdot u)(1-w\cdot u).
\tag{6}
\]

On a compact region avoiding $Q=0$ and the two punctures, the limit of (5) is

\[
\boxed{
u_\tau=-\frac{2\kappa Q}{|Q|^2},\qquad
Q_\tau=\kappa\left[2u+\nabla_{S^2}\log F(u)\right],
\qquad u\cdot Q=0.
}
\tag{7}
\]

Indeed

\[
\frac{p+u}{1+p\cdot u}=u+\nabla_{S^2}\log(1+p\cdot u),
\]

\[
\frac{-u+w}{1-w\cdot u}=-u-\nabla_{S^2}\log(1-w\cdot u).
\]

These identities fix the sign of the potential in (7).

## Controlled finite-ring limit

Consider a fixed ring containing the displayed four sites and separate exterior neighbors. Take a family of initial conditions with $u_\epsilon\to u_*$, $Q_\epsilon\to Q_*\ne0$, $u_*\cdot Q_*=0$, and all other spins converging. Assume every noncentral initial bond is nonantipodal. Let the solution of (7) with the limiting exterior spins remain in a compact set with

\[
0<c\leq |Q|\leq C,\qquad
1+p\cdot u\geq c,\qquad1-w\cdot u\geq c
\tag{8}
\]

on $0\leq\tau\leq T$. Then the actual scaled central pair converges uniformly to (7) on this interval; the exterior spins converge uniformly to their fixed initial limits. If the initial convergence is $O(\epsilon)$, so is the error.

To prove this, use local coordinates for the constraint (3), for example by taking the tangent part of $Q$ and solving for its normal part. On the compact set (8), the exact scaled central vector field is its limiting smooth vector field plus $O(\epsilon)$, uniformly with its first derivatives. Every exterior spin has scaled derivative $O(\epsilon)$ as long as its noncentral denominators stay bounded below. The initially noncentral denominators not involving the pair remain bounded below by a first-exit argument; the two that do involve it are protected by (8) and continuous dependence. Gronwall on the resulting compact coordinate set proves the assertion. Ordinary completeness of the finite-ring chiral flow supplies the underlying trajectories.

The hypothesis is local in rescaled time. It permits every fixed $T$ along a limiting trajectory that stays away from the punctures, but its constants need not be uniform as $T\to\infty$. No conditional boundary estimate for an infinite iid chain is included in this statement.

## Hamiltonian and flat cylinder

Regard $Q$ as the cotangent vector at $u$ using the round sphere metric. The canonical cotangent equations of

\[
\boxed{\mathcal H_{p,w}(u,Q)=-\kappa\log\bigl(|Q|^2F(u)\bigr)}
\tag{9}
\]

are exactly (7). The normal term $2\kappa u$ enforces $u\cdot Q=0$. Consequently

\[
K=|Q|^2F(u)>0
\tag{10}
\]

is conserved. Since (9) is a function of the geodesic kinetic energy for

\[
ds^2=F(u)^{-1}ds_{S^2}^2,
\tag{11}
\]

the trajectories are geodesics of this metric, with a constant change of clock on each energy surface.

The metric is explicitly flat. Choose a stereographic coordinate $z$ in which both punctures have finite coordinates $a$ and $b$, for $-p$ and $w$ respectively. The chordal-distance identity gives

\[
F(u)=\frac{4|z-a|^2|z-b|^2}
{(1+|z|^2)^2(1+|a|^2)(1+|b|^2)},
\]

\[
ds^2=\frac{(1+|a|^2)(1+|b|^2)|dz|^2}
{|z-a|^2|z-b|^2}.
\tag{12}
\]

With

\[
\zeta=x+iy=\log\frac{z-a}{z-b},\qquad y\pmod{2\pi},
\]

equation (12) becomes

\[
\boxed{ds^2=c_{p,w}(dx^2+dy^2),\qquad
c_{p,w}=\frac{2}{1+p\cdot w}.}
\tag{13}
\]

The excluded case $p=-w$ has coincident punctures and a different coordinate limit. It has probability zero under independent uniform exterior spins, but constants in (13) are not uniform near it.

Let $P=(P_x,P_y)$ be the canonical momentum conjugate to $(x,y)$. Then $K=|P|^2/c_{p,w}$, and the exact solution is

\[
\boxed{
P(\tau)=P(0),\qquad
\zeta(\tau)=\zeta(0)-\frac{2\kappa(P_x+iP_y)}{|P|^2}\tau.
}
\tag{14}
\]

Thus retaining the two exterior spins turns the singular pair problem into an explicitly solvable two-puncture scattering problem.

## The perpendicular Ishimori time

The same scaling for the original equation $A n_j=\kappa(g_j-g_{j-1})$ gives, with the same frozen exterior spins,

\[
u_{\tau_A}=\frac{2\kappa u\times Q}{|Q|^2},\qquad
Q_{\tau_A}=\kappa u\times\nabla_{S^2}\log F(u).
\tag{14a}
\]

The central current cancels exactly from $A(u+v)$ before taking the limit. Together with (7), this yields

\[
u_{\tau_A}=-u\times u_{\tau_B}.
\tag{14b}
\]

Thus the joint fast-time sphere map is conformal and harmonic away from the punctures. In the same oriented cylindrical chart as above, the canonical momentum is constant under both times and

\[
\boxed{
\zeta(\tau_A,\tau_B)=\zeta(0,0)
+\frac{2\kappa}{|P|^2}
\left[i(P_x+iP_y)\tau_A-(P_x+iP_y)\tau_B\right].
}
\tag{14c}
\]

One direct check uses the round metric $ds_{S^2}^2=h^2(dx^2+dy^2)$, where $h^2=c_{p,w}F$. With the cotangent components $P=hQ$ in the local orthonormal frame, substituting (14a) cancels the derivatives of $h$ against the spin connection and gives $P_{\tau_A}=0$. The two coordinate velocities in (14c) are perpendicular and have equal length. This also proves commutation of the two limiting systems directly. The finite-ring comparison applies to either time, and to a compact joint-time rectangle on which the limiting trajectory satisfies (8).

For the central bond energy $e_0=\log[4/(\epsilon^2|Q|^2)]$, the nonconstant limiting part is $\log F(u)$. Since $\Delta_{S^2}\log F=-2$ away from the punctures, (14b) gives

\[
(\partial_{\tau_A}^2+\partial_{\tau_B}^2)\log F(u)
=-\frac{8\kappa^2}{|Q|^2}.
\tag{14d}
\]

This is the central singular term of the exact two-time energy equation, with both neighboring energies remaining finite. The identity is local and pathwise; it does not exchange an infinite equilibrium energy moment with differentiation.

## Current and resonant trajectory

Write the limiting rescaled vector current as

\[
\Gamma(\tau)=\frac{2u\times Q}{|Q|^2}
=-\kappa^{-1}u\times u_\tau.
\tag{15}
\]

If $P_x\ne0$, the coordinate $x$ tends to opposite ends of the cylinder as $\tau\to\pm\infty$. The spin approaches the two punctures. Its spherical path length is finite on each half-line: the inverse Möbius map has derivative decaying exponentially in $|x|$, whereas $y$ grows only linearly in $x$. Therefore

\[
\int_{\mathbb R}|\Gamma(\tau)|\,d\tau<\infty
\quad(P_x\ne0).
\tag{16}
\]

The constant can diverge as $P_x\to0$. Equation (16) concerns only the frozen-exterior limiting trajectory, including its formal approach to the punctures. The finite-ring comparison above does not remain uniform through that approach.

When $P_x=0$, the orbit has constant $x$ and is periodic. A circle of constant $x$ maps to an ordinary circle on $S^2$, with Euclidean radius $r>0$ and oriented unit normal $\hat d$. For one oriented period,

\[
\oint u\times du=2\pi r^2\hat d.
\tag{17}
\]

Consequently the period average of $\Gamma$ is nonzero. Its magnitude is $2\pi r^2/(\kappa T_{\rm per})$. Fast motion alone therefore does not force the vector current to average to zero: the exactly periodic angular orbit retains an oriented area current.

## A sharp residence-time tail in the local model

At fixed $u$ and $|Q|$, a uniform tangent direction for $Q$ becomes a uniform direction for $P$, because (13) is conformal. The speed in the cylinder is fixed,

\[
v=\frac{2\kappa}{|P|}.
\]

For the first exit time $T_L$ from the strip $|x-x(0)|<L$, (14) gives $T_L=L/(v|\cos\psi|)$, where $\psi$ is uniform on $[0,2\pi)$. Hence

\[
\boxed{
\mathbb P(T_L>T)
=\frac2\pi\arcsin\left(\min\left\{1,\frac{L}{vT}\right\}\right)
\sim\frac{2L}{\pi vT}.
}
\tag{18}
\]

The relevant uniform angular law is precisely the leading local conditional law of an iid pair approaching antiparallel alignment; the exterior spins are conditioned here. Equation (18) is a statement about that limiting local model, not a long-time exit law for the interacting chain.

## Positive current regularization in the limiting model

There is a useful quantitative statement for the limiting dynamics itself. Give $T^*(S^2\setminus\{-p,w\})$ its canonical, sigma-finite Liouville measure. In the cylinder coordinates this is

\[
d\mathfrak m=dx\,dy\,dP_x\,dP_y
=\frac{c_{p,w}}2\,dx\,dy\,dK\,d\psi.
\tag{19}
\]

It is invariant under the limiting chiral translation, and $K$ is invariant. Normalization constants in $y$ and $\psi$ can be included in the constants below. This is the invariant measure of the local limiting system; it is not a replacement for the full chain's probability measure.

Let $\mathcal V_\tau$ be this translation group and set $\mathcal Q_\eta=\eta(\eta-\mathcal B)^{-1}$. For fixed $K_0<\infty$, the source $\mathbf1_{0<K\leq K_0}\Gamma$ lies in every $L^p(\mathfrak m)$ with $1<p<2$, but not in $L^2(\mathfrak m)$. Nevertheless

\[
\boxed{
\mathcal Q_\eta[\mathbf1_{0<K\leq K_0}\Gamma]\in L^2(\mathfrak m)
\qquad(\eta>0).
}
\tag{20}
\]

Here is a positive Fourier proof that retains the resonant sector. Put

\[
h_x=-u\times\partial_xu,\qquad h_y=-u\times\partial_yu,
\qquad v_K=\frac{2\kappa}{\sqrt{c_{p,w}K}}.
\]

For fixed $p,w$, both $h_i$ are smooth and periodic in $y$, and decay exponentially as $x\to\pm\infty$, together with their derivatives. In particular they belong to $L^1\cap L^2$ on the cylinder. Up to an irrelevant overall sign,

\[
\Gamma=\frac{v_K}{\kappa}
(\cos\psi\,h_x+\sin\psi\,h_y).
\tag{21}
\]

Fourier transformation in $x\in\mathbb R$ and $y\in\mathbb R/(2\pi\mathbb Z)$ diagonalizes the actual translation group. Its frequency at mode $(k,m)$ is $v_K(k\cos\psi+m\sin\psi)$. Bound the squared source coefficient by $|\widehat h_x|^2+|\widehat h_y|^2$ and average the positive Abel multiplier in $\psi$:

\[
\frac1{2\pi}\int_0^{2\pi}
\frac{\eta^2\,d\psi}
{\eta^2+v_K^2(k\cos\psi+m\sin\psi)^2}
=\frac{\eta}{\sqrt{\eta^2+v_K^2(k^2+m^2)}}.
\tag{22}
\]

For $r=\eta/v_K\leq1$, the sum-integral of this multiplier against $|\widehat h_x|^2+|\widehat h_y|^2$ is bounded by $Cr\log(e+1/r)$. For $m\ne0$, use the bound $r$ and Plancherel. For $m=0$, split the $k$ integral into $|k|<r$, $r<|k|<1$, and $|k|>1$; bounded Fourier coefficients, followed by Plancherel in the last part, give respectively $O(r)$, $O(r\log(1/r))$, and $O(r)$. For $r>1$, ordinary contraction suffices. Consequently the squared filtered-current norm on each energy shell obeys

\[
\boxed{
\|\mathcal Q_\eta\Gamma\|_{K}^2
\leq\frac{Cv_K^2}{\kappa^2}
\min\left\{1,\frac{\eta}{v_K}
\log\left(e+\frac{v_K}{\eta}\right)\right\}.
}
\tag{23}
\]

The measure in this shell norm is $dx\,dy\,d\psi$. Near $K=0$ its upper bound is

\[
\frac{C_{p,w}\eta}{\kappa\sqrt K}
\log\left(e+\frac{C_{p,w}\kappa}{\eta\sqrt K}\right),
\tag{24}
\]

which is integrable in $K$. For $0<\eta\leq v_{K_0}$, integration gives the quantitative consequence

\[
\boxed{
\|\mathcal Q_\eta[\mathbf1_{0<K\leq K_0}\Gamma]\|_{L^2(\mathfrak m)}^2
\leq\frac{C_{p,w}\eta\sqrt{K_0}}\kappa
\left[1+\log\left(e+\frac{C_{p,w}\kappa}{\eta\sqrt{K_0}}\right)\right].
}
\tag{24a}
\]

The unfiltered shell norm instead equals a positive constant times $v_K^2/\kappa^2$, and its integral diverges logarithmically at zero. This proves (20). More formally, truncate to $K\geq\varepsilon$, use the unitary spectral calculation there, and let $\varepsilon\downarrow0$. Estimate (24) gives $L^2$ convergence; $L^p$ contraction identifies the result with the original Bochner Abel integral.

The logarithm in (23) is an upper bound, not an asserted sharp coefficient. It comes from the continuous longitudinal Fourier mode near zero together with the almost angular trajectories, rather than from deleting them. This proves actual vector-current smoothing in the local model with exterior parameters retained. It does not establish the same estimate for the full selected chain: the finite-ring scaling theorem is not uniform over the entire Abel time integral or over passages through the punctures.

## Consequence for the response problem

The adopted research-atlas-cache attempt proves the actual [finite-packet short-time cusp](https://github.com/TheorySwampland/research-atlas-cache/blob/e2eebb6e4c082f76f1e357648eac7e90867335c5/problem/0098-xxx-stationary-kpz-scaling/attempt/20261030-current-spectrum/work/critical-spin-cusp.md) and the [finite-cylinder domain obstruction](https://github.com/TheorySwampland/research-atlas-cache/blob/e2eebb6e4c082f76f1e357648eac7e90867335c5/problem/0098-xxx-stationary-kpz-scaling/attempt/20261030-current-spectrum/work/linear-current-gauge.md). Those are starting inputs, not results re-proved here. The present chiral scaling studies the next inverse-current time regime and retains its exterior-spin dependence explicitly.

It explains why two simpler arguments are insufficient. Isolating only the central chiral bond misses the leading exterior force in (7), while assuming uniform fast temporal cancellation misses the periodic current in (17) and the near-resonant tail in (18). A full response estimate must control the evolution of the exterior spins, the transfer of a large bond current toward a neighboring puncture, and the near-periodic sector. None of those global controls is supplied by this local limit. The physical filtered-current bound and the stationary KPZ profile remain open.
