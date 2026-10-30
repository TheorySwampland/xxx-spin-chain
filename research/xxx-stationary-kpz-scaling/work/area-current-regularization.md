# Area regularization of the carrier current

Date: 2026-10-29. Status: analytic geometric regularization and a measure-theoretic obstruction, not independently reviewed. No numerical computation was performed.

## Result

The weak current operator in [the current-form calculation](weak-current-form.md) is exactly the response to an antisymmetric shift of the second spatial Brownian level. This gives a controlled regularized equation for every fixed positive carrier label and an explicit additional term in the stochastic Lax connection.

The same interpretation gives a concrete obstruction to a stationary physical-time closure: a nonzero area shift leaves the Brownian path unchanged but moves its enhancement off the measurable graph of canonical Lévy area. Its law is mutually singular to canonical enhanced Wiener measure. Small-loop approximations realize the shift, but their Cameron–Martin energy diverges linearly with the ultraviolet cutoff.

There is a closed skew-adjoint half-density transport on each fixed finite carrier Hilbert space. Its necessary zeroth-order correction destroys the unital derivation property whenever the current score is nonzero. Thus this Hilbert-space completion is not a Hamiltonian evolution of observables.

These results provide a regularization with estimates and identify what it fails to preserve. They do not construct the microscopic physical-time scaling limit.

## Area convention and current insertion

Let \(\boldsymbol W=(W,\mathbb W)\) be the canonical Stratonovich Brownian rough path on a fixed spatial interval \([0,T]\), with

\[
\mathbb W_{s,t}^{bc}
=\int_s^t(W_u^b-W_s^b)\circ dW_u^c.
\tag{1}
\]

Take a deterministic bounded control \(b(u)\in\mathbb R^3\), and define an antisymmetric second-level perturbation

\[
\Gamma^{bc}(u)=-\frac12\epsilon_{\alpha bc}b_\alpha(u),
\qquad
\mathbb W_{s,t}^{bc,\tau}
=\mathbb W_{s,t}^{bc}
+\tau\int_s^t\Gamma^{bc}(u)du.
\tag{2}
\]

The first level remains \(W\). Chen's relation and the geometric symmetry condition remain valid because the added second-level increment is additive and antisymmetric.

For the common carrier vector fields \(\mathbb V_b\), the second-order expansion of an observable is

\[
F(N_t)=F(N_s)+\mathbb V_bF\,W_{s,t}^b
+\mathbb V_b\mathbb V_cF\,\mathbb W_{s,t}^{bc}
+\text{higher order}.
\]

Consequently (2) adds the drift

\[
\tau\sum_{b,c}\Gamma^{bc}\mathbb V_b\mathbb V_c
=-\frac\tau4\epsilon_{\alpha bc}b_\alpha
[\mathbb V_b,\mathbb V_c]
=\tau\,b_\alpha\mathscr J_\alpha.
\tag{3}
\]

The rough-path translation theorem promotes this expansion to equality of the corresponding differential equations. The needed second-level case is included in [Friz–Oberhauser, *Non-standard approximations of the Itô map*, Theorem 2](https://arxiv.org/pdf/0808.0337). The local sign and coefficient in (3) are fixed here by convention (1).

For one label \((\xi,y)\), write \(D=\xi^2+y^2\),
\(P_n=I-nn^{\mathsf T}\), and \(R_nv=v\times n\). The controlled carrier equation is

\[
\boxed{
dN^{\tau}
=\frac{\xi P_{N^{\tau}}+yR_{N^{\tau}}}{D}\,dW
-\frac{N^{\tau}}D\,du
+\tau b_\alpha(u)\mathscr J_\alpha(N^{\tau})du,
}
\tag{4}
\]

where

\[
\mathscr J_\alpha
=\frac{\xi y}{D^2}G_\alpha
-\frac{\xi^2-y^2}{2D^2}R_\alpha.
\tag{5}
\]

Here \(G_\alpha=\nabla n_\alpha\cdot\nabla\) and
\(R_\alpha=(e_\alpha\times n)\cdot\nabla\). Both terms are tangent to the sphere. The parameter \(\tau\) controls a spatial area deformation; it is not identified with Hamiltonian time.

## Explicit Lax regularization

The stochastic spin Lax matrices are

\[
A_b(z)=-\frac{i\sigma_b}{2z},
\qquad z=y+i\xi.
\]

For a column spinor or a matrix cocycle with left multiplication, the state-vector bracket has the opposite sign to the matrix commutator. The area translation therefore contributes

\[
-\frac12\sum_{b,c}\Gamma^{bc}[A_b,A_c]
=-\frac{i\,b\cdot\sigma}{4z^2}.
\]

Thus the exact regularized Lax equation is

\[
\boxed{
dM_z^{\tau}
=-\frac{i}{2z}\sigma\cdot\circ dW\ M_z^{\tau}
-\frac{i\tau}{4z^2}(b\cdot\sigma)M_z^{\tau}\,du.
}
\tag{6}
\]

The added coefficient is traceless, so \(\det M_z^{\tau}=1\). It also preserves the reality relation
\(M_{\bar z}^{\tau}=(M_z^{\tau\dagger})^{-1}\).
Projectivizing the spinor with the sign \(N=-\psi^\dagger\sigma\psi/\|\psi\|^2\) recovers (4)–(5), independently checking the factor in (6).

Equation (6) is an explicit \(z^{-2}\) spatial connection. It does not supply the compatibility equation for physical Hamiltonian time.

## Finite-label estimate and tightness

For fixed positive labels, (4) has smooth coefficients on a compact sphere product. It has a unique global strong solution, and

\[
|N_i^{\tau}(u)|=1
\]

pathwise. If \(\tau\) ranges over a compact set and \(b\) is uniformly bounded, every finite label family has the increment estimate

\[
\mathbb E|N_i^{\tau}(u)-N_i^{\tau}(v)|^p
\leq C_{p,T}|u-v|^{p/2},
\qquad p\geq2.
\tag{7}
\]

The constants depend on the fixed labels, the control bound, and the interval. Bounded diffusion and drift coefficients give (7) directly from the martingale moment inequality. Hence these carrier paths are uniformly tight in every Hölder topology with exponent below \(1/2\), after taking a larger moment order if needed. Ordinary SDE stability also gives, for two deformation parameters,

\[
\mathbb E\sup_{u\leq T}|N_i^{\tau}(u)-N_i^{\tau'}(u)|^2
\leq C_T|\tau-\tau'|^2\|b\|_{L^1(0,T)}^2.
\tag{8}
\]

There is a corresponding explicit Lax second-moment bound. The Itô drift in (6) is

\[
-\frac{3}{8z^2}I-\frac{i\tau}{4z^2}b\cdot\sigma.
\]

Writing \(D=|z|^2\), Itô's formula for the squared Frobenius norm gives

\[
\boxed{
\mathbb E\|M_z^{\tau}(u,0)\|_F^2
\leq2\exp\!\left[
\frac{3\xi^2}{2D^2}u
+\frac{|\tau\xi y|}{D^2}\int_0^u|b(v)|dv
\right].
}
\tag{9}
\]

Indeed the matrix in the quadratic-form drift is
\(3\xi^2I/(2D^2)-\tau\xi y(b\cdot\sigma)/D^2\).
The area term is skew-Hermitian at \(y=0\), so it contributes no norm growth there.

These bounds are a controlled regularization on every spectral set separated from \(z=0\). They are not uniform at the fundamental-spin boundary, where the coefficients in (4) and (6) diverge.

## Canonical enhancement obstruction

The canonical Brownian rough path is not an independent pair of first- and second-level variables. A measurable version of its Lévy area is obtained from dyadic polygonal approximations of the Brownian path. Thus its probability law is supported on a measurable graph

\[
\mathcal G=\{(w,\mathbb w):\mathbb w=\mathcal A(w)\},
\tag{10}
\]

where \(\mathcal A\) is the canonical lift on a full Wiener-measure set.

For a nonzero deterministic area control, choose a rational interval on which
\(\int\Gamma\ne0\). The translation (2) fixes the first level and shifts the second level on that interval. Its image of \(\mathcal G\) is disjoint from \(\mathcal G\) whenever \(\tau\ne0\). Consequently

\[
\boxed{
(\Theta_\tau)_*\mu_{\mathrm{Brownian\ rough\ path}}
\perp\mu_{\mathrm{Brownian\ rough\ path}}
\qquad(\tau\ne0).
}
\tag{11}
\]

The obstruction is stronger than failure of a square-integrable current. A vertical area translation is not even a nonsingular transformation of canonical enhanced Wiener measure, so it cannot act as a measure-preserving Koopman flow there.

More generally, a measure-preserving transformation that fixes every first-level noise cylinder must fix the entire Brownian path almost surely. Every canonical carrier and finite-interval Lax cocycle is a measurable functional of that path. Such a transformation therefore fixes these observables as well. It cannot simultaneously realize a nonzero vertical carrier response while preserving the canonical relation between the noise and its enhancement.

## Explicit loop approximation and energy cost

The area-deformed equation nevertheless has a concrete approximation by ordinary first-level paths. For a constant control vector \(b\ne0\), partition \([0,T]\) into \(n\) intervals of length \(\Delta=T/n\). On each interval add a deterministic circular loop, in the plane perpendicular to \(b\), based at zero and returning to zero. Choose its orientation and radius so that its signed area is

\[
\frac{|\tau b|\Delta}{2},
\]

with the antisymmetric sign specified in (2). The loop radius is

\[
r_n=\sqrt{\frac{|\tau b|\Delta}{2\pi}}.
\]

Let \(h_n\) be the concatenation of these loops. Then

\[
\|h_n\|_\infty=O(n^{-1/2}),
\qquad
\int_0^T|h_n(u)|^2du=O(n^{-1}).
\tag{12}
\]

Its own second level converges to the prescribed additive area. The Brownian cross terms vanish: on full mesh intervals, integration by parts writes them as stochastic integrals against \(h_n\), whose second moments are bounded by a constant times \(\int|h_n|^2\). On an interval of length \(\ell\), the based cross terms have second moments bounded by \(C\min(\ell^3/\Delta,\Delta\ell)\leq C\ell^2\). Gaussian higher moments give uniform Hölder tightness, while the fixed-interval variance tends to zero. It follows that the canonical lifts of \(W+h_n\) converge in probability to (2) in every \(\alpha\)-Hölder rough-path topology with \(1/3<\alpha<1/2\). Equivalently one can use the loop-insertion approximation in the rough-path translation theorem cited above.

The energy cost is explicit. A circle of area \(A\) traversed over time \(\Delta\) has Cameron–Martin energy \(4\pi|A|/\Delta\). Therefore

\[
\boxed{
\int_0^T|\dot h_n(u)|^2du
=2\pi|\tau b|n.
}
\tag{13}
\]

This order cannot be improved within closed-loop approximations having the same area in each mesh cell. For any closed planar loop, translate its mean to zero and use periodic Poincaré followed by Cauchy–Schwarz:

\[
|A|\leq\frac12\|h\|_{L^2}\|\dot h\|_{L^2}
\leq\frac{\Delta}{4\pi}\int_0^\Delta|\dot h|^2.
\tag{14}
\]

Thus each cell requires at least the energy in (13). Although every finite-\(n\) shifted Wiener law is equivalent to Wiener measure, its relative entropy is

\[
\boxed{
\operatorname{Ent}(\operatorname{Law}(W+h_n)\mid\operatorname{Law}(W))
=\frac12\|h_n\|_H^2
=\pi|\tau b|n\longrightarrow\infty.
}
\tag{15}
\]

The first-level perturbations vanish, while their second-level action stays finite and their Gaussian energy escapes to the ultraviolet. This is a concrete regularization mechanism for the weak current insertion, together with an explicit reason that it supplies no uniform invariant-measure estimate.

## Why the current insertion is not a time generator

The operator \(\mathscr J_\alpha\) describes a current insertion. Taking it as a physical-time generator already conflicts with equilibrium invariance. For one carrier under uniform sphere measure,

\[
\boxed{
\int\mathscr J_\alpha n_\beta\,d\omega
=\frac{2\xi y}{3D^2}\delta_{\alpha\beta}.
}
\tag{16}
\]

This is nonzero for \(y\ne0\). The area-regularized spatial equation therefore changes that stationary marginal. At \(y=0\), a single carrier undergoes a rotation and keeps its uniform marginal, but different carrier labels rotate at different rates and generally change their joint equilibrium law.

There is a useful exact Hilbert-space completion of this finite-dimensional operator. Let \(\rho>0\) be the smooth stationary density of a fixed finite carrier family, and let

\[
k_\alpha=-\rho^{-1}\operatorname{div}(\rho\mathscr J_\alpha).
\]

The complete smooth vector field \(\mathscr J_\alpha\) generates a sphere-product flow \(\Phi_\tau\). Define

\[
(U_\tau f)(n)=
\left[\frac{\rho(\Phi_\tau n)|\det D\Phi_\tau(n)|}{\rho(n)}\right]^{1/2}
f(\Phi_\tau n).
\tag{17}
\]

This is a strongly continuous unitary group on \(L^2(\rho)\), with generator

\[
\boxed{A_\alpha=\mathscr J_\alpha-\frac12k_\alpha.}
\tag{18}
\]

The smooth functions form a core, and the closure is skew-adjoint. Thus an explicit closed antisymmetric transport is available on every fixed carrier Hilbert space, with exact norm conservation.

It is a half-density transport, however. Unless \(k_\alpha=0\),

\[
A_\alpha1=-\frac12k_\alpha\ne0,
\qquad
A_\alpha(FG)-(A_\alpha F)G-F(A_\alpha G)
=\frac12k_\alpha FG.
\tag{19}
\]

It is neither unital nor a derivation. Hence the half-divergence counterterm closes the Hilbert-space operator by changing its observable meaning; it does not construct a Hamiltonian flow of the spin algebra.

## Remaining dynamical requirement

The construction isolates a precise choice. The signed-area perturbation reproduces the weak microscopic current operator and has controlled finite-label spatial equations. Its small-loop implementation loses uniform Gaussian energy, and its limiting enhancement law is singular. Its finite-carrier skew-adjoint completion loses the unital derivation property.

A stationary physical-time theory must therefore contain additional compensating structure: a change of the first-level noise together with its enhancement, a genuinely enlarged limiting state with controlled hidden variables, or a renormalized evolution whose invariant measure and algebraic action are proved. The existing weak current form alone selects none of these. In particular finite-label tightness in (7) and the Lax energy bound (9) do not justify a Hamiltonian-time limit at the singular fundamental-spin boundary.
