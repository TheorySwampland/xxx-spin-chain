# A critical Brownian limit of the spatial spin twist

Date: 2026-11-01. Status: analytic static scaling theorem and an actual temporal-frame comparison, not independently reviewed. No numerical computation was performed.

At spectral parameter $\lambda_N=\Lambda\sqrt N$, the spatial twist has a nontrivial limit on normalized spin packets. It becomes an invertible Brownian gauge transformation: the noise is rotated by its own adapted $\mathrm{SU}(2)$ parallel transport. The output noise is Brownian, but its joint law with the input is not Gaussian and the twist does not approach the identity.

The exact temporal intertwining relates this source to the original critical Ishimori time and an explicit profile translation. The small correction to the Ishimori clock is controlled by packet increments, while the [continuous chiral Euler theorem](chiral-euler-iteration.md) supplies the translation uniformly through the common Ishimori evolution. The actual temporal Wilson line remains in the comparison; no limit or independence of that line is asserted.

## Critical spin sum and spatial product

Let $n_j$, $j\in\mathbb Z$, be iid uniform unit vectors. Fix $\Lambda\ne0$ and put

\[
\lambda_N=\Lambda\sqrt N,
\qquad
\theta_N=2\arctan\frac1{\Lambda\sqrt N},
\qquad
\gamma=\frac1{\sqrt3\Lambda}.
\tag{1}
\]

The angle is the near-zero representative of the spectral angle modulo $2\pi$. For negative $\Lambda$, this removes only a harmless spinor scalar sign from the spatial factors. Define

\[
C_{N,j}=\cos(\theta_N/2)I
-i\sin(\theta_N/2)n_j\cdot\sigma,
\qquad U_{N,0}=I,
\qquad U_{N,j+1}=C_{N,j}U_{N,j}.
\]

The recurrence extends in both spatial directions. The twisted spins are

\[
q_{N,j}\cdot\sigma=U_{N,j}^\dagger(n_j\cdot\sigma)U_{N,j}.
\tag{2}
\]

Use anchored signed partial sums

\[
W_N(x)=\sqrt{\frac3N}
\begin{cases}
\displaystyle\sum_{0\leq j<\lfloor Nx\rfloor}n_j,&x\geq0,\\
\displaystyle-\sum_{\lfloor Nx\rfloor\leq j<0}n_j,&x<0,
\end{cases}
\]

and define $W_N^\gamma$ by the same sums with $q_{N,j}$. Choice of an adjacent endpoint rounding changes the sums by $O(N^{-1/2})$ and does not affect the limit.

Jointly on every compact spatial interval,

\[
\boxed{
(W_N,U_{N,\lfloor N\cdot\rfloor},W_N^\gamma)
\Longrightarrow(W,U_\gamma,W^\gamma).
}
\tag{3}
\]

The limit has continuous paths. Here $W$ is two-sided standard three-component Brownian motion, and on $x\geq0$ the parallel transport and output noise satisfy

\[
\boxed{
dU_\gamma=-i\gamma\,\sigma\cdot dW\,U_\gamma
-\frac{3\gamma^2}{2}U_\gamma\,dx,
\quad U_\gamma(0)=I,
\qquad
dW^\gamma=\operatorname{Ad}(U_\gamma^\dagger)dW.
}
\tag{4}
\]

All integrals displayed in (4) are Itô integrals. The matrix equation equivalently has the Stratonovich form $dU_\gamma=-i\gamma\sigma\cdot\circ dW\,U_\gamma$.

## Bilateral anchor and proof of the limit

The two sides of the anchor must be specified with their own adapted directions. Put $W_-(t)=-W(-t)$ and $U_-(t)=U_\gamma(-t)$ for $t\geq0$. Then $W_-$ is Brownian independently of the positive half, and

\[
dU_-=+i\gamma\sigma\cdot dW_-\,U_-
-\frac{3\gamma^2}{2}U_-\,dt,
\qquad
W^\gamma(-t)=-\int_0^t\operatorname{Ad}(U_-^\dagger)dW_-.
\tag{5}
\]

The opposite sign comes from the inverse spatial factors when moving left from the anchor. There is no anticipative integral in (5). In the discrete negative half, $U_{N,j}$ contains the factor at $j$, but that factor rotates about $n_j$ and cancels in (2). Hence

\[
q_{N,j}\cdot\sigma
=U_{N,j+1}^\dagger(n_j\cdot\sigma)U_{N,j+1},\qquad j<0,
\]

so the retained rotation is measurable before the new negative-index spin is exposed.

For the positive half, the one-step expansion is

\[
C_{N,j}
=I-\frac{i}{\Lambda\sqrt N}n_j\cdot\sigma
-\frac{I}{2\Lambda^2N}+O_\Lambda(N^{-3/2}).
\tag{6}
\]

The physical increments $\Delta W_N=\sqrt{3/N}\,n_j$ have conditional covariance $I_3/N$. Thus the conditional drift and quadratic variation of the matrix product converge to those in (4). The twisted increment is the same fresh noise multiplied by the past-measurable orthogonal matrix $\operatorname{Ad}(U_{N,j}^\dagger)$; its joint brackets with the physical and matrix increments are consequently fixed by that same rotation. The increments are uniformly small, so the martingale-array Lindeberg condition holds.

These conditional characteristics give tightness and identify every limit through the joint diffusion martingale problem. Its coefficients are smooth on the compact group, and the driven matrix SDE has pathwise uniqueness. The output integral is determined by that solution and the driving Brownian path. This proves (3) without assuming continuity of an Itô integral in the uniform path topology. The inverse-factor expansion proves (5) in the same way, and independence of the two input halves gives the joint bilateral limit.

## A measure-preserving Brownian gauge group

The output $W^\gamma$ is itself standard Brownian motion. Its quadratic variation is $I_3\,dx$, because the integrand is orthogonal, and it is a continuous martingale in the oriented filtration of each half. The halves are independent.

The transformation is invertible. Given $W^\gamma$ on the positive half, solve the right-driven equation

\[
dU_\gamma=-i\gamma U_\gamma\sigma\cdot dW^\gamma
-\frac{3\gamma^2}{2}U_\gamma\,dx,
\qquad
dW=\operatorname{Ad}(U_\gamma)dW^\gamma.
\tag{7}
\]

The negative half has the corresponding reversed sign from (5). These equations recover the original noise. The noise rotation has no Itô–Stratonovich correction: the derivative in a noise direction rotates about that same direction, so its contraction with that direction vanishes. Thus either convention gives the same vector integral in (4) and (7).

Writing $\mathscr D_\gamma W=W^\gamma$, the exact group law is

\[
\boxed{
\mathscr D_\delta\mathscr D_\gamma
=\mathscr D_{\gamma+\delta},
\qquad
\mathscr D_\gamma^{-1}=\mathscr D_{-\gamma}.
}
\tag{8}
\]

Indeed the Stratonovich product rule gives

\[
U_{\gamma+\delta}(W)
=U_\gamma(W)U_\delta(\mathscr D_\gamma W).
\]

The two noise coefficients combine because $\sigma\cdot dW\,U_\gamma=U_\gamma\sigma\cdot dW^\gamma$. Taking the adjoint rotation proves (8). This is the critical counterpart of the exact lattice twist group, with its angle rescaled by $N^{-1/2}$.

The group is nonlinear on Wiener space. Its existence does not provide a stochastic time evolution for the spin chain; its parameter is the spatial gauge label.

## Packet law and retained higher chaos

For a Schwartz profile $f$, define the component packet

\[
Z_N^\alpha(f)=\sqrt{\frac3N}\sum_jf(j/N)n_j^\alpha.
\]

The joint path limit implies, for every finite family of profiles and components,

\[
\boxed{
\bigl(Z_N(f),Z_N(f)\circ D_{\theta_N}\bigr)
\Longrightarrow
\bigl(W(f),W^\gamma(f)\bigr),
\quad
W^\gamma(f)=\int f(x)\operatorname{Ad}(U_\gamma(x)^\dagger)dW(x).
}
\tag{9}
\]

First prove this for compactly supported step profiles using (3), then approximate smooth profiles. The exact iid packet norm of both the input and twisted spins controls the approximation in $L^2$. Schwartz tails are removed uniformly by their sampled squared norm. This also proves convergence of second moments, since the packet families have uniformly bounded higher moments.

The adjoint Brownian rotation has expectation

\[
\mathbb E\operatorname{Ad}(U_\gamma(x))
=e^{-4\gamma^2|x|}I_3.
\]

It follows either from its three-dimensional rotation generator or from the discrete factor $\rho_{\lambda_N}^{\lfloor N|x|\rfloor}$, with $\rho_\lambda=1-4/[3(1+\lambda^2)]$. Therefore the exact limiting cross-covariance is

\[
\boxed{
\mathbb E[\overline{W^\alpha(f)}W^{\gamma,\beta}(g)]
=\delta_{\alpha\beta}\int\overline{f(x)}g(x)e^{-4\gamma^2|x|}\,dx.
}
\tag{10}
\]

In particular,

\[
\boxed{
\lim_{N\to\infty}\|Z_N(f)\circ D_{\theta_N}-Z_N(f)\|_2^2
=2\int|f(x)|^2(1-e^{-4\gamma^2|x|})\,dx.
}
\tag{11}
\]

For $\gamma\ne0$ and a nonzero profile this is strictly positive. The critical twist therefore cannot be removed by treating it as a small source perturbation.

Equation (10) also identifies the projection onto the physical Gaussian first chaos:

\[
\boxed{
P_1W^\gamma(f)=W(fe^{-4\gamma^2|\cdot|}),
\qquad
\|(I-P_1)W^\gamma(f)\|_2^2
=\int|f(x)|^2(1-e^{-8\gamma^2|x|})\,dx.
}
\tag{12}
\]

Although $W^\gamma$ is Brownian by itself, the pair $(W,W^\gamma)$ is not jointly Gaussian when $\gamma\ne0$. Otherwise a Gaussian observable measurable from $W$ would belong to its first chaos, contradicting the nonzero remainder in (12). Replacing the output by a deterministic attenuation of the input plus independent noise would discard this measured higher-chaos component.

## Actual critical-time frame identity

Let $\mathscr U_{A,\lambda}(t)$ be the actual covariant $A$ propagator, including its ordered temporal frame, and let $T_\theta F=F\circ D_\theta$. The [flat-frame intertwining](frame-corrector-mixing.md) is

\[
\mathscr U_{A,\lambda}(t)T_\theta F
=T_\theta G_A(t\cos\theta)G_B(t\sin\theta)F,
\qquad \lambda=\cot(\theta/2).
\tag{13}
\]

For a vector observable the left side is

\[
\operatorname{Ad}(V_{A,\lambda}(t)^\dagger)
\bigl[(T_\theta F)(n_A(t))\bigr].
\]

Thus (13) explicitly retains both the spatial gauge at the evolved configuration and the common temporal Wilson line.

Take $t_N=\tau N^{3/2}$ and the parameters (1). The exact elementary clock expansions are

\[
t_N\cos\theta_N
=t_N-\frac{2\tau}{\Lambda^2}\sqrt N+O_{\Lambda,\tau}(N^{-1/2}),
\]

\[
t_N\sin\theta_N
=\frac{2\tau}{\Lambda}N-\frac{2\tau}{\Lambda^3}+O_{\Lambda,\tau}(N^{-1}).
\tag{14}
\]

The packet generator estimate in [the spatial-Gram note](frame-corrector-spatial-gram.md) gives

\[
\|AZ_N(f)\|_{3/2}+\|BZ_N(f)\|_{3/2}
\leq C_fN^{-1}\sqrt{\log(e+N)},
\qquad \sup_N\|Z_N(f)\|_6<\infty.
\]

Consequently, for either physical group,

\[
\|[G(h)-I]Z_N(f)\|_2
\leq C_f\min\left\{1,
\left(\frac{|h|\sqrt{\log(e+N)}}N\right)^{2/3}\right\}.
\tag{15}
\]

Apply (15) to the clock differences in (14), using exact commutation and isometry for their potentially large common times. This costs $C_{f,\Lambda,T}N^{-1/3}\log(e+N)^{1/3}$. The [continuous chiral Euler theorem](chiral-euler-iteration.md) then replaces $G_B(2\tau N/\Lambda)$ by the profile translation $f(\cdot+4\tau/\Lambda)$, uniformly under the common $G_A(\tau N^{3/2})$. Consequently, for every fixed $\Lambda\ne0$, finite $T$, and Schwartz packet,

\[
\boxed{
\begin{aligned}
\sup_{|\tau|\leq T}
\bigl\|&\mathscr U_{A,\lambda_N}(\tau N^{3/2})
T_{\theta_N}Z_N(f)\\
&-T_{\theta_N}G_A(\tau N^{3/2})
Z_N(f(\cdot+4\tau/\Lambda))\bigr\|_2
\leq C_{f,\Lambda,T}[\log(e+N)]^{-1/8}.
\end{aligned}
}
\tag{16}
\]

The same estimate holds for the full vector packet, with a fixed component factor absorbed in the constant. This is an actual growing-time comparison with the proved chiral drift. The common Ishimori time remains on the cubic scale, and the left side retains the temporal Wilson line displayed after (13).

## What remains in a temporal limit

The static theorem (3) also holds for the spin configuration at each deterministic stationary time, even when that time depends on $N$: its one-time law is exactly the same iid product law. This observation does not determine the joint law at distinct growing times.

For a fixed finite set of such times, the input, spatial-gauge, and packet marginals are tight, and the temporal frames are compact-group valued. One may therefore extract joint subsequential limits. Each one-time spatial marginal has the Brownian gauge law above, and the finite-time identities and the vanishing error (16) persist whenever the corresponding finite family is retained. No time-path tightness on the cubic scale, no independence of the temporal frame from the limiting spatial noise, and no unique joint dynamic limit are claimed.

In particular the existing point-frame estimate is not small at $\lambda_N=\Lambda\sqrt N$ and $t_N\asymp N^{3/2}$. The Wilson line in (13) cannot be discarded. Equation (16) now supplies the chiral profile translation, but it does not identify the limiting coupling of that Wilson line to the spatial Brownian gauge and the physical spin field. The positive dynamical response and stationary KPZ profile remain unresolved.
