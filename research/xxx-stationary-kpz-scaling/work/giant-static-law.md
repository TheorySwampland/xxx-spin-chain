# Collective static law on a giant-string cell

Date: 2026-10-29. Status: exact spin-representation calculation, exact finite-field thermodynamic identities, and a conditional giant-sector entropy limit. No numerical computation or independent review was performed.

The independent-count obstruction in [the critical-cell note](critical-cell-fluctuation.md) has a concrete collective completion at the level of physical spin: retain the full SU(2) multiplet and its magnetic descendants. Their critical-cell joint law is explicit, nonlinear in the total-spin radius, and contracts exactly to the Gaussian magnetization law. This does not yet construct the joint distribution of all giant-string labels. It identifies a collective degree of freedom that can be subextensive in ordinary thermodynamics but survives the simultaneous cell and field limit.

The full Yang–Yang entropy supplies a second useful constraint. Its relative-entropy functional depends on the fluctuating density of available states. Its quadratic expansion gives the usual dressed susceptibility, while its dilute limit remains coupled rather than an independent Poisson entropy. A finite magnetic tilt also acts as a dilation of the continuum giant labels, and the complete tilted susceptibility has constant mass. This gives an explicit source-dependent cancellation of higher limiting magnetic cumulants.

## Exact SU2 decomposition

Consider \(L\) spin-\(1/2\) sites at infinite temperature with state

\[
\rho_{L,ah}=\frac{e^{2ahM}}{(2\cosh ah)^L},
\qquad M=\sum_{x=1}^LS_x^z,
\qquad a>0.
\tag{1}
\]

The constant \(a\) here is a magnetic-field ratio, not the hydrodynamic length constant in the original conjecture. The calculation depends only on the product state and the SU(2) representation, not on time evolution or a boundary condition for the Hamiltonian.

The tensor product decomposes as

\[
(\mathbb C^2)^{\otimes L}
=\bigoplus_S\mathbb C^{d_L(S)}\otimes V_S,
\]

where \(V_S\) has spin \(S\) and

\[
d_L(S)=
\binom{L}{L/2-S}-\binom{L}{L/2-S-1}
=\frac{2S+1}{L/2+S+1}\binom{L}{L/2-S}.
\tag{2}
\]

To derive (2), the number of states with a fixed \(M=S\) is
\(\binom{L}{L/2-S}=\sum_{J\geq S}d_L(J)\); subtract the same formula at \(S+1\). The allowed \(S,M\) are integers or half-integers according to the parity of \(L\).

The commuting observables \(\boldsymbol M^2\) and \(M\) therefore have the exact joint distribution

\[
\mathbb P_{L,ah}(S,M)
=\frac{d_L(S)e^{2ahM}}{(2\cosh ah)^L},
\qquad -S\leq M\leq S.
\tag{3}
\]

At fixed \(S\), the magnetic partition sum is the full character

\[
\mathcal X_S(ah)
=\sum_{M=-S}^Se^{2ahM}
=\frac{\sinh((2S+1)ah)}{\sinh(ah)}.
\tag{4}
\]

No Bethe completeness assumption is needed for (2)–(4). In the usual algebraic Bethe description, regular on-shell finite-root states are highest-weight states, and their SU(2) descendants are obtained by global lowering, represented by roots at infinity; see [Faddeev's XXX construction](https://arxiv.org/pdf/hep-th/9605187). This connection explains why discarding descendant multiplicities in a root-based coarse description deserves particular attention.

## Critical joint law

Let \(L=L_h=\lfloor\ell h^{-2}\rfloor\), with fixed \(\ell>0\), and define

\[
R_h=hS,\qquad W_h=hM.
\]

For \(S=r/h\), with \(r>0\) in a fixed compact interval, the binomial local limit and (2) give

\[
2^{-L}d_L(S)
=h^2\frac{4r}{\ell}\sqrt{\frac{2}{\pi\ell}}\,
e^{-2r^2/\ell}\,[1+o(1)].
\tag{5}
\]

Also \((\cosh ah)^L\to e^{a^2\ell/2}\). The mesh in both scaled variables is \(h\). Thus (3) converges to the joint density

\[
\boxed{
p_{a,\ell}(r,w)
=\frac{4r}{\ell}\sqrt{\frac{2}{\pi\ell}}\,
\exp\left(-\frac{2r^2}{\ell}-\frac{a^2\ell}{2}+2aw\right)
\mathbf 1_{\{r\geq0,\ |w|\leq r\}}.
}
\tag{6}
\]

The convergence can be completed from the local limit by tightness. In the product state,

\[
\langle\boldsymbol M^2\rangle
=\frac{3L}{4}+\frac{L(L-1)}4\tanh^2(ah).
\]

Hence \(h^2\langle S(S+1)\rangle\) stays bounded, giving tightness of \(R_h\), and \(|W_h|\leq R_h\). The density (6) has total mass one, as the following explicit contraction shows.

Integrating \(r\) from \(|w|\) to infinity yields

\[
\begin{aligned}
p_{W}(w)
&=\sqrt{\frac{2}{\pi\ell}}\,
\exp\left[-\frac{2}{\ell}
\left(w-\frac{a\ell}{2}\right)^2\right],\\
W_h&\Longrightarrow
\mathcal N\!\left(\frac{a\ell}{2},\frac{\ell}{4}\right).
\end{aligned}
\tag{7}
\]

Consequently
\(h(M-L_h\tanh(ah)/2)\Rightarrow\mathcal N(0,\ell/4)\),
including the normalization in the critical-cell note.

Equation (6) is equivalently the radial/longitudinal law of a three-dimensional Gaussian vector with mean \((0,0,a\ell/2)\) and covariance \((\ell/4)I\). This identification does not assert that the three finite-\(L\) spin operators commute. Their scaled commutators vanish in the critical limit, while (3) is already a joint law of exactly commuting observables.

## Nonlinear character and descendant fluctuation

At fixed radius \(R=r\), (6) gives

\[
p(w\mid r)
=\frac{a\,e^{2aw}}{\sinh(2ar)}
\mathbf1_{\{|w|\leq r\}},
\tag{8}
\]

\[
\mathbb E[W\mid R=r]
=r\coth(2ar)-\frac1{2a},
\]

\[
\operatorname{Var}(W\mid R=r)
=\frac1{4a^2}-r^2\operatorname{csch}^2(2ar)>0.
\tag{9}
\]

At \(a=0\), the continuous limit of (8) is uniform on \([-r,r]\), with variance \(r^2/3\). The radial law is

\[
p_R(r)
=\frac{4r}{a\ell}\sqrt{\frac{2}{\pi\ell}}\,
e^{-2r^2/\ell-a^2\ell/2}\sinh(2ar).
\tag{10}
\]

For the reference field \(a=1\), the conditional mean is

\[
r\coth(2r)-\frac12=\frac12q(2r),
\qquad q(\xi)=\xi\coth\xi-1.
\tag{11}
\]

This is the same character-derivative function that appears in the giant dressed spin, with the representation label \(\xi=2r\). It is a relation between explicit functions, not an identification of a cell's total-spin radius with one Bethe string.

The descendant deficit \(D=S-M\) has nontrivial critical fluctuations:

\[
hD\Longrightarrow R-W,\qquad
\mathbb E[R-W\mid R=r]
=r-r\coth(2ar)+\frac1{2a}.
\tag{12}
\]

Both its mean and conditional variance are of order one for fixed nonzero \(r,a\). Thus \(D\) is of order \(h^{-1}\), exactly the order retained in the scaled block spin.

The order of limits explains why this degree of freedom can be missed. At fixed \(h>0\) and an extensive \(S\), the conditional deficit has the asymptotic geometric distribution

\[
\mathbb P(D=d\mid S)
\longrightarrow(1-e^{-2ah})e^{-2ahd},
\]

with mean \((e^{2ah}-1)^{-1}\), finite compared with \(L\). It is thermodynamically subextensive. At \(L\sim h^{-2}\), however, both the relevant total spin and the mean deficit grow as \(h^{-1}\). Dropping the deficit before taking the simultaneous limit removes a leading collective fluctuation.

Equations (6)–(12) supply an exact nonlinear collective law that recovers Gaussian magnetization without a sum of independent frozen dressed jumps. They do not prove that descendant omission is the sole error in such a jump model: correlated finite-root data and fluctuating dressing also remain possible contributions.

## Full Yang–Yang relative entropy

There is a separate nonlinear structure available before any critical limit. Use finite-field TBA densities \(\rho_s,\rho_s^{\rm h}\), available density \(\rho_s^{\rm t}=\rho_s+\rho_s^{\rm h}\), and filling \(n_s=\rho_s/\rho_s^{\rm t}\). With the sign convention

\[
\rho^{\rm t}=a-T\rho,
\tag{13}
\]

the Yang–Yang entropy is

\[
S_{\rm YY}[\rho]
=\sum_s\int
\left[\rho_s^{\rm t}\log\rho_s^{\rm t}
-\rho_s\log\rho_s
-\rho_s^{\rm h}\log\rho_s^{\rm h}\right]du.
\]

The symbol \(a\) in (13) denotes the bare density of states, unrelated to the magnetic ratio above. One may first impose a finite label cutoff with consistent boundary data and then consider convergent variations; the formulas below are algebraic identities of the constrained entropy.

For a reference macrostate \(\rho_*\), the Bregman divergence of \(-S_{\rm YY}\), restricted to (13), is

\[
\boxed{
\mathcal D_{\rm YY}(\rho\Vert\rho_*)
=\sum_s\int\rho_s^{\rm t}
\left[
n_s\log\frac{n_s}{n_{*,s}}
+(1-n_s)\log\frac{1-n_s}{1-n_{*,s}}
\right]du.
}
\tag{14}
\]

Crucially, the prefactor \(\rho^{\rm t}\) is evaluated at the varied state. It is not fixed at the reference state. Formula (14) follows by differentiating
\(-S_{\rm YY}\) with respect to the pair \((\rho,\rho^{\rm h})\), whose derivatives are \(\log n,\log(1-n)\), and using the affine relation (13). If the reference is a thermal stationary point, its supporting linear functional is precisely the corresponding bare-charge source, so (14) is the excess thermodynamic free-energy functional for admissible variations.

Its Hessian at the reference is

\[
\delta^2\mathcal D_{\rm YY}
=\sum_s\int
\frac{(\delta\rho_s-n_s\delta\rho_s^{\rm t})^2}
{\rho_s(1-n_s)}\,du
=\sum_s\int
\frac{\big[(I+nT)\delta\rho\big]_s^2}
{\rho_s(1-n_s)}\,du.
\tag{15}
\]

For a bare charge \(q^{\rm bare}\), expressing its linear variation in the normal coordinates
\(\delta b=(I+nT)\delta\rho\) produces the dressed charge

\[
q^{\rm dr}=(I+Tn)^{-1}q^{\rm bare}.
\]

This recovers the usual quadratic susceptibility
\(\sum_s\int\rho_s(1-n_s)(q_s^{\rm dr})^2du\).
Thus the dressed independent Gaussian mode formula is the Hessian of a coupled nonlinear entropy. It is not a statement that finite source tilts can keep both the charge and available-state density fixed.

## Conditional giant entropy

Suppose on a compact giant-label set a class of varied macrostates has

\[
n_s=h^2\mathsf n(\xi,y)+o(h^2),\quad
n_{*,s}=h^2\mathsf n_*(\xi,y)+o(h^2),\quad
\rho_s^{\rm t}=h^2\mathsf r[\mathsf n](\xi,y)+o(h^2),
\]

with sufficient uniformity and positive bounds. Here
\((\xi,y)=((s+1)h,hu)\). Expanding the Bernoulli divergence in (14), using a cell of length \(\ell h^{-2}\), gives the compact-sector candidate

\[
L_h\mathcal D_{\rm YY}
\longrightarrow
\ell\int\mathsf r[\mathsf n]\,
\left[
\mathsf n\log\frac{\mathsf n}{\mathsf n_*}
-\mathsf n+\mathsf n_*
\right]d\xi\,dy.
\tag{16}
\]

The formula looks like Poisson relative entropy only if one hides the state dependence of \(\mathsf r[\mathsf n]\). The available-state functional must be obtained from the dressed Bethe constraint and the matching to smaller strings. The small-\(\xi\) boundary, all-label convergence, and the finite-cell prefactor are not supplied by this compact-sector expansion. Moreover, the limiting cost in (16) is of order one: no diverging large-deviation parameter remains at a fixed critical cell, so exponentiating this functional does not by itself specify the probability measure or justify a saddle approximation. Equation (16) is an explicit candidate entropy functional, not a constructed probability measure on critical giant occupations.

A neighboring primary result confirms the relevance of this distinction. [Bastianello, Krajnik and Ilievski, equation (5) and the semiclassical supplement](https://arxiv.org/html/2404.12106v2), derive an unconventional soliton entropy coupled through \(\rho^{\rm t}=a-T\rho\) for classical Landau–Lifshitz magnets. Its relative entropy has the same available-state dependence. Their classical-spin pressure differs from the quantum spin-\(1/2\) pressure, so that ensemble cannot simply be transplanted as the required giant-cell law.

## Magnetic tilt as a dilation of the giant labels

The complete thermal path already supplies a nontrivial contraction identity. Retain the base labels \(\xi=(s+1)h,y=hu\), but change the actual field to \(ah\). With \(r,N,q,W\) from [the giant-string measure](giant-string-measure.md), the continuum quantities in these fixed labels transform as

\[
\mathsf n_a(\xi)=a^2\operatorname{csch}^2(a\xi),\qquad
\mathsf r_a(\xi,y)=a^2r(a\xi,ay),
\]

\[
\mathsf N_a(\xi,y)=a^4N(a\xi,ay),\qquad
\mathsf q_a(\xi)=\frac{q(a\xi)}a.
\tag{17}
\]

Consequently the susceptibility density is

\[
\mathsf W_a=\mathsf N_a\mathsf q_a^2
=a^2W(a\xi,ay),\qquad
\int\mathsf W_a\,d\xi\,dy=\frac14.
\tag{18}
\]

The invariance of the integral is an exact change of continuum variables. Its infinitesimal form is

\[
\partial_a\mathsf W_a
=\frac1a\,\nabla_{(\xi,y)}\cdot
\big((\xi,y)\mathsf W_a\big),
\tag{19}
\]

whose integrated boundary contribution vanishes, equivalently by the finite mass and the dilation formula. Thus nonlinear changes of occupation, available-state density, and dressed spin cancel in the total susceptibility. Freezing those factors separately destroys the identity.

For a real source \(\theta\) for
\(Z_h=h(M-L_hm_h)\), the physical tilt is \(a=1+\theta/2\). At every finite \(h\),

\[
\frac{d^2}{d\theta^2}
\log\langle e^{\theta Z_h}\rangle_h
=h^2L_h\,\operatorname{Var}_{ah}(S_0^z)
=\frac{h^2L_h}{4\cosh^2(ah)}.
\]

Equations (17)–(18) express the limiting right side as
\(\ell\int\mathsf W_a=\ell/4\). Integrating twice, with the centered value and first derivative zero at \(\theta=0\), yields

\[
\log\langle e^{\theta Z_h}\rangle_h
\longrightarrow\frac{\ell\theta^2}{8}.
\tag{20}
\]

This is a source-dependent thermodynamic mechanism for the Gaussian contraction. It does not postulate independent giant counts. The constant susceptibility along the whole tilted path, rather than only its value at \(\theta=0\), is what removes all higher limiting cumulants.

## Remaining construction

There are now two explicit positive static constraints for a giant fluctuation theory:

* The complete cell must reproduce the SU(2) joint law (6), including its descendant conditional distribution (8). A highest-weight or fixed-orientation cell alone is insufficient at this scale.
* Its nonlinear occupation measure must reproduce the full entropy or tilt contraction, including available-state variation and the dilation identity (18), not merely the Hessian at one state.

What remains missing is a joint measure of the spatially resolved giant labels, the collective spin orientation, and any fast-background data, with a well-defined nonlinear magnetization functional. Equations (6) and (14)–(20) constrain that measure but do not determine it uniquely. In particular, a block's total-spin radius has not been identified with a local functional of giant-string counts, and subextensive Bethe counting corrections need uniform control before a thermodynamic entropy can be used at the critical cell scale.

These results address a static requirement for a proposed dynamical derivation. They do not establish the XXX two-point scaling limit, choose its profile, or imply convergence of a full stochastic process.
