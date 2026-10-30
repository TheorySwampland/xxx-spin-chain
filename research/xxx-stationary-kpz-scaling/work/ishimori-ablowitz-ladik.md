# The carrier time flow in Ablowitz–Ladik coordinates

Date: 2026-10-29. Status: exact coordinate identification of the selected regularized flow and a physical-noise reconstruction, not independently reviewed. No numerical computation was performed.

The same-label carrier time equation is the logarithmic lattice Heisenberg model. Its discrete Hasimoto coordinates retain the torsion discarded by the scalar workload reduction and obey focusing Ablowitz–Ladik dynamics. At each physical spatial cut, their law is an independent complex Cauchy product measure.

This gives a useful established integrable system for the regularized time flow. At fixed spatial scales the physical noise is an explicit stochastic derivative of two adjacent carrier spins. The later [strong packet equivalence](continuum-spin-chain-packet.md) identifies its long-scale averaged covariance with ordinary coarse-spin packets of the selected logarithmic chain, uniformly over all times. It does not replace that spin packet by an ordinary Ablowitz–Ladik coordinate autocorrelation.

The [carrier reconstruction](sequential-carrier-reconstruction.md) makes the selected spin flow autonomous on its initial bi-infinite chain. After the frame construction below, it therefore defines a selected deterministic measure-preserving Ablowitz–Ladik flow at the critical Cauchy product state. Uniqueness among all critical-temperature infinite-chain solutions is still not asserted.

## Time and lattice convention

Fix $\xi>0$ and zero rapidity. The transformation lattice consists of

\[
n_j(u,\tau)
=N_{\xi,0}(\mathcal T_{\xi,0}^{\,j}\Phi_\xi(\tau)W)(u),
\qquad j\in\mathbb Z.
\tag{1}
\]

Here $u$ is the original spatial coordinate, $\tau$ is the centered rapidity-flow time, and $j$ counts commuting boundary transformations. In particular $j$ is not the original spin-chain position.

The [sequential time reduction](sequential-ishimori-flow.md) gives, on the selected trajectories,

\[
\boxed{
\partial_\tau n_j
=\frac1\xi n_j\times
\left[
\frac{n_{j+1}}{1+n_j\cdot n_{j+1}}
+\frac{n_{j-1}}{1+n_{j-1}\cdot n_j}
\right].
}
\tag{2}
\]

The carrier sequence has product uniform sphere law at every fixed $(u,\tau)$. The inherited time paths are globally $C^1$ coordinatewise and have no antiparallel adjacent bond. The energy-flux estimate in the linked construction is what allows the local equation to be continued along these paths.

The classical logarithmic spin chain and its gauge equivalence to discrete nonlinear Schrödinger dynamics originate in [Ishimori's spin-chain construction](https://doi.org/10.1143/JPSJ.51.3417). We use the precise parallel-frame convention in [Angelopoulos–Killip–Visan, Sections 2–3](https://arxiv.org/pdf/1807.08801). Their spin clock $s$ has coefficient $-2$ in front of the cross product in (2); therefore

\[
s=-\frac{\tau}{2\xi}.
\tag{3}
\]

This sign and factor are necessary when importing the discrete Hasimoto equation.

## A parallel frame retaining torsion

Write $S_j=n_j\cdot\sigma$. Choose an initial $G_0\in\mathrm{SU}(2)$ with $G_0\sigma_3G_0^{-1}=S_0$, and define

\[
U(\alpha)=\frac1{\sqrt{1+|\alpha|^2}}
\begin{pmatrix}1&\alpha\\-\bar\alpha&1\end{pmatrix},
\qquad
G_{j+1}=G_jU(\alpha_j)^{-1},
\qquad
S_j=G_j\sigma_3G_j^{-1}.
\tag{4}
\]

For every non-antiparallel adjacent pair, (4) determines one finite complex $\alpha_j$ uniquely. Indeed,

\[
U(\alpha)^{-1}\sigma_3U(\alpha)
=\frac1{1+|\alpha|^2}
\begin{pmatrix}
1-|\alpha|^2&2\alpha\\
2\bar\alpha&|\alpha|^2-1
\end{pmatrix}.
\]

In the current frame, if the next spin has coordinates $v=(v_1,v_2,v_3)$, then

\[
\alpha_j=\frac{v_1-i v_2}{1+v_3}.
\tag{5}
\]

Thus

\[
\boxed{
n_j\cdot n_{j+1}
=\frac{1-|\alpha_j|^2}{1+|\alpha_j|^2},
\qquad
-\log\frac{1+n_j\cdot n_{j+1}}2
=\log(1+|\alpha_j|^2).
}
\tag{6}
\]

The complex phase is the parallel-frame torsion coordinate. Keeping only $|\alpha_j|$ reproduces the workload in [the Pitman reduction](brownian-pitman-reduction.md) and loses the hidden angle already detected in its three-carrier quadratic variation.

Choose the residual global time-dependent frame phase by the standard Hasimoto convention. Substituting (2) into the frame compatibility equation gives

\[
\boxed{
i\partial_\tau\alpha_j
=\frac1{2\xi}
\left[(1+|\alpha_j|^2)(\alpha_{j+1}+\alpha_{j-1})
-2\alpha_j\right].
}
\tag{7}
\]

Equivalently, under (3), this is the focusing Ablowitz–Ladik equation $i\partial_s\alpha_j=-(1+|\alpha_j|^2)(\alpha_{j+1}+\alpha_{j-1})+2\alpha_j$. The frame retains an overall spin rotation as well as this phase convention; the Hasimoto map is not the standard canonical Poisson map for Ablowitz–Ladik variables.

## The critical product law

Give the initially unspecified frame angle independent uniform law. At a cut, the next spin is uniform independently of the current frame. The stereographic Jacobian in (5) therefore gives

\[
\boxed{
\mu_0(d\alpha)
=\frac1\pi\frac{d^2\alpha}{(1+|\alpha|^2)^2},
\qquad
\{\alpha_j\}_{j\in\mathbb Z}\sim\mu_0^{\otimes\mathbb Z}.
}
\tag{8}
\]

Successive conditioning proves independence in both lattice directions. Randomizing the residual frame angle remains valid dynamically: the spin path does not depend on that initial angle, and its later frame phase differs by a shift determined by the spin path. A uniform initial angle therefore stays uniform conditional on the spin path. Together with the stationary product spin law, this proves (8) at every time for the selected Hasimoto process.

The law is heavy-tailed at precisely the second moment:

\[
\mathbb E|\alpha|^p
=\Gamma(1+p/2)\Gamma(1-p/2),
\qquad -2<p<2,
\]

\[
\mathbb E|\alpha|=\frac\pi2,
\qquad \mathbb E|\alpha|^2=\infty,
\qquad
\mathbb E\log(1+|\alpha|^2)=1.
\tag{9}
\]

These formulas follow by integrating $R=|\alpha|^2$ with density $(1+R)^{-2}$. The logarithmic bond energy has an exponential law even though the complex coordinate has no variance.

The available infinite-chain theorem in [Angelopoulos–Killip–Visan, Theorems 4.3–4.4 and 1.2](https://arxiv.org/pdf/1807.08801) assumes $\beta>0$, with one-site density proportional to $(1+|\alpha|^2)^{-2-2\beta}$. It does not cover (8). We therefore use the selected Gaussian-space flow and its no-collision property, rather than importing uniqueness at $\beta=0$.

In particular, (7) holds as a classical coordinate equation along the selected paths, but its right side need not belong to $L^1(\mu_0^{\otimes\mathbb Z})$. Stationarity of the process does not put every unbounded coordinate in the integrable generator domain.

## The selected deterministic lattice flow

The reconstruction theorem proves that the bilateral same-cut spin sigma-field is invariant under every positive-label noise transformation and its inverse. The centered rapidity group consequently restricts to a deterministic measure-preserving group on the product spin chain. Its action is equivariant under a simultaneous rotation of every spin.

This is enough to descend the frame construction to the Ablowitz–Ladik configuration, without proving uniqueness for all solutions of the critical infinite system. Given an initial complex sequence, use (4) with any initial $G_0$ to reconstruct the spin sequence. Evolve that sequence by the selected spin group, and propagate the initial frame with the Hasimoto temporal connection. The no-collision estimate makes this a well-defined global frame path on every finite time interval.

Changing the initial $G_0$ rotates the entire reconstructed spin sequence by one fixed rotation. Equivariance of the spin group and of the temporal frame equation rotates the entire evolving frame in the same way, leaving all complex coordinates unchanged. Thus the resulting $\alpha(\tau)$ depends only on $\alpha(0)$, not on the arbitrary global spin frame.

Re-starting this construction at an intermediate time gives the same continuation: rotate the then-current frame back to the chosen initial frame and use equivariance and the spin-group composition law. The resulting maps on the complex sequence therefore form a deterministic group. Randomizing the initial global frame, as in the cut-law argument above, proves that this group preserves $\mu_0^{\otimes\mathbb Z}$.

The conclusion is a particular critical-state Ablowitz–Ladik realization selected by the noise-transform construction. It does not say that every infinite-chain classical solution with those initial data belongs to this group.

## Energy flux at the endpoint

Let $Q_j=\log(1+|\alpha_j|^2)$. Equation (7) yields the exact local continuity equation

\[
\partial_\tau Q_j=J_{j-1}-J_j,
\qquad
J_j=-\frac1\xi\operatorname{Im}(\bar\alpha_j\alpha_{j+1}).
\tag{10}
\]

Unlike the full coordinate derivative, this flux is integrable. Independence, the uniform phases, and (9) give

\[
\boxed{
\mathbb E|J_j|
=\frac1\xi\left(\frac\pi2\right)^2\frac2\pi
=\frac\pi{2\xi}.
}
\tag{11}
\]

This agrees with the spin-side energy flux and fixes the normalization in (3) and (7). Its integrability is the mechanism behind the no-collision estimate; finite energy at a single bond controls the finite stereographic coordinate there. It does not provide a bound on the covariance of the physical noise at long time.

## Recovering the physical spatial noise

At a fixed regularized time, take two adjacent sequential carriers

\[
n=N_{\xi,0}(W),\qquad
m=N_{\xi,0}(\mathcal T_{\xi,0}W),
\qquad w=n\cdot m.
\]

In the common input filtration their Stratonovich equations are

\[
dn=\frac1\xi P_n\circ dW,
\qquad
dm=\frac1\xi P_m(\circ dW-2\xi\,dn),
\quad P_n=I-nn^{\mathsf T}.
\tag{12}
\]

Write $\circ dW=\xi\,dn+n\circ d\ell$. Taking the scalar product of the second equation with $n$ gives

\[
n\cdot dm=w\,m\cdot dn+\frac{1-w^2}{\xi}\circ d\ell.
\]

Hence the physical input noise is exactly

\[
\boxed{
\circ dW
=\xi\,dn+
\xi n\frac{n\cdot dm-w\,m\cdot dn}{1-w^2}.
}
\tag{13}
\]

All products and differentials in (12)–(13) are Stratonovich. The pair-angle process (8) in the Pitman note stays in $(-1,1)$ on every finite spatial interval when initialized in its stationary interior law. Thus (13) is locally well-defined pathwise; bounded stops away from $1-w^2=0$ give the direct rigorous interpretation. The physical component spin field is $dW/2$.

For an Itô formulation, set $X=(n,m)$,

\[
\mathsf A=
\begin{pmatrix}P_n/\xi\\P_mO_n/\xi\end{pmatrix},
\quad O_n=2nn^{\mathsf T}-I,
\qquad
\mathsf b=
\begin{pmatrix}-n/\xi^2\\(2P_mn-m)/\xi^2\end{pmatrix}.
\]

Then

\[
\boxed{dW=(\mathsf A^{\mathsf T}\mathsf A)^{-1}
\mathsf A^{\mathsf T}(dX-\mathsf b\,du).}
\tag{14}
\]

This is the compensated Markov source underlying the [sequential-carrier construction](sequential-carrier-source.md). The two formulas must not be mixed without their stochastic correction.

The Hasimoto version is equally explicit. Let $P_0$ be the rotation associated with $G_0$, let $v=Q(\alpha_0)e_3$ be the relative next spin, and put $\Omega_0=P_0^{\mathsf T}\circ dP_0$. Then

\[
n=P_0e_3,\qquad m=P_0v,
\qquad dn=P_0\Omega_0e_3,
\qquad dm=P_0(\Omega_0v+dv).
\tag{15}
\]

Substitution into (13) reconstructs $dW$ from the moving frame, the adjacent Ablowitz–Ladik coordinate, and their spatial differentials. Thus the desired regularized covariance involves the coupled $u$-dependence of an Ablowitz–Ladik field and its frame. The independent law (8) at a single cut does not specify that dependence.

## Spectral formulation

The companion [Ablowitz–Ladik spectral note](ablowitz-ladik-spectral-law.md) supplies a finite-interval formulation valid at the nondecaying law (8). Its normalized local transfer is

\[
\ell_j(\lambda)
=\frac1{\sqrt{1+|\alpha_j|^2}}
\begin{pmatrix}\lambda&\alpha_j\\-\bar\alpha_j&\lambda^{-1}\end{pmatrix}.
\tag{16}
\]

It is an $\mathrm{SL}(2,\mathbb C)$ matrix and is unitary for $|\lambda|=1$. The frame (4) gives the exact spin gauge

\[
G_{j+1}\ell_j(\lambda)G_j^{-1}
=\lambda^{S_{j+1}/2}\lambda^{S_j/2}.
\tag{17}
\]

Finite products therefore reduce, up to bounded endpoint factors, to products of independent isotropic spin matrices $\lambda^{S_j}$. At the product law, their top Lyapunov exponent is explicitly

\[
\boxed{
\gamma(\lambda)=r\coth(2r)-\frac12,
\qquad r=\log|\lambda|,
\qquad \gamma=0\text{ at }r=0.
}
\tag{18}
\]

The note gives the spin-local time Lax matrix and the proof of (18). This formulation requires neither decaying initial data nor the unitary CMV spectral theory of the defocusing model. It still does not evaluate the time-dependent norming data needed for (13).

## Scope of the correspondence

The exact chain equation, the complex Cauchy cut law, the autonomous spin factor, the noncollision statement, and the frame transformation produce a selected deterministic stationary focusing Ablowitz–Ladik flow at the critical endpoint. They provide a torsion-preserving description beyond the scalar queue analogy.

The transformation index $j$ remains a different coordinate from the physical position $u$, and the fixed-scale physical noise is the stochastic derivative (13). The strong packet theorem supplies the additional identification needed at long scales: it couples a coarse chain-spin block to a specific physical-noise interval in $L^2$, and unitarity makes the resulting two-point comparison uniform over all time. The regularized KPZ question is therefore the stationary coarse-spin profile of this selected logarithmic chain, with the explicit spatial and time conversions in that theorem.

An ordinary complex-coordinate autocorrelation still omits the frame and does not replace the spin observable. Likewise, the Cauchy product state is nondecaying, so a decaying-data inverse-scattering formula cannot be inserted without a separate extension. The classical profile limit and the microscopic fundamental-to-giant comparison remain unproved.
