# Response bootstrap and its present obstruction

Date: 2026-10-29. Status: a controlled two-frequency inequality, consequences of positive spectral calculus, and abstract obstructions to inference from the available transform bounds; not independently reviewed. No numerical calculation was performed.

The positive-power current lower bound does not automatically iterate to a larger exponent. There is, however, a new useful reduction: the same lower bound follows from the slow scalar gauge and an Abel-filtered physical spin, without using the separate iterated vector-current theorem. The resulting inequality keeps both the physical-time buffer and the scalar primitive cost explicit; its full construction is also recorded in [the Abel-scalar bound](abel-scalar-current-bound.md).

Two obstructions can be stated sharply. A lower current-response bound constrains the cost of a gauge primitive in the direction opposite to a constructive slowdown estimate. Independently, the refined scalar Cesàro bounds are compatible with a transform-fixed or exponentially narrow spectral component of size \(a^{-1/2}(\log a)^{1/4}\). Repeated or commuting averages cannot be assumed to remove it. These are obstructions to the proposed bootstrap from those estimates, not impossibility theorems for better microscopic calculations. The [exact scalar-tail cancellation](scalar-tail-cancellation.md) has already improved the former \(1/19\) certified-cost threshold to \(1/11\); all current thresholds below use that refinement.

## A two-frequency inequality using only the scalar slow gauge

Use the scalar density/current gauge of [the power lower-bound note](power-current-lower-bound.md):

\[
q_a^g=q_a+\chi_x-\chi_{x-1},
\qquad
d_a=\sup_p\|\kappa_a^g(p)\|_p^2,
\qquad
H_a=\sup_p\|\chi(p)\|_p^2.
\]

Its density fibers and physical operator norm are uniformly bounded. At the optimized iteration count,

\[
d_a\leq C a^{-1/2}[\log(2a)]^{1/4},
\qquad
H_a\leq C a^5[\log(2a)]^{1/2}.
\tag{1}
\]

Let \(R_a\) be a scalar support buffer suppressing all required tail errors. When \(a\) is polynomial in \(z^{-1}\), it can be chosen with
\(R_a=O(a^{5/2}[\log(1/z)]^{3/4})\).

For the physical spin use the exact Abel gauge at a second frequency \(\eta>0\):

\[
j_\eta=\eta\int_0^\infty e^{-\eta t}\alpha_t(j)\,dt,
\qquad
b_\eta=-\frac{j_\eta}{\eta},
\]

\[
S_\eta=S+b_{\eta,x}-b_{\eta,x-1}
=\eta\int_0^\infty e^{-\eta t}\alpha_t(S)\,dt.
\]

Thus \(\|S_\eta\|_{\rm op}\leq1/2\), its fiber norm is at most \(1/2\), and its full current is \(j_\eta\). Set

\[
D_\eta=\|j_\eta(0)\|_0^2=\eta\widetilde G(\eta).
\tag{2}
\]

The [bounded-anchor comparison](temporal-gauge-bootstrap.md) gives, for any smooth separation profile derivative \(g\),

\[
\int\frac{dp}{2\pi}|\widehat g(p)|^2\|j_\eta(p)\|_p^2
\leq2D_\eta\left(\|g\|_2^2+\eta^{-2}\|\Delta g\|_2^2\right).
\tag{3}
\]

Take a profile \(f\) flat on a plateau covering the scalar and Abel buffers, with smooth tails on length \(h^{-1}\). The Abel locality estimate permits

\[
R_\eta=O\!\left(\eta^{-1}
\log\frac1{z\eta h}\right),
\qquad
\|\Delta f\|_2^2=O(h),
\quad \|\Delta^2f\|_2^2=O(h^3).
\tag{4}
\]

The exact grouped integration by parts is

\[
\mathcal B_f[S_\eta,q_a^g]
=\mathcal B_f[S,q_a]
+\mathcal B_{\Delta_-f}[S,\chi]
+\frac1\eta\mathcal B_{\Delta_+f}[j_\eta,q_a^g].
\tag{5}
\]

The sharp anchored product norm from the power lower-bound note bounds the first term by \(C(\|f\|_2^2+a^2)\). The latter two terms lie outside the contact region. The separated-cluster identity, (3), and the scalar primitive bound therefore give

\[
\|\mathcal B\|_0^2
\leq C\left[
h^{-1}+R_a+R_\eta+a^2+H_ah
+\frac{D_\eta}{\eta^2}h(1+h^2/\eta^2)
\right].
\]

The full continuity equations similarly yield

\[
\|\delta\mathcal B\|_0^2
\leq C\left[d_ah+D_\eta h(1+h^2/\eta^2)\right].
\]

The profile is flat through both buffers, so its current overlap stays bounded below by an absolute positive constant after controlling the exponential tails. Applying the positive resolvent variational inequality proves

\[
\boxed{
\widetilde G(z)\geq
\frac{c z}{
z^2[h^{-1}+R_a+R_\eta+a^2+H_ah]
+d_ah
+D_\eta h(1+h^2/\eta^2)(1+z^2/\eta^2)
}.
}
\tag{6}
\]

All cutoff estimates concern the full trial and its exact commutator. Truncated densities are not assumed conserved. The polynomial prefactors in the spatial and temporal tail bounds are absorbed by the logarithms in the two buffers.

## What the two-frequency inequality proves

Equation (6) gives a second proof of the established endpoint response bound using only the scalar slowdown. Put \(L=\log(1/z)\), choose

\[
a\asymp z^{-4/11}L^{-5/22},
\qquad h\asymp z^{10/11}L^{-2/11},
\qquad \eta=z^{3/4},
\]

and let \(\varepsilon_a=C a^{-1/2}[\log(2a)]^{1/4}\) be the proved upper bound for \(d_a\). There are two exhaustive cases.

* If \(D_\eta\leq\varepsilon_a\), (6) has denominator \(O(z^{12/11}L^{2/11})\). The scalar terms are exactly those in the spatial-gauge proof. In addition, \(h/\eta\to0\), \(z/\eta\to0\), and \(z^2R_\eta=o(z^{12/11}L^{2/11})\).
* If \(D_\eta>\varepsilon_a\), positivity of the current spectral measure gives
  \[
  \widetilde G(z)\geq\frac z\eta\widetilde G(\eta)
  =\frac z{\eta^2}D_\eta
  >\frac z{\eta^2}\varepsilon_a.
  \]
  The right side is of order \(z^{-7/22}L^{4/11}\), which is stronger than the desired endpoint lower bound.

Thus (6) proves

\[
\widetilde G(z)\geq c z^{-1/11}L^{-2/11}
\tag{7}
\]

without an upper bound on the physical spin response and without the explicit vector spatial gauge. This is a simplification of the hypotheses, not an exponent improvement.

More generally, suppose \(d_a\lesssim a^{-\gamma}\), \(R_a\lesssim a^P\), and \(H_a\lesssim a^U\), allowing logarithmic losses. The same construction yields every

\[
\boxed{
p<\min\left\{
\frac{\gamma}{2P+\gamma},
\frac{\gamma}{U+\gamma},
\frac15
\right\}.
}
\tag{8}
\]

For clarity, take \(a=z^{-2p/\gamma}\), \(h=z^{1-p}\), and \(\eta=z^\rho\). In the low case \(D_\eta\lesssim a^{-\gamma}\), the temporal buffer is harmless when \(\rho<1-p\). The high case gives the desired power when \(\rho>(1+3p)/2\). Such a \(\rho\) exists precisely for \(p<1/5\). The scalar mass and primitive costs give the other two restrictions. For the refined scalar family, \(P=5/2\), \(U=5\), and \(\gamma<1/2\); its \(1/11\) threshold is stricter than the temporal restriction.

## Why the existing response lower bound does not improve its own exponent

For the positive current spectral measure,

\[
\widetilde G(z)\geq
\min\left\{\frac z\eta,\frac\eta z\right\}
\widetilde G(\eta).
\tag{9}
\]

Suppose the only new information is \(\widetilde G(\eta)\gtrsim\eta^{-p_0}\), with \(0<p_0<1\). At \(\eta=z^\rho\), the transferred power is
\(\rho(1+p_0)-1\leq p_0\) when \(\rho\leq1\), and
\(1-\rho(1-p_0)\leq p_0\) when \(\rho\geq1\). Spectral comparison alone never increases the known exponent.

Inside (6), a lower bound on \(D_\eta\) increases a denominator cost. It does not provide the upper bound needed to construct a smaller full current. The high/low case split uses positivity to handle this uncertainty, but the scalar locality restrictions in (8) remain unchanged after inserting (7).

The tempting formal rule
\(\widetilde G(z)\gtrsim[z\widetilde G(z)]^{-1/2}\), which would force an exponent at least \(1/3\), omits the temporal contact buffer. At \(\eta=z\), the term \(z^2R_\eta\) in (6) is of order \(z\log(1/z)\); it already exceeds the hoped-for denominator \(z\sqrt{D_z}\) when \(D_z\to0\). Spatial integration by parts controls the large Abel primitive norm but does not by itself shorten this contact buffer.

## A necessary primitive cost from the response lower bound

There is a rigorous implication in the other direction. For any vector-current gauge decomposition

\[
j=\delta b+r,
\qquad
\varepsilon=\|r\|_0^2,
\qquad B=\|b\|_0^2,
\]

positive spectral filtering gives

\[
\boxed{
\sqrt{z\widetilde G(z)}\leq\sqrt\varepsilon+z\sqrt B.
}
\tag{10}
\]

If \(\widetilde G(z)\geq c z^{-p_0}[\log(1/z)]^{-q_0}\), choose \(z\) so that the squared left side is at least \(4\varepsilon\). Equation (10) then proves, for small \(\varepsilon\),

\[
\boxed{
B\geq c'\,
\varepsilon^{-(1+p_0)/(1-p_0)}
[\log(1/\varepsilon)]^{-2q_0/(1-p_0)}.
}
\tag{11}
\]

Applying the established endpoint \(p_0=1/11\), \(q_0=2/11\) yields

\[
\boxed{
\|b\|_0^2\geq c\,
\|j-\delta b\|_0^{-12/5}
\left[\log\frac1{\|j-\delta b\|_0^2}\right]^{-2/5}.
}
\tag{12}
\]

Equivalently, in terms of the squared residual \(\varepsilon\), the cost is \(B\gtrsim\varepsilon^{-6/5}(\log(1/\varepsilon))^{-2/5}\). This is a constraint on every physical spin-current primitive. It does not construct a primitive, and it does not directly apply to a different scalar current without a corresponding scalar response lower bound.

## Repeated transformation averages do not automatically improve the scalar power

Let \(U=\Theta_a\) be one boundary transformation in a translation fiber, and let
\(A_N(U)=N^{-1}\sum_{m=0}^{N-1}U^m\). The refined scalar estimate is

\[
\|A_N(U)\kappa_a\|^2
\leq C\left[N^{-1}+a^{-1}+\frac{N^3\log(2aN)}{a^2}\right],
\qquad N\leq a.
\tag{13}
\]

This family of inequalities alone is compatible with a fixed component of size
\(\varepsilon_a=(\log a/a^2)^{1/4}\). Indeed the abstract unitary spectral measure

\[
d\nu_a(\theta)=\varepsilon_a\delta_0(d\theta)
+(1-\varepsilon_a)\frac{d\theta}{2\pi}
\]

obeys

\[
\int|A_N(e^{i\theta})|^2d\nu_a
=\varepsilon_a+\frac{1-\varepsilon_a}{N}
\leq C\left[N^{-1}+a^{-1}+\frac{N^3\log(2aN)}{a^2}\right].
\tag{14}
\]

To see the last inequality, either \(N\leq\varepsilon_a^{-1}\), when \(N^{-1}\geq\varepsilon_a\), or the cubic term is at least a constant times \(\varepsilon_a\). Every polynomial filter \(P\) with \(P(1)=1\) retains the fixed mass in this example.

Even an additional small fixed-space projection bound would not supply a uniform polynomial iteration rate. Replace the mass \(\varepsilon_a\delta_0\) by \(\varepsilon_a\delta_{e^{-a}}\), and optionally add a fixed mass of order \(a^{-2}\). The same upper estimates hold. A product of Cesàro filters has nonnegative coefficients, total coefficient mass one, and total degree \(D\); consequently

\[
|P(e^{ie^{-a}})-1|\leq De^{-a}.
\]

Every polynomial-degree filter still retains the \(\varepsilon_a\) component asymptotically. The same example works for commuting transforms by placing their small phases on the same component of a joint spectral measure. Marginal estimates and commutativity do not give joint nonconcentration.

The transform-fixed projection and the Hamiltonian-conserved projection must also be distinguished. The exact gauge identity
\((\Theta-I)\kappa=\delta\chi\), together with commutation of \(\Theta\) and \(\delta\), implies
\(P_H\kappa\in\operatorname{Fix}\Theta\). It does not identify the two projections. The known \(a^{-2}\) lower floor from conserved-charge overlaps neither excludes a larger transform-fixed component nor gives a rate for approaching that component.

## The present return majorant has a sharp optimization barrier

There is a more specific obstruction to improving (13) merely by changing positive averaging weights. Let \(p_m\geq0\), \(\sum_mp_m=1\), and set

\[
s=\sum_mp_m^2,
\qquad
M_3=\sum_{m,n}p_mp_n|m-n|^3.
\]

The geometric local return and cubic absolute tail estimate used in the scalar proof give the weighted majorant

\[
\left\|\sum_mp_mU^m\kappa_a\right\|^2
\leq C\left[s+a^{-1}+\frac{\log(2aD)}{a^2}(1+M_3)\right],
\tag{15}
\]

for weights supported in a degree range \(D\) covered by those estimates. The geometric contribution is bounded by \(Cs\) using convolution on \(\ell^2\).

Let \(X,Y\) be independent with law \(p\). For every integer \(L\geq0\), Cauchy–Schwarz gives

\[
\mathbb P(|X-Y|\leq L)
\leq(2L+1)s.
\]

For small \(s\), choose \(L\) proportional to \(s^{-1}\). Then
\(\mathbb P(|X-Y|>L)\geq1/2\), and therefore

\[
M_3\geq c s^{-3}.
\tag{16}
\]

Optimizing the retained majorant \(s+\varepsilon M_3\) cannot produce an order below \(\varepsilon^{1/4}\). With the refined coefficient \(\varepsilon=\log(2aD)/a^2\), this certifies the current \(a^{-1/2}\) slowdown, up to logarithms. The former coefficient \(\log(2aD)/a\) certified only \(a^{-1/4}\); the exact detector/source improvement changed that coefficient. A better filter can change constants or suppress particular frequencies, but the current majorant cannot certify a better power without another sharper return estimate or additional cancellation information.

Products of averages do not save locality. Their total degree is \(D=\sum_j(N_j-1)\), and their gauge primitive contains an average of the first \(D\) transform iterates. Its range cost is of order \(Da^2\). In particular

\[
\prod_{j=0}^{m-1}A_2(U^{2^j})=A_{2^m}(U),
\]

so the natural dyadic product is exactly a single longer average.

Optimizing the original iteration count separately from the auxiliary size does not bypass the same certified-cost barrier. Ignoring logarithms, the retained estimates have

\[
\widehat d=N^{-1}+a^{-1}+N^3/a^2,
\qquad \widehat R=Na^2,
\qquad \widehat H=N^2a^4.
\]

If these estimates are to certify a small value of \(\widehat d\), they require
\(N\geq\widehat d^{-1}\) and
\(a\geq(N^3/\widehat d)^{1/2}\geq\widehat d^{-2}\). Consequently their associated costs satisfy

\[
\widehat R\geq\widehat d^{-5},
\qquad \widehat H\geq\widehat d^{-10}.
\]

Even the favorable denominator containing only
\(2\sqrt{\widehat d}+z\widehat R\) therefore cannot certify a response power above \(1/11\). The former estimates gave \(\widehat R\geq\widehat d^{-9}\), \(\widehat H\geq\widehat d^{-18}\), and the weaker \(1/19\) threshold. These are limitations of the specified error and cost estimates; they do not assert lower bounds on the true current error or on an optimal microscopic locality radius.

## What a stronger scheme must improve

Normalize a candidate simultaneous-current construction by its squared current error \(\varepsilon\). If its support buffer costs \(R\lesssim\varepsilon^{-r}\) and its primitive squared fiber norm costs \(H\lesssim\varepsilon^{-u}\), the spatial product inequality gives the response threshold

\[
p<\frac1{1+\max\{2r,u\}},
\tag{17}
\]

allowing logarithmic margins. The refined scalar family has \(r=5\), \(u=10\), hence \(1/11\). Reaching \(1/3\) through this mechanism would require the much stronger costs \(R\lesssim\varepsilon^{-1}\), \(H\lesssim\varepsilon^{-2}\). A full scalar-current estimate \(D_a\lesssim a^{-2}\) with natural range \(a^2\) and primitive cost \(a^4\) would have exactly these degrees. Such a construction is not supplied by a response lower bound.

The precise missing information can therefore be targeted: a return estimate improving the cubic iteration loss; a weighted return bound that exploits signs rather than absolute values; quantitative joint spectral nonconcentration for several transforms; or a direct natural-range scalar-current gauge with the stronger \(a^{-2}\) error. None follows from (7), (13), or transformation commutativity alone.

## Finite momentum remains a separate contact problem

At total momentum \(k\), using the scalar site as the phase anchor, the scalar density gauge changes its profile coefficient to

\[
\Delta_{-,k}f_r=f_r-e^{-ik}f_{r-1}
=\Delta_-f_r+(1-e^{-ik})f_{r-1}.
\tag{18}
\]

The additional phase term is present even on a flat plateau. Thus the zero-momentum product bound must not simply be reused at finite momentum without retaining that contact term. This is an additional term to handle, not an absolute obstruction: [the patched finite-momentum construction](finite-momentum-slow-gauge.md) subtracts the scalar phase correction on a core profile and controls its boundary and canonical-current costs.

That construction supplies a new finite-momentum constraint, while the marginal spectral counterexamples above explain why its exponent cannot be automatically amplified by iterating the already known averaging bounds. A route to the stationary KPZ profile still needs control of the joint small-momentum, low-frequency limit, beyond the scalar zero-frequency response divergence.
