# Strong packet equivalence with the sequential spin chain

Date: 2026-10-29. Status: analytic Ward identity and variance-saturation argument, with a dynamical resolvent consequence; not independently reviewed outside this exploration. No numerical computation was performed.

## Result

At every fixed positive carrier size \(\xi\), coarse physical-noise packets and coarse sequential-chain spin packets are strongly equivalent in the same Gaussian \(L^2\) space. Put

\[
T=\mathcal T_{\xi,0},\qquad
n_j=N_{\xi,0}(T^jW;0),\qquad
v=\frac{4\xi^2}{3},
\]

\[
W_L(f)=\frac1{\sqrt L}\int f(u/L)\,dW(u),
\qquad
Z_N(f)=\sqrt{\frac3N}\sum_j f(j/N)n_j^\alpha,
\qquad f^{\rm ref}(x)=f(-x).
\]

Then, componentwise,

\[
\boxed{\|Z_N(f)-W_{vN}^\alpha(f^{\rm ref})\|_2\longrightarrow0}
\tag{1}
\]

for every smooth compactly supported profile, and also for Schwartz profiles. Both packets have limiting variance \(\int f^2\).

The equivalence is a coupling to the actual physical noise, not only a central-limit theorem for the independent chain spins. Unitarity of the regularized time flow makes its two-point error uniform over all times, including times growing arbitrarily with \(N\). Thus the regularized physical spin resolvent can be replaced, in the required averaged scaling limits, by the ordinary coarse-spin resolvent of the inherited logarithmic chain.

This also transfers a proved dynamical estimate: physical regularized packets of spatial length \(vN\) remain frozen up to times \(\xi N/(\log N)^{1/2+\varepsilon}\). The result does not reach the \(N^{3/2}\) KPZ time scale.

## Inputs and convention

The [continuum carrier-drift theorem](continuum-carrier-drift.md) proves, with the same physical Pauli-noise normalization,

\[
\boxed{
\sup_{|t|\leq T_0}
\|T^{\lfloor Nt\rfloor}W_N(f)
-W_N(f(\cdot+vt))\|_2\longrightarrow0.
}
\tag{2}
\]

Negative powers are included. By density and the isometry of both sides, (2) extends from smooth profiles to fixed \(L^2\) profiles, including interval indicators.

At a cut, the sequential spins are independent and uniform. Set

\[
B(u)=2\xi N_{\xi,0}(W;u),\qquad
Q_N(u)=\sum_{j=0}^{N-1}T^jB(u).
\]

For one component,

\[
\boxed{\|Q_N^\alpha(0)\|_2^2=vN.}
\tag{3}
\]

The exact noise transformation gives the Ward identity

\[
Tq-q=-\partial_uB,
\qquad
\boxed{\partial_uQ_N=q-T^Nq,}
\tag{4}
\]

where \(q=\dot W\) is the Pauli white-noise density. The signs correspond to the backward spatial coordinate used throughout the carrier construction.

## First-chaos kernel and its only possible limit

Let \(P_1\) be orthogonal projection onto the first Gaussian chaos. Rotation covariance gives a scalar kernel \(\beta_N\in L^2(\mathbb R)\) such that

\[
P_1Q_N^\alpha(0)=\int\beta_N(s)\,dW^\alpha(s).
\]

The cut variable is measurable from the input past, so \(\beta_N\) is supported on \(( -\infty,0]\). Equation (3) gives

\[
\int\beta_N(s)^2ds\leq vN.
\tag{5}
\]

Define the rescaled kernel \(b_N(x)=\beta_N(Nx)\). It is bounded in \(L^2\), with \(\|b_N\|_2^2\leq v\).

Pairing the Ward identity (4) with the physical noise and using translation covariance gives, distributionally,

\[
\beta_N'(s)
=\mathbb E[(T^Nq)^\alpha(0)q^\alpha(s)]-\delta_0(s).
\]

The Euler theorem (2) therefore implies

\[
\boxed{b_N'\Longrightarrow\delta_{-v}-\delta_0.}
\tag{6}
\]

One can obtain (6) directly without using pointwise densities: pair (4) with two smooth packets. The resulting test of \(b_N\) is

\[
\iint f'(x)g(y)b_N(y-x)\,dx\,dy.
\]

Equation (2) sends it to
\(\int g(y)[f(y+v)-f(y)]dy\), the same pairing with
\(\mathbf1_{[-v,0]}\). Products of packet Fourier transforms determine the distributional derivative; their span is dense in the relevant \(L^2\) test space.

Every weak \(L^2\) subsequential limit of \(b_N\) consequently has derivative \(\delta_{-v}-\delta_0\). Its difference from \(\mathbf1_{[-v,0]}\) is a constant distribution. A nonzero constant is not in \(L^2(\mathbb R)\), so the only possible limit is

\[
b_N\rightharpoonup\mathbf1_{[-v,0]}.
\]

The limiting squared norm is \(v\), exactly the upper bound in (5). Weak lower semicontinuity therefore forces norm saturation:

\[
\boxed{
b_N\longrightarrow\mathbf1_{[-v,0]}\quad\hbox{strongly in }L^2,
\qquad
\frac1N\|(I-P_1)Q_N^\alpha\|_2^2\longrightarrow0.
}
\tag{7}
\]

## Strong block equivalence

Let \(W([a,b])=\int_a^b dW\). Using (3) and (7), or simply their limiting covariance, gives

\[
\boxed{
\frac1{\sqrt N}
\|Q_N^\alpha(0)-W^\alpha([-vN,0])\|_2
\longrightarrow0.
}
\tag{8}
\]

Indeed both variables have variance \(vN\), while their covariance divided by \(N\) is
\(\int_{-v}^0b_N(x)dx\to v\). Thus the nonlinear chaos carried by the block sum disappears in norm, leaving the specified interval of physical noise.

For any fixed real \(a<b\), write \(l_N=\lfloor aN\rfloor\), \(r_N=\lfloor bN\rfloor\). The corresponding sequential block is

\[
\sum_{j=l_N}^{r_N-1}T^jB
=T^{l_N}Q_{r_N-l_N}.
\]

Apply (8), then the Euler theorem (2) to move its noise interval. Isometry preserves the first error, while the second error vanishes after normalization. The result is

\[
\frac1{\sqrt{vN}}
\sum_{j=l_N}^{r_N-1}2\xi n_j^\alpha
-W_{vN}^\alpha(\mathbf1_{[-b,-a]})
\longrightarrow0
\quad\hbox{in }L^2.
\tag{9}
\]

Rounding endpoints changes the normalized variables by a vanishing \(L^2\) amount. Negative \(a\) causes no problem because (2) includes inverse powers.

Finite linear combinations of (9) prove (1) for step profiles. Independence of the chain spins gives the exact packet norm

\[
\|Z_N(f)\|_2^2=\frac1N\sum_j|f(j/N)|^2.
\]

The physical packet norm is \(\|f\|_2\). Step-function approximation and these norms prove (1) for smooth compact profiles. Tail truncation gives the Schwartz extension.

No assertion about the full input-past sigma-field at a single cut is used. The Ward identity and variance saturation identify only the coarse packets required here.

## Uniform time and resolvent comparison

Let \(\epsilon_N(f)\) be the norm in (1). The regularized group \(G_\xi(\tau)\) is unitary and restricts to the autonomous chain flow on the cut algebra. Therefore

\[
\begin{aligned}
&\sup_{\tau\in\mathbb R}
\left|
\langle Z_N(f),G_\xi(\tau)Z_N(g)\rangle
-\langle W_{vN}(f^{\rm ref}),
G_\xi(\tau)W_{vN}(g^{\rm ref})\rangle
\right|\\
&\quad\leq
\epsilon_N(f)\|g\|_2
+[\|f\|_2+\epsilon_N(f)]\epsilon_N(g)+o(1)
\longrightarrow0.
\end{aligned}
\tag{10}
\]

The harmless \(o(1)\) accounts for the discrete packet norm. Thus the comparison is valid for every growing sequence of times, without a uniform microscopic-to-continuum approximation over those times.

For real \(z>0\) and every real clock multiplier \(c\), the corresponding resolvent error satisfies

\[
\boxed{
\sup_{z>0,\ c\in\mathbb R}
z\left|
\langle Z_N(f),(z-c\mathsf A_\xi)^{-1}Z_N(g)\rangle
-\langle W_{vN}(f^{\rm ref}),
(z-c\mathsf A_\xi)^{-1}W_{vN}(g^{\rm ref})\rangle
\right|\longrightarrow0.
}
\tag{11}
\]

Here the first resolvent may be taken in the chain factor, since that factor is invariant under the group and its inverse.

## Fourier form and the critical scale

Let \(F_{\rm chain}(k,\tau)\) be the normalized chain-spin Fourier multiplier, with static susceptibility \(1/3\), and let \(F_{\rm reg}(p,\tau)\) be the normalized physical-noise multiplier. Both are defined as bounded compressions of the unitary time group; no absolute summability of their spatial covariances is assumed.

Fourier transformation of the packet comparison gives, for every Schwartz weight \(\psi\),

\[
\boxed{
\sup_{\tau\in\mathbb R}
\left|\int\psi(q)
\left[
F_{\rm chain}(q/N,\tau)
-F_{\rm reg}(-q/(vN),\tau)
\right]dq\right|\longrightarrow0.
}
\tag{12}
\]

For products of packet Fourier transforms this follows from (10); density in \(L^1\) and the multiplier bound one extend it to \(\psi\). The sign is the reflection in (1), and can be removed when the corresponding reflection symmetry is used.

At \(\xi=1\), \(v=4/3\). The physical regularized packet scale \(L=\varepsilon^{-2}\) therefore corresponds to

\[
N=\frac{3}{4\varepsilon^2}.
\]

The corrected reference-flow clock \(-3T/(8\varepsilon^3)\) becomes

\[
\boxed{\tau=-\frac{T}{\sqrt3}N^{3/2}.}
\tag{13}
\]

With the Angelopoulos–Killip–Visan convention recorded in the Ishimori note,
\(t_{\rm AKV}=-\tau/2\) at \(\xi=1\); hence it is
\(t_{\rm AKV}=TN^{3/2}/(2\sqrt3)\).
Equation (12) makes this a precise two-point equivalence, not a dimensional argument assigning a transport exponent.

Consequently the averaged KPZ profile question for the regularized physical spin is equivalent to the corresponding stationary coarse-spin question for the inherited logarithmic chain, with these fixed spatial and time conversions. No KPZ limit for that critical chain has been proved here, and the microscopic fundamental-to-giant comparison remains a separate step for the original XXX problem.

## A transferred low-frequency estimate

The [chain energy estimate](sequential-ishimori-flow.md#a-long-scale-auxiliary-spin-estimate) proves, for every \(\varepsilon_0>0\),

\[
\sup_{|\tau|\leq\xi N/(\log N)^{1/2+\varepsilon_0}}
\|G_\xi(\tau)Z_N(f)-Z_N(f)\|_2\longrightarrow0.
\]

By (1) and unitarity, the same statement holds for the physical regularized packet:

\[
\boxed{
\sup_{|\tau|\leq\xi N/(\log N)^{1/2+\varepsilon_0}}
\|G_\xi(\tau)W_{vN}(f^{\rm ref})
-W_{vN}(f^{\rm ref})\|_2\longrightarrow0.
}
\tag{14}
\]

In particular, for

\[
z_N=\frac{(\log N)^{1/2+2\varepsilon_0}}{\xi N},
\]

splitting the Laplace integral at the time in (14) gives

\[
\boxed{
z_N\left\langle W_{vN}(f^{\rm ref}),
(z_N-\mathsf A_\xi)^{-1}W_{vN}(f^{\rm ref})\right\rangle
\longrightarrow\int f^2.
}
\tag{15}
\]

This is actual low-frequency information for the physical spin cyclic space of the regularized flow. It gives a nearly ballistic lower bound on the spreading time. It does not control the slower \(N^{3/2}\) scale in (13), and supplies neither an exponent nor a limiting profile there.

## Scope

The new ingredient is strong Ward saturation: independent sequential-spin blocks exhaust the variance of a specific physical-noise interval. This gives the all-time comparison (10) and the low-frequency comparison (11), without requiring completeness of a one-cut noise filtration or a bound on instantaneous current variance.

The finite-mesh reconstruction in [the sequential source note](sequential-spin-resolvent.md) remains useful at fixed spatial scales. The present theorem is stronger for long-scale two-point questions: it replaces the physical source by a single ordinary coarse-spin packet of the exact inherited chain. The remaining regularized dynamical task is now the critical product-state logarithmic chain's long-time spin resolvent.
