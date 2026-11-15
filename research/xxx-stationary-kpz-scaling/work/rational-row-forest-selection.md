# Rational row forest selection

Date: 2026-11-15. Status: an exact all-order meromorphic selection and train-interaction theorem, not independently reviewed. No dynamical simulation or approximate calculation was performed. The global contour deformation and stationary KPZ asymptotic remain unresolved.

The full rational coefficient, including both source families and its physical spin mark, has a universal row-pair factor. It proves that a connected block of pair-pole residues survives only when its rows occupy distinct consecutive integer levels. All repeated-level blocks vanish, even when additional shifted divisors pass through the selected forest intersection. For disjoint trains the universal interaction telescopes to a Cauchy determinant. On the centered train contours, that determinant is positive and bounded by the product of the inverse train lengths.

This is a theorem about complete row-pair residue blocks with generic free roots. Source anchors and essential singularities are excluded from the local holomorphic region used in the proof. Their subsequent residues can be taken after the pair block, but taking them first at a coincident singularity is a different operation and is not discarded here.

The source, normalization and microscopic identification are those of [the physical rational source](physical-rational-source.md). The simple generic row-pair pole theorem is established in [the row-train residue note](rational-row-train-residue.md). The actual source divisors are retained as listed in [the source-pole note](rational-source-pole-residue.md).

## Universal row factor

Fix a source sector, generic source coordinates, the counting field, a finite time, and a spatial separation. Let $\mathcal I(w_1,\ldots,w_n)$ denote the complete coefficient integrand, with its row differentials omitted. It may be either the generating integrand or the result of applying the full counting derivative, spatial difference and time subtraction.

On a region excluding all row-source divisors and row essential singularities, there is a symmetric holomorphic function $H$ such that

\[
\boxed{
\mathcal I(w)=H(w)\mathcal U_n(w),
\qquad
\mathcal U_n(w)=
\prod_{i<j}\frac{(w_i-w_j)^2}{(w_i-w_j)^2-1}.
}
\tag{1}
\]

The function $H$ retains the entire source dependence. It is not a product of independent train weights.

To prove (1), write the coefficient as the first determinant $\det M_\kappa$ times the second determinant, the symmetric row phase and the source prefactor. Each determinant is alternating under a row permutation. The first determinant has at most a simple pole on every generic divisor $w_i-w_j=\pm1$, after its duplicate-row cancellation. Multiplying by

\[
D_n(w)=\prod_{i<j}[(w_i-w_j)^2-1]
\]

therefore removes every row-pair pole. The result is holomorphic also at their intersections: the entries are rational in the row variables away from the stated source and essential singularities, and each irreducible shifted linear denominator has already been canceled to its full multiplicity.

The product $D_n\det M_\kappa$ is alternating and holomorphic, hence divisible holomorphically by $\Delta(w)$. The second determinant has the same ordinary row alternation and contributes another $\Delta(w)$. Dividing the product by $\Delta(w)^2$ proves (1), including at intersections of ordinary and shifted diagonals. Counting differentiation, a finite spatial difference, and time subtraction preserve these facts.

## A connected forest intersection

Consider $N$ selected rows. A connected pair-residue tree fixes integer heights $h_i$ through equations

\[
w_j-w_i=\sigma_e,\qquad \sigma_e\in\{-1,+1\},
\tag{2}
\]

one for each tree edge $e=(i,j)$. Choose a root and set its height to zero. The tree determines every $h_i$ uniquely. Write

\[
w_i=u+h_i+\xi_i,
\tag{3}
\]

where the root deviation is zero and the remaining deviations are linear combinations of the $N-1$ independent edge errors. The free root $u$ and all spectator rows are generic, so (1) is valid in a neighborhood of this intersection.

Let $a_r$ be the number of rows at integer height $r$. Because the tree is connected by unit steps, the occupied levels form an interval and each $a_r$ on that interval is positive. There are

\[
Z=\sum_r a_r(a_r-1)
\tag{4}
\]

powers of vanishing from the ordinary squared Vandermonde, and

\[
E=\sum_r a_ra_{r+1}
\tag{5}
\]

shifted row divisors through the intersection. Equation (5) counts every such divisor, not merely the $N-1$ tree edges selected for the residue. This is essential when the intersection is not a normal crossing.

Scale all independent edge errors by a common parameter $\rho$. The complete integrand times the $N-1$ residue differentials is bounded by a constant times $\rho^{\delta(a)}$, where

\[
\boxed{
\delta(a)=Z-E+N-1
=\sum_ra_r^2-\sum_ra_ra_{r+1}-1
=\frac12\left[a_{\min}^2+a_{\max}^2+
\sum_r(a_{r+1}-a_r)^2\right]-1.
}
\tag{6}
\]

This scaling can be applied directly to an iterated residue. Choose strongly separated radii for the independent edge-error circles, in the order defining that iterated residue. Every nonzero linear form associated with an extra shifted divisor then has a unique dominant term and stays nonzero on the product torus. Scaling all those radii by $\rho$ preserves this property. The residue integral is independent of sufficiently small $\rho$, while its absolute value obeys (6).

For positive integer multiplicities on a connected interval, $\delta(a)\geq0$, and equality holds exactly when

\[
a_r=1\quad\text{at every occupied level}.
\tag{7}
\]

Indeed, equality in (6) requires both endpoints to be one and every adjacent difference to vanish. If a repeated level occurs, $\delta(a)\geq1$, so the residue integral tends to zero as $\rho\downarrow0$ and must vanish identically. More quantitatively, extending $a_r$ by zero outside its support gives $\sum_r(a_{r+1}-a_r)^2\geq2\max_r a_r$, hence $\delta(a)\geq\max_r a_r-1$.

It follows that

\[
\boxed{
\text{A nonzero connected row-pair forest residue has exactly one row at each consecutive level.}
}
\tag{8}
\]

With distinct levels, the only possible connected unit-step graph is the path through those consecutive levels. Thus the selected component is a train. Applied separately to forest components with generic separated roots, the statement gives disjoint trains. Consistent extra cycle divisors are already counted in (5); they cannot rescue a repeated-level component.

## Complete disjoint-train residue

Partition the selected rows into trains of lengths $s_1,\ldots,s_k$, with

\[
w_{\alpha,j}=u_\alpha+j,\qquad 0\leq j<s_\alpha.
\tag{9}
\]

Use the positive train coordinates $\delta_{\alpha,j}=w_{\alpha,j+1}-w_{\alpha,j}-1$, with the lowest row $u_\alpha$ as root. Their Jacobian within each ordered train is one. Internal pair residues of (1) act only on the universal pair factor; $H$ is evaluated on the train because those pair divisors are simple.

For one train,

\[
\operatorname*{Res}_{\delta_1=\cdots=\delta_{s-1}=0}\mathcal U_s
=2^{-(s-1)}
\prod_{d=2}^{s-1}\left(\frac{d^2}{d^2-1}\right)^{s-d}
=\frac1s.
\tag{10}
\]

The first expression keeps the residue $1/2$ at each adjacent pair and all nonadjacent factors. Its final value follows by telescoping $d^2/(d^2-1)=d/(d-1)\cdot d/(d+1)$.

Between trains of lengths $s,r$, put $d=u-v$. Their complete cross factor also telescopes:

\[
\boxed{
R_{s,r}(d)
:=\prod_{j=0}^{s-1}\prod_{h=0}^{r-1}
\frac{(d+j-h)^2}{(d+j-h)^2-1}
=\frac{d(d+s-r)}{(d-r)(d+s)}.
}
\tag{11}
\]

For example, the product over $j$ at fixed $h$ is

\[
\frac{(d-h)(d+s-h-1)}{(d-h-1)(d+s-h)},
\]

and the product over $h$ gives (11). Therefore the full disjoint-train residue is

\[
\boxed{
\operatorname*{Res}_{\text{internal train edge}}\mathcal I
=H(w_{\rm tr})
\prod_{\alpha=1}^k\frac1{s_\alpha}
\prod_{\alpha<\beta}
R_{s_\alpha,s_\beta}(u_\alpha-u_\beta).
}
\tag{12}
\]

Spectator rows may be included as trains of length one. Equation (12) is valid with the original source coordinates and both source families unchanged. It leaves all source-dependent interactions inside the explicit restriction $H(w_{\rm tr})$.

## Endpoint attachment and overlap cancellation

Equation (11) resolves all putative overlapping-train poles. The only row-origin poles remaining between two fused train roots are

\[
v=u+s\qquad\text{or}\qquad u=v+r.
\tag{13}
\]

These are exactly the two end-to-end attachments producing one longer consecutive train. They are simple. Integer root separations for which the two trains overlap have no row-origin pole: the apparent extra shifted divisors cancel against the ordinary row zeros. The factors $d=0$ and $d=r-s$ are instead zeros, with meromorphic cancellation understood when appropriate.

This remains an analytic assertion at simultaneous row collisions. Once the generic divisors of a meromorphic function are removed, their intersections do not introduce a new divisor. Source singularities carried by $H$ are separate and may happen to meet one of these loci; (13) does not remove them.

The conclusion is stronger than the vanishing of one particular residue order. In an anchor-free neighborhood, the fused row interaction itself extends holomorphically across every overlap collision. Further pair-pole residues can only concatenate trains at their endpoints.

## Cauchy measure and uniform interaction bound

The complete universal factor in (12) is a Cauchy determinant:

\[
\boxed{
\prod_\alpha\frac1{s_\alpha}
\prod_{\alpha<\beta}R_{s_\alpha,s_\beta}(u_\alpha-u_\beta)
=\det_{\alpha,\beta=1}^k
\frac1{u_\alpha+s_\alpha-u_\beta}.
}
\tag{14}
\]

This follows directly from the Cauchy determinant formula with $x_\alpha=u_\alpha+s_\alpha$ and $y_\alpha=u_\alpha$. It identifies a fixed algebraic interaction for an arbitrary number of trains, rather than an interaction evaluated only on an isolated train.

On the centered train lines

\[
u_\alpha=1-\frac{s_\alpha}{2}+i\lambda_\alpha,
\qquad \lambda_\alpha\in\mathbb R,
\tag{15}
\]

the pair factor is

\[
R_{s,r}
=\frac{(\lambda-\mu)^2+(s-r)^2/4}
{(\lambda-\mu)^2+(s+r)^2/4}\in[0,1].
\tag{16}
\]

The matrix in (14) becomes the positive Gram matrix

\[
\frac1{(s_\alpha+s_\beta)/2+i(\lambda_\alpha-\lambda_\beta)}
=\int_0^\infty
e^{-s_\alpha x/2-i\lambda_\alpha x}
e^{-s_\beta x/2+i\lambda_\beta x}\,dx.
\tag{17}
\]

Consequently, uniformly in the number and lengths of trains,

\[
\boxed{
0\leq\det\left[\frac1{u_\alpha+s_\alpha-u_\beta}\right]
\leq\prod_\alpha\frac1{s_\alpha}.
}
\tag{18}
\]

The fused bare phase also has unit modulus on (15), by the exact train energy and momentum in [the pole-train note](rational-pole-train.md). Positivity in (17)–(18) concerns only the universal row interaction. Neither $H(w_{\rm tr})$ nor the full source residue is asserted to be positive.

## Scope for a global deformation

Equations (8), (12) and (14) give an exact classification and interaction law for row-pair blocks generated by a contour deformation. They account for all extra shifted row divisors at a forest intersection, so a generic branching residue cannot be retained merely because a selected spanning tree exists. Only disjoint trains and their endpoint concatenations remain in the anchor-free pair sector.

The remaining obligations for a global contour theorem are concrete. A deformation must retain the actual row-source poles from the source-pole note and the essential poles of the original phase. Their locations can move relative to a fused root, and their residue operations need not commute with a pair residue at the same intersection. If a complete pair block is taken first, its vanishing is an identity in its free root and survives every later source residue. No reverse-order commutation is proved here.

In particular, the uniform bound (18) does not justify moving the original compact contours onto (15) without their crossing terms. It supplies a useful interaction bound once a complete deformation reaches those lines. The source factors and the remaining contour integrals still require control in the growing-time, growing-order window. No disjoint-train dominance or Prähofer–Spohn asymptotic follows from this selection theorem alone.
