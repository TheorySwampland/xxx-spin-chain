# A shrinking spectral source on a growing space-time box

Date: 2026-11-01. Status: analytic finite-ring transport and source-replacement estimates, not independently reviewed. No numerical computation was performed.

The actual local norming source in a shrinking angular band reconstructs the physical spin uniformly on a growing space-time box. The proof retains one initial spectral frame and transports it by the actual spatial and temporal Wilson lines. Its error is the static frame error plus the band width times the box diameter. For example, a band of width $L^{-1/3}$ reconstructs every spin with $|j|,|t|\leq L^{1/4}$ with an $L^p$ error of order $L^{-1/12}$, for every $p<2$.

There is also a distinct conclusion with no restriction on physical time or packet size: the source reconstructs the entire one-spin subspace in operator norm. Every normalized Fourier mode has source error $O((\log L/L)^{1/8})$, uniformly in momentum, and its temporal covariance and bounded temporal spectral tests share that error. Neither conclusion identifies the thermodynamic flow on a prescribed growing time scale. Independence of the initial spectral frame from the physical path on such a scale is not assumed or proved.

## Band and static input

Fix an interior angular center $\theta_0\in(0,2\pi)$ and a nonnegative $\phi\in C_c^\infty((-1,1))$ with $\int\phi=1$. For $\delta>0$ sufficiently small, use the actual periodic poles $\theta_a=2\operatorname{arccot}\lambda_a$ and their cut directions $m_{a,j}(t)$ to define

\[
b_{L,a}=\frac{2\pi}{L\delta}\phi\!\left(\frac{\theta_a-\theta_0}{\delta}\right),
\qquad
T_{L,j}(t)=\sum_a b_{L,a}m_{a,j}(t)m_{a,j}(t)^{\mathsf T},
\]
\[
Y_{L,j}(t)=3T_{L,j}(t)n_j(t),
\qquad W_L=\sum_a b_{L,a}.
\tag{1}
\]

The weights are conserved. Counting interlacing gives the deterministic bound

\[
|W_L-1|\leq\frac{2\pi\|\phi'\|_1}{L\delta}.
\tag{2}
\]

In particular all these frames and sources are uniformly bounded when $L\delta\geq1$. The [quantitative spectral-frame estimate](quantitative-spectral-frame.md) gives, uniformly for the center in a fixed compact interior set,

\[
\boxed{\epsilon_{L,\delta}^2:=
\mathbb E\|T_{L,0}(0)-I/3\|_F^2
\leq C\left[
\frac1{\sqrt L\delta}+\delta\sqrt{\log L}
+\frac1{(L\delta)^2}+\frac1L\right].}
\tag{3}
\]

No independence between $T_{L,0}(0)$ and the initial physical spins is needed below. The bound (3) is used directly on their actual joint ensemble.

## A common spatial and temporal transport

Put

\[
C_\theta(n)=\cos(\theta/2)I-i\sin(\theta/2)n\cdot\sigma.
\]

Let $S_{j,\theta}(t)$ be the product of these matrices from cut zero to cut $j$ at time $t$, with inverse products for negative $j$ and $S_{0,\theta}=I$. Since $\|\partial_\theta C_\theta\|=1/2$, the unitary telescoping bound is

\[
\|S_{j,\theta}(t)-S_{j,\theta_0}(t)\|
\leq\frac{|j|}{2}|\theta-\theta_0|.
\tag{4}
\]

At the reference pair $(n_{-1},n_0)$, set

\[
a_0=\frac{n_{-1}+n_0}{1+n_{-1}\cdot n_0},
\qquad
g_0=\frac{n_{-1}\times n_0}{1+n_{-1}\cdot n_0}.
\]

The actual temporal Wilson line is

\[
\dot V_\theta(t)=B_\theta(t)V_\theta(t),\qquad V_\theta(0)=I,
\]
\[
\boxed{B_\theta=i\kappa\left[
\sin^2(\theta/2)a_0-\frac{\sin\theta}{2}g_0
\right]\cdot\sigma.}
\tag{5}
\]

This is the physical cut connection of [the local spectral law](local-potapov-clock.md), rewritten using $\lambda=\cot(\theta/2)$. Its derivative satisfies the global angular bound

\[
\sup_\theta\|\partial_\theta B_\theta(t)\|
\leq\frac\kappa2(|a_0(t)|+|g_0(t)|).
\tag{6}
\]

Thus this transport estimate itself does not deteriorate near the ends of the angular interval. The static estimate (3) still requires the stated compact interior set.

Write

\[
\Lambda_T=\frac\kappa2\int_{-T}^{T}
(|a_0(s)|+|g_0(s)|)\,ds.
\]

Unitary Duhamel gives

\[
\sup_{|t|\leq T}\|V_\theta(t)-V_{\theta_0}(t)\|
\leq|\theta-\theta_0|\Lambda_T.
\tag{7}
\]

At every time the reference bond has its iid equilibrium distribution. Its denominator $d$ is uniform on $(0,2)$, while $|a_0|^2=2/d$ and $|g_0|^2=(2-d)/d$. Consequently

\[
\boxed{\|\Lambda_T\|_p\leq C_p\kappa T,
\qquad1\leq p<2,}
\tag{8}
\]

uniformly in the ring size. This uses stationarity and the integral norm inequality, not temporal mixing or a finite-propagation bound.

Define the central transport rotation

\[
O_j(t)=\operatorname{Ad}\bigl(S_{j,\theta_0}(t)V_{\theta_0}(t)\bigr)
\in\mathrm{SO}(3).
\tag{9}
\]

The exact spatial and temporal Lax identities transport each pole direction by the same expression at its own angle $\theta_a$. Equations (4) and (7), and Lipschitz continuity of the adjoint action, therefore imply the pathwise frame estimate

\[
\boxed{
\max_{|j|\leq J}\sup_{|t|\leq T}
\|T_{L,j}(t)-O_j(t)T_{L,0}(0)O_j(t)^{\mathsf T}\|
\leq C W_L\delta(J+\Lambda_T).}
\tag{10}
\]

Take $J<L/2$, so the displayed cuts use one centered interval of ring labels. The estimate has no union-bound loss in $J$: all cuts use the same initial frame, and (4) is deterministic along every trajectory.

## Growing space-time reconstruction

Because rotations preserve the identity matrix and matrix norm, $|n_j(t)|=1$ and (10) give

\[
\boxed{
\left\|\max_{|j|\leq J}\sup_{|t|\leq T}
|Y_{L,j}(t)-n_j(t)|\right\|_p
\leq C_p\left[\epsilon_{L,\delta}
+\delta(J+\kappa T)\right],\qquad1\leq p<2.}
\tag{11}
\]

The boundedness supplied by (2) also makes convergence in (11) convergence in every fixed finite moment, although the displayed rate is only claimed for $p<2$.

For a simple explicit choice, set $\delta=L^{-1/3}$ and $J+\kappa T\leq C L^{1/4}$. The static bound is $\epsilon_{L,\delta}=O(L^{-1/12})$, and hence

\[
\boxed{
\left\|\max_{|j|\leq J}\sup_{|t|\leq T}
|Y_{L,j}(t)-n_j(t)|\right\|_p
\leq C_pL^{-1/12}.}
\tag{12}
\]

More generally put $K_L=1+J_L+\kappa T_L$. If $K_L=o(\sqrt L)$, the explicit choice

\[
\delta_L=L^{-1/4}K_L^{-1/2}
\tag{13}
\]

has $\sqrt L\delta_L\to\infty$, $\delta_L\sqrt{\log L}\to0$ and $\delta_LK_L\to0$. Thus (11) vanishes for every such growing box. The estimates concern actual finite-ring spins and their spectral sources throughout the box; no replacement by an infinite-chain path occurs.

At the critical width $\delta=R/\sqrt L$ with fixed $R$, the static frame does not concentrate. Equation (10) nevertheless gives a nontrivial growing-time statement: throughout any box with $J+\kappa T=o(\sqrt L)$, the actual source is norm-close in $L^p$ to

\[
\boxed{\widehat Y_{L,j}(t)
=3O_j(t)T_{L,0}(0)O_j(t)^{\mathsf T}n_j(t).}
\tag{14}
\]

The marginal limit of the initial matrix is the Brownian spectral-frame integral in [the spectral-window source note](spectral-window-source.md), with profile $R^{-1}\phi(u/R)$. Formula (14) keeps its actual finite-ring coupling to the whole path. Replacing it by an independent limiting matrix on the growing time interval would require an additional argument.

## Source replacement for arbitrary time

Spatial and temporal stationarity give the simpler, stronger one-time statement

\[
\sup_{j,t}\|Y_{L,j}(t)-n_j(t)\|_2
\leq3\epsilon_{L,\delta}.
\tag{15}
\]

For a scalar packet on the ring, put

\[
X_h=\sqrt3\sum_jh_jn_j^z,
\qquad Z_h=\sqrt3\sum_jh_jY_{L,j}^z,
\qquad\|X_h\|_2=\|h\|_{\ell^2},
\]

Let $\mathcal E_{L,\delta}^2$ denote the expression inside the right-hand brackets in (3). The full-label packet estimate in [the quantitative frame note](quantitative-spectral-frame.md) improves the direct sitewise triangle inequality to

\[
\boxed{\|Z_h-X_h\|_2
\leq C\mathcal E_{L,\delta}\|h\|_{\ell^2}
\quad\text{for every }h\in\mathbb C^L.}
\tag{16}
\]

The argument keeps the label-dependent spatial rotation. On an arc of length $q\leq L/4$, its packet tensor is

\[
K_h(\theta)=\sum_{j<q}h_j
(O_{j,\theta}^{\mathsf T}n_j)(O_{j,\theta}^{\mathsf T}e_z)^{\mathsf T},
\]

where $O_{j,\theta}=\operatorname{Ad}S_{j,\theta}(0)$. Both $K_h$ and its label derivative are predictable martingale sums. They satisfy $\|K_h\|_2=\|h\|_{\ell^2}$, $\|K_h\|_4\leq C\|h\|_{\ell^2}$, and $\|\partial_\theta K_h\|_2\leq C\sqrt q\|h\|_{\ell^2}$. The uniform conditional two-angle covariance controls the continuum spectral integral paired with this tensor. For the actual-pole quadrature, keeping the random prefix moment gives the derivative cost $C\sqrt L\|h\|_{\ell^2}$; its worst-case bound $q\|h\|_{\ell^2}$ is unnecessary. The three product-rule terms therefore cost $C[(L\delta)^{-1}+L^{-1/2}]\|h\|_{\ell^2}$. Partitioning a full ring into at most five such arcs and applying Cauchy–Schwarz proves (16) without a support-size factor.

Set $e_h=C\mathcal E_{L,\delta}\|h\|_{\ell^2}$. Unitarity of the actual finite-ring Koopman group now gives

\[
\boxed{\sup_{t\in\mathbb R}
|\langle Z_h,U_tZ_h\rangle-\langle X_h,U_tX_h\rangle|
\leq e_h(2\|h\|_{\ell^2}+e_h).}
\tag{17}
\]

The same bound holds for the total variation distance between their positive temporal spectral measures. Indeed every bounded Borel function of the self-adjoint temporal generator has the corresponding operator-norm bound. Mixed source pairs obey the polarized estimate. Time differences may grow arbitrarily with $L$; this is source replacement within one ring.

Choosing

\[
\delta=(L\log L)^{-1/4}
\]

balances the first two static terms and gives

\[
\boxed{\mathcal E_{L,\delta}\leq C(\log L/L)^{1/8}.}
\tag{18}
\]

All bounded temporal spectral tests, including tests with an $L$-dependent time or frequency scaling, share this error uniformly for every normalized ring packet.

## Uniform momentum and profile test

For $k=2\pi m/L$, take $h_j=L^{-1/2}e^{-ikj}$. Let $F_L^n(k,t)$ and $F_L^Y(k,t)$ be the temporal covariances of the corresponding normalized Fourier modes. Their initial physical-spin variance is one. Equations (17)–(18) give

\[
\boxed{\sup_{k,t}|F_L^Y(k,t)-F_L^n(k,t)|
\leq C(\log L/L)^{1/8}.}
\tag{19}
\]

The positive temporal spectral measures of these modes obey the same total-variation estimate, uniformly in momentum. In particular the source replacement remains valid at any chosen growing observation time and any chosen shrinking momentum.

Let $C_L^n(r,t)=3\mathbb E[n_r^z(t)n_0^z(0)]$ and define $C_L^Y$ analogously. Spatial covariance of the source and the discrete Fourier identity imply, for every ring test $w$,

\[
\boxed{\sup_t\left|\sum_{r\bmod L}w_r
[C_L^Y(r,t)-C_L^n(r,t)]\right|
\leq C(\log L/L)^{1/8}
\frac1L\sum_{m=0}^{L-1}|\widehat w(2\pi m/L)|.}
\tag{20}
\]

This bound does not multiply the source error by the spatial support size. For example, periodize a Schwartz profile at scale $0<\ell\leq L$:

\[
w_r=\sum_{a\in\mathbb Z}\psi\!\left(\frac{r+aL}{\ell}\right).
\]

Poisson summation and the rapid decay of $\widehat\psi$ give

\[
\frac1L\sum_m|\widehat w(2\pi m/L)|
\leq\frac\ell L\sum_{b\in\mathbb Z}
|\widehat\psi(2\pi\ell b/L)|\leq C_\psi.
\tag{21}
\]

Thus the weak profile source error is $O_\psi((\log L/L)^{1/8})$, uniformly in $t$ and $0<\ell\leq L$. Compactly supported profiles at scale $\ell=o(L)$ fit this statement without wraparound. A stationary KPZ-scale test with $\ell\asymp t^{2/3}=o(L)$ therefore has a uniform actual spectral-source replacement. The unknown long-time covariance has only been expressed through that source, and the growing-time finite-to-infinite comparison remains separate.

## Why temporal independence is still separate

The fixed-time construction makes the limiting initial Brownian frame independent of every finite initial spin block, then of the complete initial configuration, and finally of the selected path on fixed compact time intervals. This is an ordered weak-limit argument. It has no rate for approximating a path segment whose time interval increases with $L$ by a bounded function of a finite initial block.

Stationarity preserves the source norm in (15), but does not create independence of an initial spectral variable from a long path. A finite-propagation estimate for the singular critical vector field is likewise not a consequence of stationarity. The present transport proof avoids both assertions: (10) retains the actual Wilson lines and initial frame, while (11) uses concentration of that frame itself. The [selected ring theorem](critical-ring-limit.md) continues to identify only fixed compact-time path limits. Its extension to a prescribed growing horizon, and the actual long-time covariance of the retained Wilson line and spin path, remain open.
