# Positive current-pulse energy at incoming scattering flux

Date: 2026-11-01. Status: analytic coarea and stopped-pulse estimate for the actual selected chiral chain, not independently reviewed. No numerical computation was performed.

Sampling an antipodal encounter at an incoming strip crossing improves its residence tail compared with sampling a random equilibrium point inside the strip. The incoming flux carries a factor proportional to the longitudinal speed. For the actual moving-exterior chain, the resulting normalized incoming residence tail is $O(T^{-2})$ up to rescaled time $T\leq c\epsilon^{-1/2}$. Consequently a stopped vector-current pulse has second moment $O(\log(e+T))$ under that incoming law, and its unnormalized positive energy per unit stationary flux is

\[
\boxed{
\int |I_{\epsilon,T}|^2\,d\nu_{\epsilon}^{\rm strip}
\leq C\epsilon\log(e+T),
\qquad 1\leq T\leq c\epsilon^{-1/2}.
}
\tag{1}
\]

Other boundary faces have total incoming flux $O(\epsilon^2)$ and contribute at most $C\epsilon^2T^2$ to the same truncated pulse energy. These statements retain the actual coarea entry measure; they assume neither independent encounters nor fresh exterior spins at entrance. The exit boundary term, encounters lasting beyond the horizon, and correlations between subsequent pulses remain unresolved.

## Domain adapted to the fast invariant

Use the stationary selected chiral flow and the variables from [the stopped-encounter estimate](stopped-chiral-current.md):

\[
p=n_{-1},\quad u=n_0,\quad v=n_1,\quad w=n_2,
\qquad u+v=\epsilon Q,\qquad t=\epsilon\tau,
\]

\[
\pi=Q-(u\cdot Q)u,
\qquad \zeta=x+iy=Z_{p,w}(u),\qquad
P_i=\pi\cdot\partial_i u.
\tag{2}
\]

Set

\[
c_{p,w}=\frac2{1+p\cdot w},\qquad
F(u)=(1+p\cdot u)(1-w\cdot u),\qquad
K=\frac{|P|^2}{c_{p,w}}.
\tag{3}
\]

The cylinder metric satisfies $ds_{S^2}^2=c_{p,w}F(u)(dx^2+dy^2)$, so $|\pi|^2=K/F(u)$.

Choose a compact exterior parameter domain $\mathcal P$ in one smooth puncture chart, bounded away from $p=-w$, and fixed constants $L>0$, $0<K_-<K_+<\infty$, and $0<b<2$. Let the exterior event $\mathcal E$ impose $(p,w)\in\mathcal P$ and

\[
1+n_{-2}\cdot p>b,
\qquad 1+w\cdot n_3>b.
\tag{4}
\]

The parameter domain can be chosen piecewise smooth, with positive product-sphere measure. Define the local scattering domain

\[
\mathcal D_\epsilon
=\{|x|<L,\ K_-<K<K_+,\ \mathcal E\}
\tag{5}
\]

on the small antipodal branch. The full $y$ circle and all momentum directions are included.

The compact parameter and strip restrictions bound $F$ below. Hence $|\pi|$ stays in a fixed annulus, and the two central-adjacent denominators $1+p\cdot u$ and $1+v\cdot w$ are bounded below for sufficiently small $\epsilon$. They need not be additional active boundary faces. The other denominators needed to bound $p$ and $w$ are precisely (4).

Using $K$, rather than a separate $|\pi|$ cutoff, matters for the flux calculation: $K$ is invariant under the fast limiting translation. A generic tangent-radius boundary, or an independently active central-adjacent denominator boundary, could have a fast normal velocity and would not automatically belong to the $O(\epsilon^2)$ boundary class below.

Let $\sigma_\epsilon$ be the first exit time from (5) measured in $\tau$. At an incoming boundary point, use the first subsequent exit; corners and tangencies can be omitted from the coarea flux. The truncated pulse is

\[
I_{\epsilon,T}
=\int_0^{\epsilon(\sigma_\epsilon\wedge T)}g_0(t)\,dt,
\qquad
g_0=\frac{n_0\times n_1}{1+n_0\cdot n_1}.
\tag{6}
\]

All estimates below concern this actual stopped flow.

## Exact equilibrium density in moving coordinates

Condition on the spins outside the central pair. On the antipodal branch,

\[
v=-\sqrt{1-\epsilon^2|\pi|^2}\,u+\epsilon\pi.
\]

The area element for $v$ is therefore $\epsilon^2(1-\epsilon^2|\pi|^2)^{-1/2}d^2\pi$. The canonical coordinate change satisfies $d\Omega(u)\,d^2\pi=dx\,dy\,d^2P$: the round area factor and the cotangent-fiber factor cancel. The normalized product-sphere measure consequently has the exact local form

\[
\boxed{
d\mu
=\frac{\epsilon^2c_{p,w}}{32\pi^2}
J_\epsilon\,dx\,dy\,dK\,d\psi\,d\mu_{\rm ext},
\qquad
J_\epsilon=\left(1-\frac{\epsilon^2K}{F(u)}\right)^{-1/2},
}
\tag{7}
\]

where $P=\sqrt{c_{p,w}K}(\cos\psi,\sin\psi)$. The external measure is the original product measure. Although the chart depends on $p,w$, these variables are retained as exterior coordinates, so the full Jacobian is triangular and (7) remains the conditional pair Jacobian.

Uniformly on the closure of (5), $J_\epsilon=1+O(\epsilon^2)$ and it is independent of $\psi$. Thus the direction is uniform in the equilibrium volume measure, but it will not be uniform at an incoming crossing.

## Actual incoming strip measure

The moving-coordinate estimate in [the stopped-encounter note](stopped-chiral-current.md) gives

\[
P_\tau=O(\epsilon),\qquad
\zeta_\tau=-\frac{2\kappa(P_x+iP_y)}{|P|^2}+O(\epsilon).
\]

In physical time, in particular,

\[
\dot x=\epsilon^{-1}V_x(P)+b_\epsilon,
\qquad
V_x(P)=-\frac{2\kappa\cos\psi}{\sqrt{c_{p,w}K}},
\qquad |b_\epsilon|\leq C.
\tag{8}
\]

For the face $x=sL$, $s\in\{-1,1\}$, the exact stationary inward coarea flux is the boundary density in (7), multiplied by $(-s\dot x)_+$. Therefore

\[
\boxed{
d\nu_{\epsilon,s}^{\rm strip}
=\frac{\epsilon c_{p,w}}{32\pi^2}J_\epsilon
[-sV_x(P)-\epsilon s b_\epsilon]_+
\,dy\,dK\,d\psi\,d\mu_{\rm ext}.
}
\tag{9}
\]

This formula defines the entry measure on the actual phase-space section. Equivalently, it is the mean counting intensity of inward transverse crossings under the stationary flow. It follows by coarea along trajectories and integration against the invariant state; no assertion that successive crossings are independent is involved.

The positive-part function is Lipschitz. On the compact parameter and $K$ ranges, (9) implies

\[
d\nu_{\epsilon,s}^{\rm strip}
\leq C\epsilon(|\cos\psi|+\epsilon)
\,dy\,dK\,d\psi\,d\mu_{\rm ext}.
\tag{10}
\]

Let $\nu_\epsilon^{\rm strip}$ denote the sum of the two faces. Its total mass is $\Theta(\epsilon)$. Indeed a fixed incoming angular sector with $|\cos\psi|\geq1/2$ gives the lower bound, and (10) gives the upper bound. With the full circle and $x$-independent exterior domain chosen in (5), the leading coefficient is explicit:

\[
\boxed{
\nu_\epsilon^{\rm strip}(1)
=\epsilon\frac{\kappa(\sqrt{K_+}-\sqrt{K_-})}{\pi}
\int_{\mathcal E}\sqrt{c_{p,w}}\,d\mu_{\rm ext}
+O(\epsilon^2).
}
\tag{11}
\]

The corresponding normalized incoming, or Palm, law is $\mathbb P_\epsilon^{\rm in}=\nu_\epsilon^{\rm strip}/\nu_\epsilon^{\rm strip}(1)$. Its angular density is weighted by the inward longitudinal speed, including the $O(\epsilon)$ correction in (9).

## Residence tail under entry flux

Before exit, the actual moving-cylinder comparison is

\[
|x(\tau)-x(0)-V_x(P(0))\tau|
\leq C\epsilon(\tau+\tau^2).
\tag{12}
\]

This holds when starting at an incoming strip face as well as in the interior. If $\sigma_\epsilon>T\geq1$, both endpoints remain in the closed strip, so survival implies

\[
|\cos\psi|\leq C(T^{-1}+\epsilon T)=:a_T.
\tag{13}
\]

Integrate this necessary condition against the actual entry density (10). For $0<a\leq1$, the circle measure of $|\cos\psi|\leq a$ is $O(a)$, while the integral of $|\cos\psi|$ on that set is $O(a^2)$. Dividing by the lower bound in (11) gives

\[
\boxed{
\mathbb P_\epsilon^{\rm in}(\sigma_\epsilon>T)
\leq C\min\left\{1,
(T^{-1}+\epsilon T)^2
+\epsilon(T^{-1}+\epsilon T)\right\}.
}
\tag{14}
\]

For any fixed $c<\infty$, this implies

\[
\boxed{
\mathbb P_\epsilon^{\rm in}(\sigma_\epsilon>T)
\leq C_cT^{-2},
\qquad 1\leq T\leq c\epsilon^{-1/2}.
}
\tag{15}
\]

The square in (14) is the flux gain over equilibrium sampling inside the domain. The near-resonant angular sector remains present; its inward flux is smaller. Exterior evolution may depend on the incoming direction, but only the deterministic survival implication (13) was used, so no conditional independence is required.

## Positive pulse moment

On (5), the exact current identity gives $|\epsilon g_0|\leq C$. Therefore

\[
|I_{\epsilon,T}|\leq C(T\wedge\sigma_\epsilon).
\]

The residence bound yields

\[
\mathbb E_\epsilon^{\rm in}(T\wedge\sigma_\epsilon)^2
=2\int_0^T s\,\mathbb P_\epsilon^{\rm in}(\sigma_\epsilon>s)\,ds
\leq C\log(e+T)
\tag{16}
\]

whenever $T\leq c\epsilon^{-1/2}$. Multiplying by the strip intensity (11) proves (1). More generally, direct integration of (14) gives an upper bound by

\[
C\left[
\log(e+T)+\epsilon T^2+\epsilon^2T^4
+\epsilon T+\epsilon^2T^3\right]
\]

for the normalized squared pulse. The shorter range in (1) is where all polynomial error terms stay bounded.

Equation (1) is a positive second-moment estimate for a complete first pulse up to exit or the prescribed horizon. It does not rely on cancellation between vector directions along a pulse or between different pulses. A positive Abel weight $\eta e^{-\eta t}$ in the pulse gives the immediate corresponding bound $C\eta^2\epsilon\log(e+T)$.

## Other boundary faces

The other active faces in (5) are the $K$ boundaries, the exterior parameter boundary, and the two outer-bond boundaries in (4). Their total incoming flux satisfies

\[
\boxed{\nu_\epsilon^{\rm other}(1)\leq C\epsilon^2.}
\tag{17}
\]

For the $K$ faces, $P_\tau=O(\epsilon)$ and $(p,w)_\tau=O(\epsilon)$ give $\dot K=O(1)$ in physical time. Their coarea density is $O(\epsilon^2)$ by (7). The exterior parameter faces similarly have bounded normal velocity, since the denominators needed for $\dot p,\dot w$ are regular in the domain.

At the outer-bond face $1+n_{-2}\cdot p=b$, its derivative can also contain the current on $(-3,-2)$. This current need not be pointwise bounded. Conditional on all retained coordinates, however, the spin at $-3$ is still fresh and uniform, and

\[
\mathbb E\left[\left|
\frac{n_{-3}+n_{-2}}{1+n_{-3}\cdot n_{-2}}
\right|\,\middle|\,n_{-2}\right]=2.
\]

The remaining contributions are bounded on the face. Its normal velocity thus has a uniform conditional first absolute moment. The sphere coarea density of $n_{-2}\cdot p$ at the fixed interior value $b-1$ is finite. Multiplication by the pair density $O(\epsilon^2)$ proves the same bound. The right outer-bond face is identical. This argument uses no bound on the probability of later exterior regularity.

For these entries use only $|I_{\epsilon,T}|\leq CT$. Then

\[
\boxed{
\int |I_{\epsilon,T}|^2\,d\nu_\epsilon^{\rm other}
\leq C\epsilon^2T^2.
}
\tag{18}
\]

Combining (1) and (18), the total incoming first-pulse energy is at most

\[
C[\epsilon\log(e+T)+\epsilon^2T^2]
\leq C_c\epsilon\log(e+T)
\quad\text{for }T\leq c\epsilon^{-1/2}.
\tag{19}
\]

The two classes of boundary have different mechanisms and have been kept separate; a fast active boundary must not be assigned the estimate (17) without checking its normal velocity.

## Summability and remaining return problem

For dyadic $\epsilon_n=2^{-n}$ and $T_n=\epsilon_n^{-a}$ with $0<a<1/2$, the positive incoming pulse energy in a fixed regular geometry class obeys

\[
\int |I_{\epsilon_n,T_n}|^2\,d\nu_{\epsilon_n}^{\rm in}
\leq C\epsilon_n\log(e/\epsilon_n).
\tag{20}
\]

Its sum over $n$ is finite. This is a sum of single-entry energies with their stationary crossing intensities. It is not the squared norm of a coherent sum of pulses. No decorrelation or independence follows from coarea, and overlapping scale domains can count the same physical encounter more than once.

The horizon remains essential: (14) controls the probability of $\sigma_\epsilon>T_n$, but does not bound the current accumulated after that horizon. At a genuine exit, the new state is distributed by an exit flux rather than by product equilibrium. A current singularity can be transferred to a neighboring bond, and later entries can retain memory of previous pulses. The present estimate supplies a positive input for a return-operator or repeated-encounter analysis, while leaving those boundary and correlation estimates open. It does not yet establish the full chiral filtered-current norm or the stationary KPZ profile.
