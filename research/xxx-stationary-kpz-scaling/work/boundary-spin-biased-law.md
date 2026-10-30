# Weak-field spatial law of the boundary spin

Date: 2026-10-29. Status: analytic extension of the boundary-spin embedding and spatial-law calculation, not independently reviewed outside this exploration. No numerical computation was performed.

## Result

Fix \(|b|<1/8\), put \(h=b/a\), and use the boundary spin at \(s=a-1/2\), \(\lambda=a\), in the physical product state \(\omega_h\). The [biased embedding](boundary-spin-algebra.md#biased-state-in-a-controlled-window) identifies its one-boundary state with the auxiliary Gibbs matrix \(\rho_{s,h}\propto e^{2hS^z}\).

At spatial positions \(x=\lfloor a^2y\rfloor\), every fixed noncommutative finite-dimensional moment of \(\boldsymbol B_x/a\) converges to a classical stationary diffusion on \(S^2\). For the process indexed by increasing \(y\), its generator is

\[
\boxed{
\mathcal L_b^{\rightarrow}
=\frac14\Delta_{S^2}
+\frac b2\nabla n_z\cdot\nabla
-\frac b2(\boldsymbol e_z\times\boldsymbol n)\cdot\nabla.
}
\tag{1}
\]

Its invariant probability density relative to uniform sphere measure is

\[
\boxed{\pi_b(\boldsymbol n)=\frac{2b}{\sinh(2b)}e^{2bn_z},}
\tag{2}
\]

with the continuous value one at \(b=0\). The convergence error is \(O(a^{-1})\) for fixed polynomial tests on compact scaled spatial intervals.

The sign of the last term depends on the direction of the spatial coordinate and the unitary convention. Here the finite train is \(U_xU_{x+1}\cdots\), with \(U_x=(1/2+i\lambda+\boldsymbol\sigma_x\cdot\boldsymbol S)/\sqrt{\lambda^2+a^2}\). The auxiliary channel transports an observable from a left boundary to a right boundary; its generator has the opposite precession sign. This distinction is invisible at zero field because the limiting process there is reversible.

This result concerns one carrier label and its weakly biased spatial equilibrium law. It supplies neither a joint law of boundary spins with different auxiliary labels nor a physical-time stochastic equation.

## Exact biased channel

Let \(m=\tanh h\), \(D=\lambda^2+a^2\), and

\[
\mathcal E_{h,\lambda}(X)
=\operatorname{tr}_{1/2}\!\left[(I+m\sigma^z)
U^\dagger(I\otimes X)U\right].
\]

The normalized physical trace is understood. The Pauli expansion in [the zero-field spatial calculation](boundary-spin-spatial-law.md#rank-transfer-under-one-interaction) gives

\[
\boxed{
\begin{aligned}
\mathcal E_{h,\lambda}(X)
={}&X-\frac1{2D}\sum_i[S^i,[S^i,X]]\\
&+\frac mD\left[
\frac12\{S^z,X\}+i\lambda[S^z,X]
+i(S^xXS^y-S^yXS^x)
\right].
\end{aligned}
}
\tag{3}
\]

For example,

\[
\mathcal E_{h,\lambda}(S^\alpha)
=\left(1-\frac1D\right)S^\alpha
+\frac mD\left[
s(s+1)\delta_{\alpha z}
-\frac12\{S^z,S^\alpha\}
-\lambda\epsilon_{z\alpha\beta}S^\beta
\right].
\tag{4}
\]

The channel is unital completely positive and preserves the Gibbs expectation. The latter follows because the joint physical and auxiliary Gibbs matrix is invariant under \(U\), which commutes with \(\sigma^z/2+S^z\).

The same finite-segment representation as at zero field gives the exact ordered recursion

\[
F_1=Q_1,\qquad
F_{r+1}=\mathcal E_{h,\lambda}^{x_{r+1}-x_r}(F_r)Q_{r+1},
\]

\[
\omega_h\!\left[\iota_{x_1}(Q_1)\cdots\iota_{x_m}(Q_m)\right]
=\operatorname{Tr}_s(\rho_{s,h}F_m),
\qquad x_1\leq\cdots\leq x_m.
\tag{5}
\]

The polar term in (3) increases polynomial degree. Consequently a fixed-rank spectral truncation alone would not justify iteration over \(O(a^2)\) sites. The following exact quantization identity controls that iteration without such a truncation.

## Positive coherent-state quantization

Let \(|\boldsymbol n\rangle\) be the spin coherent state pointing along \(\boldsymbol n\in S^2\), and let \(d\omega\) be uniform probability measure. Define

\[
Q_s(f)=(2s+1)\int_{S^2}
f(\boldsymbol n)|\boldsymbol n\rangle\langle\boldsymbol n|\,d\omega.
\tag{6}
\]

Resolution of the identity makes \(Q_s\) unital and positive, hence
\(\|Q_s(f)\|_{\mathrm{op}}\leq\|f\|_\infty\). Define differential operators

\[
G_i=\nabla n_i\cdot\nabla,
\qquad
R_i=(\boldsymbol e_i\times\boldsymbol n)\cdot\nabla.
\]

In particular \(R_z n_x=-n_y\). Rotation covariance and sphere integration by parts give the exact identities

\[
\boxed{
[S^i,Q_s(f)]=-iQ_s(R_i f),\qquad
\{S^i,Q_s(f)\}=Q_s\!\left[2(s+1)n_i f-G_i f\right].
}
\tag{7}
\]

For the second identity, the coherent projector obeys
\(G_i(|\boldsymbol n\rangle\langle\boldsymbol n|)
=\{S^i,|\boldsymbol n\rangle\langle\boldsymbol n|\}
-2sn_i|\boldsymbol n\rangle\langle\boldsymbol n|\), and
\(\operatorname{div}(\nabla n_i)=\Delta n_i=-2n_i\).

The elementary sphere commutators

\[
[-\Delta,n_z]=2n_z-2G_z,
\qquad [-\Delta,G_z]=2n_z\Delta
\]

reduce (3) to an exact differential intertwining:

\[
\boxed{
\mathcal E_{h,\lambda}Q_s(f)
=Q_s\!\left[
f+\frac{1+mn_z}{2D}\Delta f
+\frac mD(aG_z+\lambda R_z)f
\right].
}
\tag{8}
\]

This formula holds for smooth functions of arbitrary harmonic content. It is not an assertion that the expression inside the brackets is itself a positive classical transition operator at finite \(a\).

## Controlled channel limit

More generally, set \(\lambda=\kappa a\) in the finite channel and \(h=b/a\). Define

\[
L_{a,b,\kappa}
=\frac{1+\tanh(b/a)n_z}{2(1+\kappa^2)}\Delta
+\frac{a\tanh(b/a)}{1+\kappa^2}(G_z+\kappa R_z).
\]

Equation (8) says

\[
a^2(\mathcal E_{h,\lambda}-I)Q_s(f)
=Q_s(L_{a,b,\kappa}f).
\]

On every fixed smooth function,

\[
\|L_{a,b,\kappa}f-L_{b,\kappa}f\|_\infty
\leq\frac{C_{b,\kappa}}a\|f\|_{C^2},
\]

where

\[
\boxed{
L_{b,\kappa}
=\frac{\Delta}{2(1+\kappa^2)}
+\frac b{1+\kappa^2}G_z
+\frac{\kappa b}{1+\kappa^2}R_z.
}
\tag{9}
\]

Let \(P_t=e^{tL_{b,\kappa}}\). This is a smooth elliptic diffusion semigroup on the compact sphere. A single step of length \(a^{-2}\) satisfies

\[
\|\mathcal E_{h,\lambda}Q_s(f)-Q_s(P_{a^{-2}}f)\|_{\mathrm{op}}
\leq C_fa^{-3}+C_fa^{-4}.
\]

The first term is the generator comparison; the second is the Taylor remainder for \(P_t\). Apply this estimate successively to \(P_{r/a^2}f\). Their required derivatives are uniformly bounded for \(0\leq r/a^2\leq T\). Since both \(\mathcal E_{h,\lambda}\) and \(Q_s\) are operator-norm contractions, telescoping over \(O(a^2)\) steps proves

\[
\boxed{
\left\|\mathcal E_{h,\lambda}^{\lfloor a^2t\rfloor}Q_s(f)
-Q_s(P_tf)\right\|_{\mathrm{op}}
\leq\frac{C_{f,T,b,\kappa}}a,
\qquad0\leq t\leq T.
}
\tag{10}
\]

The assertion for the half-chain biased boundary variables below uses \(\kappa=1\), where their existence in the specified field window is already established. Equations (8)–(10) also identify the \(\kappa\)-dependence of the finite-carrier channel without asserting a biased half-chain embedding outside that established window.

## Product and terminal Gibbs expectation

Equation (7) also gives exact right multiplication by a normalized spin:

\[
\boxed{
Q_s(f)\frac{S^i}{s+1}
=Q_s\!\left[n_i f-
\frac{(G_i-iR_i)f}{2(s+1)}\right].
}
\tag{11}
\]

Since \((s+1)/a=1+1/(2a)\), iteration of (11) shows that multiplication by any fixed polynomial in \(\boldsymbol S/a\) agrees with multiplication of the sphere symbol, up to \(O(a^{-1})\) in operator norm. The error is controlled by finitely many derivatives of the smooth symbol and the polynomial degree. This applies between each pair of channel steps in (5).

The terminal Gibbs expectation has an exact positive symbol:

\[
\operatorname{Tr}_s(\rho_{s,h}Q_s(f))
=\int_{S^2}f(\boldsymbol n)H_{s,h}(n_z)\,d\omega,
\]

\[
\boxed{
H_{s,h}(z)=\frac{2a\sinh h}{\sinh(2ah)}
(\cosh h+z\sinh h)^{2a-1}.
}
\tag{12}
\]

The coherent expectation of \(e^{2hS^z}\) gives the power in (12), and the auxiliary partition function gives its prefactor. At \(h=b/a\), Taylor expansion uniformly for \(-1\leq z\leq1\) yields

\[
H_{s,b/a}(z)=\frac{2b}{\sinh(2b)}e^{2bz}+O_b(a^{-1}).
\tag{13}
\]

Equations (10)–(13) prove the full ordered-moment limit with \(O(a^{-1})\) error. The channel generator is \(L_{b,1}\), acting on the leftmost retained observable as in (5).

## Spatial direction and invariant measure

The symmetric part of (9) is

\[
\frac1{2(1+\kappa^2)}
\left[\Delta+2b\nabla n_z\cdot\nabla\right],
\]

which is reversible in \(\pi_b\,d\omega\). The rotation \(R_z\) preserves this measure and is skew-adjoint in its \(L^2\) space. Thus \(\pi_b\) is invariant under (9).

There is also an exact finite-spin adjoint identity. Since \(U_{-\lambda}=U_\lambda^\dagger\) and the joint Gibbs state commutes with the unitary,

\[
\operatorname{Tr}_s[\rho_{s,h}\mathcal E_{h,\lambda}(A)B]
=\operatorname{Tr}_s[\rho_{s,h}A\mathcal E_{h,-\lambda}(B)].
\tag{14}
\]

Consequently the process indexed by increasing spatial coordinate has generator

\[
\boxed{
L_{b,\kappa}^{\rightarrow}
=\frac{\Delta}{2(1+\kappa^2)}
+\frac b{1+\kappa^2}G_z
-\frac{\kappa b}{1+\kappa^2}R_z.
}
\tag{15}
\]

At \(\kappa=1\), this is (1). Equivalently, moving in the decreasing spatial direction gives (9). The ordered recursion and the standard forward Markov moment formula agree by (14), rather than by assuming reversibility in the presence of precession.

## Arbitrary word under the biased state

It remains to control products whose positions are not ordered. Let \(d\) be the difference between their largest and smallest site, and suppose \(d\leq Ta^2\). Applying the biased boundary embedding at the rightmost position identifies every such moment exactly with a finite train on \(d\) physical spins and one auxiliary spin in the product Gibbs state.

Relative to normalized trace on this finite system, its density is

\[
\mathcal D_h=(I+\tanh h\,\sigma^z)^{\otimes d}
\otimes\frac{2a\,e^{2hS^z}}{\operatorname{Tr}_s e^{2hS^z}}.
\]

The auxiliary factor has exact squared Hilbert–Schmidt norm

\[
2a\tanh h\,\coth(2ah).
\]

At \(h=b/a\), this gives the uniform bound

\[
\boxed{
\|\mathcal D_h\|_2
\leq K_{b,T}
:=e^{b^2T/2}\sqrt{2|b|\coth(2|b|)}.
}
\tag{16}
\]

The square-root factor has continuous value one at \(b=0\). The estimate depends only on the total spatial spread, not the number or order of retained positions.

For one adjacent interchange let \(C\) be the commutator of two normalized components and let \(A,B\) be the remaining products. They are operator contractions. The [tracial commutator bound](boundary-spin-spatial-law.md#casimir-supermartingale-and-commutator) holds in this same finite-train representation, and hence

\[
\begin{aligned}
|\omega_h(ACB)|
&=|\tau(\mathcal D_hACB)|\\
&\leq\|\mathcal D_h\|_2\|ACB\|_2
\leq\frac{\sqrt2K_{b,T}}a.
\end{aligned}
\tag{17}
\]

Sorting a word of length \(r\) costs at most \(r(r-1)\sqrt2K_{b,T}/(2a)\). This argument uses the tracial norm after inserting the finite density, so it does not presume a right-multiplication contraction in the nontracial Gibbs \(L^2\) norm.

The corresponding biased commutator norm itself also vanishes:

\[
\omega_h(C^\dagger C)
\leq\|\mathcal D_h\|_2\|C^\dagger C\|_2
\leq\frac{2\sqrt2K_{b,T}}a.
\]

Combining (17) with the ordered limit proves the stated convergence of every fixed noncommutative finite-dimensional moment. Compactness of the limiting sphere makes the classical joint laws moment determinate.

## Scope

The weak-field law retains a finite polar drift and an orientation-dependent precession while preserving the exact tilted sphere equilibrium. It reduces to [stationary spherical Brownian motion](boundary-spin-spatial-law.md) at \(b=0\).

The construction uses the bounded boundary-spin embeddings in the corresponding state representations. It does not assume normality of an infinite biased product state in the tracial representation. It also does not identify a boundary carrier with a physical magnetization cell, supply correlations between different carrier labels, or interchange this spatial limit with Hamiltonian-time evolution. Those are distinct remaining requirements for a microscopic KPZ mechanism.
