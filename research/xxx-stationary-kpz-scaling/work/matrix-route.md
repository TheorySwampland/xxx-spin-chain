# Matrix Burgers route

Date: 2026-10-29. Status: exploratory analytic result, not independently reviewed. The [microscopic XXX conjecture](../input/98-xxx-stationary-kpz-scaling.md) remains unresolved. This note investigates the matrix equation suggested by the full spin-vector closure in [the hydrodynamic note](hydrodynamic-route.md). Its identification with the quantum dynamics is an unproved hypothesis throughout.

The matrix formulation leads to a well-defined auxiliary stochastic model on the torus and an exact response representation. It does not inherit the usual scalar Cole–Hopf solution: the integrable one-sided matrix Burgers equations and the positive-matrix stochastic heat equation have different nonlinearities or noise. A direct calculation also rules out interpreting the matrix response as a positive transport kernel.

## Hermitian equation and stationary law

Write

\[
U=\phi I+\sum_{a=1}^3m_a\sigma^a,\qquad
Q(U)=\frac12U^2.
\]

At the special longitudinal coupling \(\lambda=1\), equal component diffusivities and isotropic noise give the formal conservation law

\[
\partial_tU
=D\partial_x^2U-\frac12\partial_x(U^2)
+\sqrt{2D\chi}\,\partial_x\Xi,
\tag{1}
\]

where \(\Xi=\xi_0I+\sum_a\xi_a\sigma^a\) and the four real \(\xi_A\) are independent spacetime white noises. The products in (1) require regularization or renormalization. Its height version is an additive-noise Hermitian matrix KPZ equation.

In a Gaussian-preserving finite Fourier cutoff, the stationary slope density is

\[
d\mu(U)\ \propto\
\exp\left[-\frac1{4\chi}\int\operatorname{tr}(U^2)\,dx\right]dU.
\tag{2}
\]

Thus \(\phi,m_1,m_2,m_3\) have equal static variance \(\chi\). The nonlinear energy cancellation follows directly from cyclicity of trace:

\[
\frac{d}{dt}\frac14\int\operatorname{tr}(U^2)\,dx
=-\frac14\int\operatorname{tr}\!\left[U\,\partial_x(U^2)\right]dx
=-\frac16\int\partial_x\operatorname{tr}(U^3)\,dx=0.
\]

The nonlinear cutoff vector field is divergence-free in the field coordinates; diffusion and noise preserve (2). This is an invariant-law calculation, not a determination of a dynamic correlation.

[Kardar and Zee, equations (10)–(15)](https://arxiv.org/pdf/cond-mat/9507112), study this additive-noise matrix KPZ structure, its Gaussian slope law, and the associated scaling relations. Their calculation does not provide the stationary two-point shape at matrix size two. Their equation (9) also distinguishes generated trace-sector diffusion/noise terms from the traceless sector; suppressing those terms is a large-matrix-size argument and cannot be silently applied at size two.

## A rigorous auxiliary construction

The four-component tensor in (1) satisfies the trilinear condition for coupled KPZ. In components \(u=(\phi,m_1,m_2,m_3)\), the nonzero coefficients of the quadratic flux, written \(Q_A=\tfrac12\Gamma^A_{BC}u_Bu_C\), are

\[
\Gamma^0_{00}=1,\qquad
\Gamma^0_{aa}=\Gamma^a_{0a}=\Gamma^a_{a0}=1
\quad(a=1,2,3).
\tag{3}
\]

After lowering the first index with the equal susceptibility metric, this tensor is fully symmetric. Its common overall sign does not affect the symmetry condition.

[Funaki and Hoshino, equations (1.6)–(1.7) and Theorem 1.3](https://arxiv.org/pdf/1611.00498v2), construct the renormalized coupled KPZ slope process on \(\mathbb T=\mathbb R/\mathbb Z\) with invertible noise matrix and the corresponding whitened trilinear tensor. With time rescaled to their viscosity \(1/2\), isotropic four-channel noise and (3) fit that class. Their invariant slope law is the derivative of a matrix-transformed periodic Brownian bridge. In particular, the zero mode is removed; its covariance agrees with \(\chi I\) on mean-zero tests after matching conventions.

This supplies an existing construction for the auxiliary periodic equation. It does not supply the full-line long-time scaling profile, a thermodynamic-limit estimate, or a derivation of (1) from XXX.

## What the matrix Cole–Hopf transformation actually gives

Consider an invertible smooth matrix \(Z\) solving the deterministic heat equation

\[
Z_t=DZ_{xx}.
\]

For the right logarithmic derivative \(W=Z_xZ^{-1}\),

\[
Z_{xx}Z^{-1}=W_x+W^2,\qquad
W_t=D(W_{xx}+2W_xW).
\]

Thus \(U_R=-2DW\) obeys

\[
\partial_tU_R=D\partial_x^2U_R-(\partial_xU_R)U_R.
\tag{4}
\]

Similarly, \(U_L=-2DZ^{-1}Z_x\) obeys

\[
\partial_tU_L=D\partial_x^2U_L-U_L(\partial_xU_L).
\tag{5}
\]

These are the one-sided noncommutative Burgers equations associated with the matrix heat hierarchy; see [Dimakis and Müller-Hoissen, Section 2](https://arxiv.org/pdf/0811.0110v2).

The flux in (1) instead contains

\[
-\frac12\{U,U_x\}.
\]

The right-hand side of (4) differs from this by \(\tfrac12[U,U_x]\), and (5) differs by its negative. For Hermitian \(U,U_x\), that commutator is anti-Hermitian. The one-sided flow therefore leaves the Hermitian subspace unless \([U,U_x]=0\). In the Pauli decomposition,

\[
[U,U_x]=2i(\boldsymbol m\times\partial_x\boldsymbol m)\cdot\boldsymbol\sigma.
\tag{6}
\]

The discrepancy is exactly the spatial rotation of the spin direction. It vanishes on a common commuting subalgebra, where simultaneous fixed-basis diagonalization reduces the dynamics to scalar equations. Independent transverse noises in (1) do not preserve that subalgebra.

This calculation excludes the standard left or right logarithmic derivative as a linearization of (1). It does not prove that every possible nonlocal transformation is impossible. Projecting the one-sided solution onto its Hermitian part is also insufficient: an anti-Hermitian part is immediately generated by (6), and its subsequent evolution feeds back into the Hermitian part.

## Deterministic Jordan structure

There is still an integrable-looking deterministic structure before diffusion and noise are added. The inviscid equation

\[
U_t+\frac12(U^2)_x=0
\tag{7}
\]

uses the Jordan product \(A\circ B=(AB+BA)/2\). For every positive integer \(n\), smooth solutions satisfy

\[
\partial_t\operatorname{tr}(U^n)
+\frac{n}{n+1}\partial_x\operatorname{tr}(U^{n+1})=0.
\tag{8}
\]

Indeed, trace cyclicity reduces
\(\partial_t\operatorname{tr}(U^n)=n\operatorname{tr}(U^{n-1}U_t)\)
to \(-n\operatorname{tr}(U^nU_x)\). The equation is a matrix Hopf member of the Jordan hydrodynamic hierarchy studied by [Strachan, Section 1](https://arxiv.org/abs/nlin/0010058).

These conservation laws give a possible algebraic starting point. They do not identify the stationary stochastic covariance. Diffusion adds gradient terms to (8), and noise adds both stochastic and Itô terms in any finite cutoff. Dropping them at the scaling level is not justified merely because the inviscid equation has a hierarchy. In particular, inviscid evolution from rough random initial data is not already the stationary forced process.

## Why the positive-matrix heat equation is different

The matrix stochastic heat equation introduced by [Krajenbrink and Le Doussal, equation (1)](https://arxiv.org/html/2410.01764v1) evolves positive-definite matrices with noise of the form

\[
dZ=Z_{xx}\,dt+Z^{1/2}\,dW\,Z^{1/2}.
\tag{9}
\]

Their invariant measure and weak-noise integrability provide a useful neighboring model, but taking \(H=\log Z\) does not produce additive Hermitian white noise.

This follows without evaluating the Itô drift. At an instant when
\(Z=\operatorname{diag}(e^{h_i})\), the Fréchet derivative of the logarithm is

\[
[D\log_Z(E)]_{ij}
=\frac{h_i-h_j}{e^{h_i}-e^{h_j}}\,E_{ij}.
\]

The martingale part of \(E=dZ\) in (9) is
\(E_{ij}=e^{(h_i+h_j)/2}\,dW_{ij}\). Therefore

\[
(dH)_{ij}^{\mathrm{mart}}
=\frac{h_i-h_j}{2\sinh((h_i-h_j)/2)}\,dW_{ij},
\tag{10}
\]

with limiting diagonal coefficient one. The off-diagonal noise amplitude depends on the eigenvalue separation. Additional noncommuting terms also occur in the drift, but (10) alone proves that the model is not the additive-noise height equation associated with (1). Scalar equivalence is recovered at matrix size one.

Consequently neither the invariant positive-cone measure nor weak-noise solvability of (9) is an exact solution of the required matrix covariance.

## Exact response representation

There is a constructive route to the covariance that does not use Cole–Hopf. Work first in a finite Fourier cutoff preserving (2), and use its orthonormal real field coordinates. Gaussian integration by parts in the initial field gives

\[
\mathbb E_\mu[u_A(x,t)u_B(y,0)]
=\chi\,
\mathbb E_\mu\!\left[
\frac{\delta u_A(x,t)}{\delta u_B(y,0)}
\right].
\tag{11}
\]

At finite cutoff, the spatial delta and functional derivative mean their projected kernels; on the zero-mean torus the zero mode is omitted. Future noises are independent of the initial Gaussian field. Formula (11) is an exact finite-dimensional identity, not a closure of a moment hierarchy.

With the same future noise, the tangent perturbation \(V=\delta U\) solves the projected version of

\[
\partial_tV
=D V_{xx}-\frac12\partial_x(UV+VU),
\qquad V(\cdot,0)=T_B\,\delta(\cdot-y),
\tag{12}
\]

where \(T_0=I\), \(T_a=\sigma^a\). Thus the stationary triplet covariance is an averaged matrix transport response in the random background \(U\). A continuum version of (11) requires differentiability or a limiting integration-by-parts argument; no such passage is assumed here.

Spin-rotation covariance gives

\[
\mathbb E[m_a(x,t)m_b(0,0)]=\delta_{ab}C_{\mathrm{s}}(x,t),
\qquad
\mathbb E[\phi(x,t)m_a(0,0)]=0.
\tag{13}
\]

It leaves a separate scalar covariance \(C_0(x,t)\). Equal static susceptibilities do not imply \(C_0=C_{\mathrm{s}}\) at nonzero time. Therefore the full matrix problem has two invariant covariance channels, even before higher response functions are considered.

## Failure of a positive response kernel

For scalar Burgers, the tangent conservation equation preserves a positive initial perturbation and admits a positive advection-diffusion interpretation. Equation (12) lacks the analogous positivity on Hermitian matrices.

The obstruction already occurs for a constant deterministic background
\(U=\operatorname{diag}(v_1,v_2)\), with \(v_1\ne v_2\). Its entries satisfy

\[
\partial_tV_{ij}
=D\partial_x^2V_{ij}
-\frac{v_i+v_j}{2}\partial_xV_{ij}.
\]

Let \(G_t(x)=(4\pi Dt)^{-1/2}\exp[-x^2/(4Dt)]\) and choose the positive matrix-valued initial measure

\[
V(x,0)=\delta(x)
\begin{pmatrix}1&1\\1&1\end{pmatrix}.
\]

Then

\[
V(x,t)=
\begin{pmatrix}
G_t(x-v_1t)&G_t(x-\bar vt)\\
G_t(x-\bar vt)&G_t(x-v_2t)
\end{pmatrix},
\qquad \bar v=\frac{v_1+v_2}{2}.
\]

Its determinant is

\[
\det V(x,t)
=G_t(x-\bar vt)^2
\left[\exp\!\left(-\frac{(v_1-v_2)^2t}{8D}\right)-1\right]<0.
\tag{14}
\]

Thus even a positive rank-one perturbation develops an indefinite matrix density. The calculation also holds with a narrow positive Gaussian initial profile, replacing the heat-kernel variance by the sum of variances, so it does not rely on the delta singularity.

This rules out a direct positive matrix transport kernel for the tangent equation. It does not rule out another probabilistic representation with signed or matrix weights, nor does it disprove positivity of a particular averaged scalar covariance. The XXX problem itself allows signed real-space correlations.

## Research implication

The matrix route now has a precise auxiliary target: identify the large-scale triplet component of the averaged tangent propagator (12), under the stationary four-field law. The known torus construction makes the effective equation more than a purely formal expression, while (4)–(6) and (10) prevent importing solutions of different matrix equations.

No cited construction supplies the Prähofer–Spohn stationary density profile for that triplet channel, and no calculation here excludes it. Even solving this auxiliary profile would leave the separate task of deriving the four-field closure, its coefficients, and its error bounds from the fixed XXX Hamiltonian. Until a microscopic argument selects this model, the matrix route is an exploratory connection rather than a replacement for the exact resolvent program.
