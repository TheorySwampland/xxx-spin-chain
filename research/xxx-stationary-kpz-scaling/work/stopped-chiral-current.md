# A positive current estimate for a stopped chiral encounter

Date: 2026-11-01. Status: analytic stopped-flow estimate for the actual selected chiral chain, not independently reviewed. No numerical computation was performed.

The flat-cylinder antipodal limit gives a quantitative estimate for an actual chain encounter, when the moving exterior spins and every exit condition are retained. Conditional on the retained bond position, radius, and exterior data, let $\sigma_\epsilon$ be the stopped rescaled lifetime defined below. Then, for $T\geq1$,

\[
\boxed{
\mathbb E\left|
\int_0^{\epsilon(T\wedge\sigma_\epsilon)}g_0(t)\,dt
\right|^2
\leq C(T+\epsilon T^3).
}
\tag{1}
\]

In particular, if $1\leq T\leq c\epsilon^{-1/2}$, the right side is $CT$. The corresponding average over the prescribed observation window, with the current killed after the first exit, satisfies

\[
\boxed{
\mathbb E\left|
\frac1{\epsilon T}
\int_0^{\epsilon(T\wedge\sigma_\epsilon)}g_0(t)\,dt
\right|^2
\leq\frac{C}{\epsilon^2T}.
}
\tag{2}
\]

The expectation here is over the initially uniform tangent direction of the nearly antiparallel pair. After including the $O(\epsilon^2)$ equilibrium probability of that initial current shell, (2) is $O(T^{-1})$. Thus shell-dependent first-encounter averages can have summable positive squared norm, even though the instantaneous current does not belong to $L^2$. The estimate concerns a killed encounter. It does not control the exit boundary term, a transferred singularity, or subsequent reentry, and therefore does not prove an $L^2$ bound for the full chiral Abel current.

## Actual coordinates and stopping region

Use the selected stationary chiral flow from [the commuting hierarchy](twist-hierarchy.md),

\[
\dot n_j=\kappa(a_{j-1}-a_j),\qquad
a_j=\frac{n_j+n_{j+1}}{1+n_j\cdot n_{j+1}}.
\]

At the central bond write

\[
p=n_{-1},\quad u=n_0,\quad v=n_1,\quad w=n_2,
\qquad u+v=\epsilon Q,\qquad t=\epsilon\tau.
\tag{3}
\]

The unit-spin constraint is exact:

\[
u\cdot Q=\frac{\epsilon|Q|^2}{2},
\qquad
\epsilon g_0=\frac{2u\times Q}{|Q|^2}.
\tag{4}
\]

Let $\pi=Q-(u\cdot Q)u$ be the tangent part. On the small branch relevant to an antipodal pair,

\[
Q=\pi+
\frac{1-\sqrt{1-\epsilon^2|\pi|^2}}{\epsilon}u
=\pi+\frac\epsilon2|\pi|^2u+O(\epsilon^3)
\tag{5}
\]

uniformly when $\pi$ stays in a fixed bounded annulus.

Choose one smooth parameter chart for the distinct punctures $-p,w$, and a compact parameter set $\mathcal P$ in that chart with $1+p\cdot w$ bounded below. For each $(p,w)\in\mathcal P$, use the cylindrical coordinate

\[
\zeta=x+iy=Z_{p,w}(u),\qquad y\pmod{2\pi},
\]

from [the solved antipodal model](antipodal-chiral-scattering.md). The round metric in this coordinate has the form $h_{p,w}(x,y)^2(dx^2+dy^2)$. On a fixed strip $|x|\leq L$ and the compact parameter set, this factor and its needed derivatives are bounded, and $h$ is bounded below. Define the actual moving-coordinate cotangent momentum by

\[
P_x=\pi\cdot\partial_xu,\qquad
P_y=\pi\cdot\partial_yu.
\tag{6}
\]

Fix an annulus $0<r_-<r_+<\infty$ and $b>0$. Stop at the first rescaled time $\sigma_\epsilon$ at which any of the following conditions fails:

* $(p,w)\in\mathcal P$ and $|x|<L$.
* $r_-<|\pi|<r_+$, with the small branch in (5).
* Each of the four noncentral bond denominators at $(-2,-1)$, $(-1,0)$, $(1,2)$, and $(2,3)$ exceeds $b$.

Initial data are taken in a fixed interior subset of this region. The two puncture denominators $1+p\cdot u$ and $1-w\cdot u$ are also bounded below uniformly on the selected strip and parameter set; they may equivalently be included as explicit stopping conditions. The adjacent actual denominator $1+v\cdot w$ is retained separately above.

These are local stopping conditions on the actual chain. No estimate on the probability that the exterior remains regular is assumed. An earlier exterior exit only shortens the encounter. The selected chain has classical local paths; the stopped equations therefore apply pathwise. The same argument applies uniformly to a finite ring containing these sites as distinct sites.

## Moving-cylinder comparison on a growing interval

The exact scaled central equations are

\[
u_\tau=-\frac{2\kappa Q}{|Q|^2}
+\epsilon\kappa\frac{p+u}{1+p\cdot u},
\]

\[
Q_\tau=\kappa\left[
\frac{p+u}{1+p\cdot u}
-\frac{v+w}{1+v\cdot w}\right].
\tag{7}
\]

Before the stopping time, the exterior endpoints obey

\[
|p_\tau|+|w_\tau|\leq C\epsilon,
\tag{8}
\]

directly from their chiral equations and the four retained denominator bounds. This needs no bounds on the velocities of $n_{-2}$ or $n_3$.

For fixed exterior parameters, the limiting central system is the solved cylinder translation with constant canonical momentum,

\[
P_\tau=0,\qquad
\zeta_\tau=V(P):=-\frac{2\kappa(P_x+iP_y)}{|P|^2}.
\tag{9}
\]

Equation (5) makes the actual scaled central vector field an $O(\epsilon)$ perturbation of that limiting field, uniformly on the stopped compact region, with the required first coordinate derivatives. The moving chart adds derivatives with respect to $(p,w)$ multiplied by (8), also $O(\epsilon)$. Consequently the actual stopped variables satisfy

\[
\boxed{|P_\tau|\leq C\epsilon,
\qquad |\zeta_\tau-V(P)|\leq C\epsilon.}
\tag{10}
\]

The strip and annulus bounds imply a fixed annulus for $P$, so $V$ is Lipschitz there and its speed is bounded above and below. Integration of (10) gives, for every $0\leq\tau<\sigma_\epsilon$,

\[
|P(\tau)-P(0)|\leq C\epsilon\tau,
\]

\[
\boxed{
|\zeta(\tau)-\zeta(0)-V(P(0))\tau|
\leq C\epsilon(\tau+\tau^2).
}
\tag{11}
\]

The imaginary coordinate in (11) is continuously lifted along the path; only its real part is needed below. Unlike a generic exponential Gronwall bound, (11) exploits the conserved momentum of the exact limiting translation. It remains an $o(1)$ comparison on stopped intervals $0\leq\tau\leq\epsilon^{-a}$ for every fixed $a<1/2$.

## Initial direction and actual residence bound

Under the iid sphere law, condition on $u(0)$, the central bond scalar product, and all spins outside the pair. The tangent direction of $v(0)$ about $u(0)$ is uniform. At fixed tangent radius $|\pi(0)|$, the conformal coordinate map in (6) changes it only by a rotation and scalar multiplication. Hence

\[
P(0)=|P(0)|(\cos\psi,\sin\psi),
\qquad \psi\ \text{uniform on }[0,2\pi).
\tag{12}
\]

The initial safety margins are chosen uniformly over this direction. In particular an initial lower bound for $1-w\cdot u$, together with small $\epsilon$ and a bounded $Q$, gives the required lower bound for $1+v\cdot w$ for every $\psi$. The initial exterior parameter and outer-bond conditions do not involve $\psi$. The constants below are uniform over the retained initial compact set and tangent radii in a fixed subannulus.

If $\sigma_\epsilon>T\geq1$, both $x(0)$ and $x(T)$ remain in the strip. Taking the real part of (11) therefore gives

\[
|V_x(P(0))|T\leq2L+C\epsilon(T+T^2).
\]

Since $|V(P(0))|\geq v_*>0$, survival forces

\[
|\cos\psi|\leq C(T^{-1}+\epsilon T).
\]

Use the elementary uniform-angle measure of this set. The actual stopped chain satisfies

\[
\boxed{
\mathbb P(\sigma_\epsilon>T\mid\text{retained initial data})
\leq C\min\{1,T^{-1}+\epsilon T\},
\qquad T\geq1.
}
\tag{13}
\]

No independence of the exterior motion and $\psi$ is used. Equation (13) follows from a deterministic implication on every surviving trajectory. It includes the near-angular resonant sector rather than deleting it, and any additional stopping exit improves the upper bound.

## Positive stopped-current estimate

The exact identity (4) and the annulus condition give $|\epsilon g_0|\leq C$ before exit. Therefore

\[
\left|\int_0^{\epsilon(T\wedge\sigma_\epsilon)}g_0(t)\,dt\right|
\leq C(T\wedge\sigma_\epsilon).
\tag{14}
\]

Using the residence bound,

\[
\begin{aligned}
\mathbb E(T\wedge\sigma_\epsilon)^2
&=2\int_0^T s\,\mathbb P(\sigma_\epsilon>s)\,ds\\
&\leq C(T+\epsilon T^3),\qquad T\geq1.
\end{aligned}
\tag{15}
\]

Equations (14)–(15) prove (1). This is a positive norm estimate; it does not require cancellation of different current directions. It uses escape from a finite strip to improve the naive $O(T^2)$ bound to $O(T)$ when $T\leq c\epsilon^{-1/2}$. Dividing by the prescribed window length squared proves (2).

The normalization in (2) is $\epsilon T$, not the random elapsed time $\epsilon(T\wedge\sigma_\epsilon)$. The source is set to zero after exit. Normalizing by the random stopped duration would remove the residence-time gain and is not covered by (2).

## Equilibrium shell and summable killed average

For definiteness take disjoint dyadic shells with $\epsilon_n=2^{-n}$ and

\[
E_n=\left\{\frac{\epsilon_n^2}{2}
\leq1+n_0\cdot n_1<2\epsilon_n^2\right\}.
\tag{16}
\]

Then $1\leq|Q(0)|<2$. Since the central bond denominator is uniform on $[0,2]$, $\mathbb P(E_n)=3\epsilon_n^2/4$. Impose also a retained initial compact set satisfying the uniform safety margins above. This can only reduce the shell probability, and the conditional tangent direction stays uniform because those margins were required for every direction.

Choose $T_n=\epsilon_n^{-a}$ for any fixed $0<a<1/2$, and define the shell-dependent killed average

\[
J_n=
\frac1{\epsilon_nT_n}
\int_0^{\epsilon_n(T_n\wedge\sigma_{\epsilon_n})}g_0(t)\,dt.
\tag{17}
\]

Integrating (2) over the retained data gives

\[
\boxed{
\mathbb E[\mathbf1_{E_n\cap\mathrm{good}}|J_n|^2]
\leq C/T_n=C\epsilon_n^a.
}
\tag{18}
\]

The initial shell events are disjoint, so the sum of these killed averages is in $L^2$ and its high-current tail obeys

\[
\boxed{
\left\|\sum_{n\geq N}\mathbf1_{E_n\cap\mathrm{good}}J_n\right\|_2^2
\leq C\epsilon_N^a.
}
\tag{19}
\]

This is an adaptive, first-encounter regularization of the singular current. Its observation windows depend on the initial current shell, and its stopping conditions depend on the actual trajectory. It is not a fixed linear convolution with the chiral group.

There is also a positive statement for the initial piece of an Abel integral with a single fixed $\eta>0$. Replacing the integrand in (1) by $\eta e^{-\eta t}g_0(t)$ can only improve the absolute bound (14), apart from the factor $\eta$. Thus

\[
\mathbb E\left[
\mathbf1_{E_n\cap\mathrm{good}}
\left|\eta\int_0^{\epsilon_n(T_n\wedge\sigma_{\epsilon_n})}
e^{-\eta t}g_0(t)\,dt\right|^2\right]
\leq C\eta^2\epsilon_n^{2-a}.
\tag{20}
\]

These initial stopped pieces are summable in $L^2$. Neither (19) nor (20) uses an unproved probability estimate for continued exterior regularity.

## Exit boundary and reentry

Let $\tau_* =\epsilon(T\wedge\sigma_\epsilon)$. The full $L^p$ Abel current, $1<p<2$, satisfies the pathwise splitting

\[
\eta\int_0^\infty e^{-\eta t}g_0(\Phi_B(t)n)\,dt
=\eta\int_0^{\tau_*}e^{-\eta t}g_0(\Phi_B(t)n)\,dt
+e^{-\eta\tau_*}
(Q_\eta^B g_0)(\Phi_B(\tau_*)n).
\tag{21}
\]

The first term is the quantity controlled here. The second is evaluated at a state-dependent exit time. Stationarity at deterministic times does not control its distribution, and the estimate does not show it belongs to $L^2$. A puncture exit can correspond to transfer of the large current to a neighboring bond; a horizon exit can retain a near-periodic trajectory. Later encounters can also return current to the original bond.

Accordingly this note extends the local model's finite-time comparison to a growing stopped interval and proves a positive first-encounter norm gain for the actual chain. It leaves the distribution after exit, successive-encounter memory, and the full chiral current response unresolved. Those are still required before using this mechanism in the commuting-flow gauge or the stationary KPZ limit.
