# Rational anchor first determinant

Date: 2026-11-15. Status: exact local meromorphic identity, not independently reviewed. No numerical quadrature or dynamical simulation was performed.

Anchoring the top of a row train to a source position removes that row and that source from the fused first determinant. The shortened train retains its full interaction with every other train, and the operation has an explicit interpolation-weight multiplier. The complete counting polynomial lowers without a rank-one correction. This statement concerns the first determinant after its internal train residues; the second determinant, source product, phases and contour multiplicities must still be combined separately at the same non-normal intersection.

## Anchor and deletion

Use the train configuration and first-determinant factorization from [the multitrain note](rational-multitrain-first-determinant.md). Choose a train $\alpha$ of length $s\geq2$ with start $u$ and top

\[
v=u+s-1.
\]

Let one shifted source be $z_*=b+1$ and take the anchor $v=z_*$. The row immediately below the top is then $v-1=b$, which is the shifted source's coordinate in the second determinant. That latter collision is part of the full anchor problem; it is not used to modify the first-determinant algebra below.

Write

\[
\varepsilon=v-z_*.
\tag{1}
\]

Take the internal train residues first, with their orientation as in the multitrain note, and then take the coefficient of $\varepsilon^{-1}$. The residue may equivalently be taken in the train top $v$, keeping the source fixed: the local derivative of (1) with respect to $v$ is one. All other train/source divisors are assumed separated from this anchor.

Delete the top row $v$ and the source $z_*$. The resulting configuration $\widetilde{\mathcal T}$ has $n-1$ rows, $n-1$ sources and the same number of trains; the selected train has length $s-1$ and top $v-1$. Put

\[
\widetilde P(x)=\prod_{w_i\ne v}(x-w_i),
\qquad
\widetilde Q(x)=\prod_{z_a\ne z_*}(x-z_a),
\qquad
\widetilde q_i=\frac{\widetilde Q(w_i)}{\widetilde P'(w_i)}.
\tag{2}
\]

The positions in (2) are evaluated at the anchor. First order the selected train last, with its top as the last row, and order $z_*$ last among the sources. In this convention the exact result is

\[
\boxed{
\mathop{\rm Res}_{\varepsilon=0}
\mathop{\rm Res}_{\mathcal T}\det M_\kappa
=-\widetilde q_{v-1}\,
\mathop{\rm Res}_{\widetilde{\mathcal T}}
\det\widetilde M_\kappa.
}
\tag{3}
\]

The scalar is explicitly

\[
\boxed{
\widetilde q_{v-1}
=\frac{\widetilde Q(v-1)}{(s-2)!P_{{\rm out},\alpha}(v-1)}.
}
\tag{4}
\]

Here $P_{{\rm out},\alpha}$ contains every node of every other train. For a pair, shortening produces a singleton and $(s-2)!=1$. Thus (4) retains the cross-train interaction; it is not a constant depending only on train length.

If the deleted row has index $i_*$ and the deleted source column has index $a_*$ in the original ordering, with the retained rows and columns left in their inherited order, multiply the right side of (3) by $(-1)^{i_*+a_*}$. This is the usual Cauchy-minor sign. No sign change comes from the coordinate (1). Taking a residue in $z_*-v$ instead would reverse the sign.

## Exact matrix reduction

Let $P(x)=\prod_i(x-w_i)$ and $Q(x)=\prod_a(x-z_a)$ before deletion. At the anchor,

\[
P(x)=(x-v)\widetilde P(x),\qquad
Q(x)=(x-v)\widetilde Q(x).
\tag{5}
\]

For every remaining row,

\[
q_i=\frac{Q(w_i)}{P'(w_i)}
=\frac{\widetilde Q(w_i)}{\widetilde P'(w_i)}
=\widetilde q_i,
\qquad q_v=0.
\tag{6}
\]

In the explicit reduced matrix $\mathsf K_{\mathcal T}(\kappa)$, each cross-train term is a product of two such weights, and the counting power at a row is its index measured from the train start. Removing the top leaves every remaining index unchanged. Terms containing $q_v$ vanish. The row-sum polynomial $S_\alpha(\kappa)$ likewise loses only its zero last term. Consequently

\[
\boxed{
\left.\mathsf K_{\mathcal T}(\kappa)\right|_{v=z_*}
=\mathsf K_{\widetilde{\mathcal T}}(\kappa)
}
\tag{7}
\]

entry by entry, at every $\kappa$. This is why no rank-one update remains in the first determinant. Generic cross-train separations ensure that $q_v$ does not multiply a divergent cross-pair denominator. The formula is not an assertion about an additional simultaneous join to another train.

## Scalar residue

Use the equivalent multitrain formula

\[
\mathop{\rm Res}_{\mathcal T}\det M_\kappa
=\det X\left(\prod_\beta d_\beta\right)
\det\mathsf K_{\mathcal T}(\kappa),
\]

\[
X_{ia}=\frac1{w_i-z_a},\qquad
d_\beta=(-1)^{s_\beta-1}
\frac{\prod_{j=0}^{s_\beta-1}q_{\beta j}}
{q_{\beta0}q_{\beta,s_\beta-1}}.
\tag{8}
\]

For a singleton the endpoint in the denominator occurs twice, so $d_\beta=1/q_{\beta0}$. At the chosen anchor the Cauchy matrix has only one singular entry, its deleted row/source intersection. Hence

\[
\mathop{\rm Res}_{\varepsilon=0}\det X
=(-1)^{i_*+a_*}\det\widetilde X.
\tag{9}
\]

All $d_\beta$ with $\beta\ne\alpha$ agree with their shortened counterparts by (6). In $d_\alpha$, cancel the factor $q_v$ between numerator and denominator before setting it to zero. Comparing the length-$s$ and length-$(s-1)$ formulas gives

\[
\left.\frac{d_\alpha}{\widetilde d_\alpha}\right|_{v=z_*}
=-\widetilde q_{v-1}.
\tag{10}
\]

This also holds at $s=2$: the original pair has $d_\alpha=-1$, and its singleton remainder has $\widetilde d_\alpha=1/\widetilde q_{v-1}$. Equations (7), (9) and (10) prove (3), including its arbitrary-ordering sign. Since $\det X$ is the only uncanceled singular factor in this argument, the first-determinant anchor pole is at most simple. Its residue is the entire polynomial in $\kappa$, rather than only a first or second counting derivative.

## Full-train specialization

For one complete length-$s$ train there are no outside rows, so (3) becomes

\[
\boxed{
\mathop{\rm Res}_{v=z_*}\mathcal P_s(\kappa)
=-\frac{\widetilde Q(v-1)}{(s-2)!}\,
\mathcal P_{s-1}(\kappa),
}
\tag{11}
\]

where $\mathcal P_{s-1}$ uses the retained source set and train start. One can also see the lowering directly in the weighted finite-difference polynomial. At the anchor, $Q(u+j)=(j-s+1)\widetilde Q(u+j)$, and therefore

\[
\sum_{j=0}^{s-1}(-1)^{s-1-j}\binom{s-1}{j}\kappa^jQ(u+j)
=(s-1)\sum_{j=0}^{s-2}(-1)^{s-2-j}\binom{s-2}{j}\kappa^j\widetilde Q(u+j).
\tag{12}
\]

The source Vandermonde and endpoint denominators then give exactly (11). The case $s=2$ reduces to the ordinary one-row first determinant and is covered without a special convention for a negative factorial.

## Source operation and limit

Deleting a shifted source changes $(n,r)$ to $(n-1,r-1)$ while leaving the unshifted count $\ell$ fixed. Thus the explicit factor $\kappa^{m-n+r}=\kappa^{m-\ell}$ is unchanged. The multiplier (4) is independent of $\kappa$, $m$ and $t$. The complete first-determinant counting mark therefore commutes with the lowering operation (3). It does not acquire an extra counting power.

For a fixed reduced configuration, all possible top extensions have the same shortened first determinant and are weighted by the corresponding interpolation residues $-\widetilde Q(v_\alpha)/\widetilde P'(v_\alpha)$. This is an explicit rational operation useful when assembling a sum over anchor choices. It is a sum over train tops; replacing it by the sum over all row nodes would change the operation unless every train were a singleton.

The product with the second determinant must still be analyzed before assigning a residue to the complete source. In particular, the shifted source has coordinate $b=v-1$, coinciding with the new train top, and its source prefactor can cancel or combine singular terms there. Equation (3) alone does not determine those terms, contour multiplicities, or the normalized anchor weight. It supplies the exact first-determinant deletion law with full counting dependence and all cross-train interactions retained.
