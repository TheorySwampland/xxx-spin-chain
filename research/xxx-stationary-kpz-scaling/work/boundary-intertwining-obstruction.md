# Boundary compensation and deterministic source intertwining

Date: 2026-10-30. Status: exact conditional-kernel obstruction and local generator classification, not independently reviewed. No numerical computation was performed.

Changing the positive append kernel from a periodic to an open chain removes one averaged boundary torque, but does not produce an exact Markov intertwining. An explicit mixed spin test detects the remaining defect. More generally, a stationary Markov extension that conditionally intertwines into the deterministic Ishimori flow must make the old physical spins an autonomous factor. Any local compensator must therefore remove the new boundary's feedback on those spins pointwise.

This obstruction includes arbitrary conditional boundary laws and additional matrix boundary variables, provided the kernel preserves the old physical spin sources pointwise. It does not exclude an intertwining that is non-isometric on those sources, equality only of stationary two-point functions, or a controlled asymptotic kernel at growing spatial scales.

## The open-chain defect

Let $n$ be the last old spin of an open chain and let $r$ be an appended independent uniform spin. Denote conditional integration over $r$ by $K$. The added Ishimori bond contributes

\[
X_n(n,r)=\kappa\frac{n\times r}{1+n\cdot r},
\qquad
X_r(n,r)=\kappa\frac{r\times n}{1+n\cdot r}
\tag{1}
\]

to the two coordinate drifts. Both have finite first moment under the product sphere law, although their second moment diverges.

For an observable depending only on the old spins, averaging the new torque gives $KX_n=0$. This explains why the first conditional derivative of an old coordinate agrees with its open-chain derivative. It is not the generator identity required for an intertwining on the full extended state.

Take fixed vectors $a,b\in\mathbb R^3$ and the mixed test

\[
F(n,r)=(b\cdot n)(a\cdot r).
\]

Then $KF=0$. Rotation symmetry about $n$ gives

\[
\boxed{
\int_{S^2}\frac{(n\times r)(a\cdot r)}{1+n\cdot r}\,d\omega(r)
=\frac12 n\times a.
}
\tag{2}
\]

For example, in coordinates with $n=e_3$, the tangential coefficient is
$\mathbb E[r_1^2/(1+r_3)]=\tfrac12$. The apparent longitudinal singularity is removed by the cross product, so the displayed vector integral is absolutely convergent.

The $r$-drift in (1) has zero divergence in the $r$ sphere: it is rotation about $n$ multiplied by a function of the conserved quantity $n\cdot r$. Its integral against a derivative therefore vanishes. If $A_{m old}$ is the old open-chain generator and $A_{m new}$ the extended one, (2) yields

\[
\boxed{
K A_{m new}F-A_{m old}KF
=\frac\kappa2 n\cdot(a\times b).
}
\tag{3}
\]

Thus the open append kernel fails already on a bounded mixed observable. This is distinct from the first-coordinate periodic defect in [the Potapov kernel comparison](potapov-kernel-comparison.md).

More generally, for $F=f(\text{old spins})(a\cdot r)$, the extra term is

\[
\frac\kappa2(n\times a)\cdot\nabla_nf.
\tag{4}
\]

A compensator acting only on the auxiliary spin produces a term proportional to $f$, not to its arbitrary old-spin gradient. It cannot cancel (4) on every such test. In particular, an auxiliary heat bath preserving the conditional uniform law has $KC=0$ and supplies no cancellation at all.

## A general conditional-kernel theorem

Let $(X,\mu)$ be the old probability space, carrying a deterministic measure-preserving flow with Koopman group $U_t$. Let $(Y,\nu)$ be an extension with a measurable projection $\pi:Y\to X$, satisfying $\pi_*\nu=\mu$. Additional boundary data may be finite-dimensional matrices, infinitely many variables, or a state-dependent conditional law.

Define

\[
Jf=f\circ\pi,
\qquad K=J^*,
\qquad KJ=I.
\tag{5}
\]

Thus $J$ is an isometry and $K$ is conditional expectation onto the old state. Let $P_t$ be any stationary Markov semigroup on $(Y,\nu)$, so it contracts $L^2(\nu)$. Suppose

\[
K P_t=U_tK,\qquad t\geq0.
\tag{6}
\]

Then necessarily

\[
\boxed{P_tJ=JU_t.}
\tag{7}
\]

The proof is norm saturation. For every $f\in L^2(\mu)$,

\[
\|f\|_2=\|U_tf\|_2
=\|KP_tJf\|_2
\leq\|P_tJf\|_2
\leq\|Jf\|_2=\|f\|_2.
\]

All inequalities are equalities. Since $JK$ is the orthogonal projection onto $\operatorname{Ran}J$, equality in the conditional-expectation contraction places $P_tJf$ in that range. Its conditional expectation is $U_tf$, proving (7).

This argument does not assume the extension is Hamiltonian or invertible. A stochastic boundary compensator cannot evade it while maintaining stationarity and the full conditional intertwining (6).

Positivity makes the consequence pathwise. For bounded real $f$, (7) applied to $f$ and $f^2$ gives

\[
P_t[(Jf)^2]-(P_tJf)^2=0.
\tag{8}
\]

Thus the old observable at time $t$ has zero conditional variance given the extended initial state and equals its old deterministic evolution. A countable separating family gives the same assertion for the complete old configuration. For standard continuous-path realizations, rational times determine the corresponding autonomous path factor.

## A sharper unit-spin source statement

Full observable intertwining is stronger than needed if all three components of the physical unit spin are retained. Suppose a positive kernel, followed by an extended Markov evolution, satisfies for one site

\[
\mathbb E[N_j(t)\mid x]=n_j^{\rm old}(t;x)
\tag{9}
\]

for almost every old initial configuration $x$, where both the future physical spin $N_j(t)$ and the deterministic old spin on the right have length one. Then

\[
\mathbb E\left[
|N_j(t)-n_j^{\rm old}(t;x)|^2\mid x
\right]
=1-2|n_j^{\rm old}(t;x)|^2+1=0.
\]

Consequently

\[
\boxed{N_j(t)=n_j^{\rm old}(t;x)\quad\text{almost surely}.}
\tag{10}
\]

This is simply the equality case of Jensen's inequality on the unit sphere. It uses the conditional means of all three components, not a full algebra of test functions. Applying it site by site forces an autonomous old spin configuration.

The same argument at $t=0$ has a useful implication. Any positive initial kernel preserving all three unit-spin coordinates pointwise must preserve those spins almost surely. Such a kernel is necessarily an extension by additional data on each physical-spin fiber; it is not a noisy modification of the retained spins. Hence a state-dependent boundary conditioning does not avoid the extension structure in (5) when this exact source-preservation requirement is imposed.

By contrast, an identity only of equilibrium covariances

\[
\mathbb E[N_j(t)N_k(0)]
=\mathbb E[n_j^{\rm old}(t)n_k^{\rm old}(0)]
\]

does not imply (9). No norm-one conditional mean is supplied by such an integrated identity. The theorem therefore does not exclude a source-specific positive representation of two-point functions or a limiting profile correspondence.

## Consequence for a local compensator

Suppose the extended generator is the genuine enlarged-chain Ishimori generator plus a local Markov compensator. If (6), or the unit-spin source property (9) at every site, holds, then on old smooth observables its action must be exactly

\[
\mathcal L(f\circ\pi)=(A_{m old}f)\circ\pi.
\tag{11}
\]

For a diffusion with vector fields $X_\ell$ and a jump kernel, the carré du champ on an old observable is a sum of nonnegative terms:

\[
\Gamma_{\mathcal L}(Jf)
=\sum_\ell|X_\ell(Jf)|^2
+\int|f(\pi y')-f(\pi y)|^2\,\mathsf q(y,dy').
\tag{12}
\]

The old Hamiltonian generator is a derivation, so (11) makes (12) zero. Every diffusion direction and every jump therefore preserves the old coordinates. The projected drift must also agree pointwise with the old drift.

For the open-chain extension, the compensator must cancel $X_n(n,r)$ in (1) on the old boundary spin. For a periodic append, it must both cancel the two torques from the fresh spin and restore the old closing bond. Conditional cancellation of their average is insufficient. This classifies all local diffusion/jump compensators under the stated intertwining and source conditions: none can retain feedback from the new boundary into the old physical spins.

If the corrected extension is itself Hamiltonian for the product of the ordinary spin Poisson structures, the conclusion is stronger. The old spin leaves are symplectic. Agreement of the Hamiltonian vector field on every old observable implies

\[
d_{m old}(H_{m ext}-H_{m old})=0.
\]

On each connected nonsingular component,

\[
\boxed{H_{m ext}=H_{m old}+H_{m aux}.}
\tag{13}
\]

Thus a Hamiltonian compensator giving this exact intertwining removes the old–auxiliary interaction altogether. For a non-Hamiltonian Markov extension, an auxiliary variable may still be driven by the old chain, but the feedback into the old chain is absent. Such a skew-product extension is possible; it does not reproduce the longer interacting Ishimori chain.

## Matrix state and semi-infinite boundary

The argument is coordinate independent. The positive matrix norming data reconstruct the ordered spins by the peeling inverse in [the Potapov ensemble](potapov-spin-ensemble.md). Keeping the old spins while adjoining matrix boundary data defines precisely a projection $\pi$ of the type used above. Changing the representation from spin coordinates to residues does not alter its isometry or the norm-saturation argument.

The theorem also applies to infinite probability spaces. If an old semi-infinite selected spin flow is measure preserving, and a stationary boundary kernel retains its physical spins pointwise, the same $L^2$ calculation applies to every bounded cylinder. A choice of conditional boundary law cannot create an exact feedback-preserving intertwining into that deterministic old flow.

This does not prohibit an approximate bulk intertwining whose boundary error vanishes only as the boundary recedes. Proving such a statement would require quantitative control of propagation from the singular boundary over the observation time. It is not a consequence of the first conditional torque cancellation in the open chain.

## Remaining route to a profile kernel

The natural finite append kernel, its open-chain version, and source-preserving local boundary compensators do not give a nontrivial exact Markov reduction of the Ishimori time flow. The obstruction is stronger than the earlier periodic boundary calculation but has a definite source scope.

A viable positive kernel could instead be non-isometric on the retained observable, act nonlocally on a smaller source space, or intertwine only after a controlled hydrodynamic limit. For example a kernel mapping a unit spin to a strict contraction of that vector does not satisfy the equality case in (9); a separate normalization and covariance argument would be required. None of these alternatives is excluded here.

To address the selected-chain KPZ profile, such a construction must still reproduce the normalized coarse-spin covariance on the $t^{2/3}$ index scale. Positivity and spectral stationarity alone do not furnish that comparison. The distinction between a monodromy spectral parameter and a Koopman temporal frequency remains unchanged.
