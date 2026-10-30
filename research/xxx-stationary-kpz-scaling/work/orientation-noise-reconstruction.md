# Reconstructing the spin noise from two boundary orientations

Date: 2026-10-29. Status: exact consequence of the proved joint spatial diffusion, not independently reviewed. No numerical calculation was performed. The parameter in this note is space directed toward the left, not Hamiltonian time.

Two distinct carrier labels determine the driving three-component Gaussian spin field through an explicit stochastic differential. The reconstruction is singular near collinear orientations, but is well-defined after localization and has exactly Brownian quadratic variation. It supplies a nonlinear static spin functional for the boundary-orientation construction; it does not identify a physical-time dynamics or a Bethe-string counting measure.

## Joint spatial input

Use [the joint boundary-spin law](joint-boundary-spin-law.md), including its microscopic-input extension. For labels $(\xi_i,y_i)$, $\xi_i>0$, put

\[
D_i=\xi_i^2+y_i^2,
\qquad P_i=I-N_iN_i^{\mathsf T},
\qquad R_i v=v\times N_i,
\qquad V_i=\frac{\xi_iP_i+y_iR_i}{D_i}.
\]

The stationary orientations obey

\[
dN_i=V_i\,dW-\frac{N_i}{D_i}\,du.
\tag{1}
\]

The common driver $W$ is the joint scaling limit of the cumulative physical Pauli field $\delta\sum\boldsymbol\sigma_x$ along decreasing $x$, with one spatial step $\delta^2$. It has covariance $dW^\alpha dW^\beta=\delta_{\alpha\beta}\,du$. The physical spin field uses $\boldsymbol S=\boldsymbol\sigma/2$, so its integrated limit is $W/2$, with susceptibility $1/4$ in each component.

All coefficient matrices below are evaluated at the current orientations. Since $R_i^{\mathsf T}=-R_i$, $R_i^{\mathsf T}R_i=P_i$, and $P_iR_i=R_iP_i=R_i$,

\[
V_i^{\mathsf T}V_i=\frac{P_i}{D_i},
\qquad V_i^{\mathsf T}N_i=0.
\tag{2}
\]

## The inverse differential

For two labels define

\[
G=\frac{P_1}{D_1}+\frac{P_2}{D_2}.
\]

For any $v\in\mathbb R^3$,

\[
v^{\mathsf T}Gv
=\frac{|v\times N_1|^2}{D_1}
+\frac{|v\times N_2|^2}{D_2}.
\]

Thus $G$ is invertible exactly when $N_1,N_2$ are not collinear. Multiplying (1) by $V_i^{\mathsf T}$ and summing removes both radial drifts:

\[
\sum_{i=1}^2V_i^{\mathsf T}\,dN_i=G\,dW.
\]

Consequently

\[
\boxed{
dW=G^{-1}\left(V_1^{\mathsf T}\,dN_1+V_2^{\mathsf T}\,dN_2\right).
}
\tag{3}
\]

Equation (3) is an Itô differential, with the two correlated semimartingale integrators treated together. There is no omitted drift term: its cancellation is the second identity in (2).

The same construction works with any finite family for which $\sum_iP_i/D_i$ is invertible. Two distinct labels are already sufficient almost surely in stationarity.

## Collinear configurations are inaccessible

Set $z=N_1\cdot N_2$, $A=\xi_1\xi_2$, and

\[
B=\xi_1^2+\xi_2^2+(y_1-y_2)^2.
\]

For distinct labels $B>2A$. The exact pair generator derived in the joint-law note is

\[
\mathcal L_zf
=\frac{A(1+z^2)-Bz}{D_1D_2}f'
+\frac{(1-z^2)(B-2Az)}{2D_1D_2}f''.
\tag{4}
\]

Its invariant density is

\[
\rho(z)=\frac{B^2-4A^2}{2(B-2Az)^2},\qquad -1<z<1.
\tag{5}
\]

Both endpoints are inaccessible from the interior. For example, its scale density is proportional to

\[
\exp\left[-\int^z\frac{2b(v)}{\sigma(v)^2}\,dv\right]
\propto\frac{B-2Az}{1-z^2},
\]

which has divergent integral at both endpoints. Equivalently, near $z=1$ the distance $1-z$ has the leading squared-Bessel boundary coefficients of dimension two. Starting with (5), the process therefore stays in $(-1,1)$ on every finite interval almost surely.

Continuity implies that on each compact interval its distance from the collinear set has a positive random minimum. Localize first to $1-z^2\geq\varepsilon$ to define (3), then let $\varepsilon\downarrow0$.

## Exact covariance despite a singular inverse

Let $\mathsf V$ be the $6\times3$ matrix obtained by stacking $V_1,V_2$, and let $\mathsf A=G^{-1}(V_1^{\mathsf T},V_2^{\mathsf T})$. Then

\[
\mathsf A\mathsf V=I_3,
\qquad
\mathsf A(\mathsf V\mathsf V^{\mathsf T})\mathsf A^{\mathsf T}=I_3.
\tag{6}
\]

Thus the localized integral in (3) has quadratic variation $uI_3$ on its stopped interval. Its limit recovers the original $W$ in local $L^2$. It would be incorrect to treat the two integrators as independent or to estimate their inverse coefficients separately: their shared noise is essential to the cancellation in (6).

The inverse is nevertheless poorly conditioned near collinearity. Its smallest eigenvalue is proportional to $1-z$ near $z=1$ and to $1+z$ near $z=-1$, with label-dependent positive constants. Since (5) is positive at both endpoints,

\[
\mathbb E\operatorname{tr}(G^{-1})=+\infty.
\tag{7}
\]

This is a static conditioning singularity, not a temporal logarithmic correction. Equation (6) explains why it does not prevent exact noise reconstruction.

## What is constructed

The synchronous contraction proved in the joint-law note makes the stationary carrier family a measurable functional of its two-sided common input noise, with the causal direction set by decreasing physical position. Conversely, (3) determines that noise's increments from any two distinct stationary carrier paths. An overall additive constant of the cumulative Brownian field remains irrelevant to its white-noise derivative.

This completes a static relation between the microscopic Gaussian spin field and the joint nonlinear boundary-orientation field. The auxiliary labels are defined by the exact unitary charge construction. No identification with independent giant-particle counts is needed, and none is inferred.

The stationary KPZ problem still requires the evolution of these fields under the XXX Hamiltonian on the $\delta^{-3}$ time scale. The spatial stochastic parameter $u$ and the Brownian driver in (1) do not supply that physical-time law.
