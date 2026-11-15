# Rational multitrain first determinant

Date: 2026-11-15. Status: exact local meromorphic identity, not independently reviewed. No numerical quadrature or dynamical simulation was performed.

For a prescribed partition into $k$ disjoint consecutive row trains, the simultaneous residue of the order-$n$ first determinant reduces exactly to an explicit $k\times k$ determinant. Its off-diagonal entries retain every cross-train pair, and its diagonal is fixed by a counting-field row-sum identity. This is a local residue formula, not a global contour decomposition or an independent-train approximation. It advances the [single-train formula](rational-row-train-residue.md) to interacting train configurations.

The [multi-train dressed determinant](rational-multitrain-dressed-determinant.md) reduces the full second determinant to size $2(k-1)$ with all source factors retained. The [train Laplacian mark](rational-train-laplacian-mark.md) evaluates the first two counting derivatives of the matrix below and gives the complete physical spin mark, including the centered spatial difference.

## Configuration and result

Let $n=s_1+\cdots+s_k$, with $s_\alpha\geq1$. Order the rows by train and then by position, and set

\[
w_{\alpha j}=u_\alpha+j,
\qquad 0\leq j<s_\alpha,
\qquad v_\alpha=u_\alpha+s_\alpha-1.
\tag{1}
\]

Assume that distinct trains have no coincident nodes or shifted node collisions, and that the source variables avoid all denominators below. The identity extends meromorphically from this generic domain. Define

\[
P(x)=\prod_{\alpha,j}(x-w_{\alpha j}),\qquad
Q(x)=\prod_{a=1}^{n}(x-z_a),\qquad
q_{\alpha j}=\frac{Q(w_{\alpha j})}{P'(w_{\alpha j})},
\tag{2}
\]

\[
P_{{\rm out},\alpha}(x)
=\prod_{\beta\ne\alpha}\prod_{j=0}^{s_\beta-1}(x-w_{\beta j}),
\qquad R_\alpha(x)=\frac{Q(x)}{P_{{\rm out},\alpha}(x)}.
\tag{3}
\]

The symbol $q_{\alpha j}$ in this note denotes a rational interpolation weight; it is not the source-contour coordinate $q=(a,b)$ in the second determinant. In particular,

\[
q_{\alpha j}
=\frac{(-1)^{s_\alpha-1-j}R_\alpha(u_\alpha+j)}{j!(s_\alpha-1-j)!}.
\tag{4}
\]

For $\alpha\ne\beta$, set

\[
\boxed{
\mathsf K_{\alpha\beta}(\kappa)
=\sum_{i=0}^{s_\alpha-1}\sum_{j=0}^{s_\beta-1}
\kappa^i q_{\alpha i}q_{\beta j}
\left[
\frac1{w_{\alpha i}-w_{\beta j}-1}
-\frac{\kappa}{w_{\alpha i}-w_{\beta j}+1}
\right].
}
\tag{5}
\]

Define its diagonal by

\[
S_\alpha(\kappa)=\sum_{j=0}^{s_\alpha-1}\kappa^j q_{\alpha j},
\qquad
\boxed{
\mathsf K_{\alpha\alpha}(\kappa)
=(\kappa-1)S_\alpha(\kappa)
-\sum_{\beta\ne\alpha}\mathsf K_{\alpha\beta}(\kappa).
}
\tag{6}
\]

Let $\mathop{\rm Res}_{\mathcal T}$ take all $n-k$ internal train residues, each in the coordinate $w_{\alpha,j+1}-w_{\alpha j}-1$, with the train start $u_\alpha$ held fixed. Then the first determinant in the rational source satisfies

\[
\boxed{
\mathop{\rm Res}_{\mathcal T}\det M_\kappa
=\mathcal N_{\mathcal T}(z,u)\det_{1\leq\alpha,\beta\leq k}\mathsf K(\kappa),
}
\tag{7}
\]

with the explicit scalar normalization

\[
\boxed{
\mathcal N_{\mathcal T}
=\frac{\Delta(z)}{\Delta(w)}
\prod_{\alpha=1}^{k}
\frac{[(s_\alpha-1)!]^2
P_{{\rm out},\alpha}(u_\alpha)P_{{\rm out},\alpha}(v_\alpha)}
{Q(u_\alpha)Q(v_\alpha)}.
}
\tag{8}
\]

The node Vandermonde $\Delta(w)$ uses the row order in (1). For a singleton train, $u_\alpha=v_\alpha$, and both endpoint factors in (8) must be kept. There are no internal residues for that train. The formulas therefore also include the partition into $n$ singletons, where (7) is a factorization of the original determinant.

Every entry in row $\alpha$ of $\mathsf K$ has counting degree at most $s_\alpha$, so its determinant has degree at most $n$. No expansion in a small counting field is needed for (7).

## Cauchy transform

For generic, not necessarily fused, rows define

\[
X_{ia}=\frac1{w_i-z_a},\qquad H_\kappa=M_\kappa X^{-1}.
\tag{9}
\]

The first determinant has rows $A_iC(w_i-1)+\kappa B_iC(w_i)$, where

\[
C(x)_a=\frac1{(x-z_a)(x-z_a+1)},\qquad
A_i=\frac{Q(w_i-1)}{P(w_i-1)},\qquad
B_i=\frac{Q(w_i+1)}{P(w_i+1)}.
\]

Rational interpolation gives

\[
\sum_a\frac{(X^{-1})_{aj}}{x-z_a}
=\frac{Q(w_j)P(x)}{(x-w_j)P'(w_j)Q(x)}.
\tag{10}
\]

Applying (10) to the two differences defining $C$ yields

\[
\boxed{
(H_\kappa)_{ij}
=(\kappa B_i-A_i)\delta_{ij}
{}+q_j\left[\frac1{w_i-w_j-1}-\frac{\kappa}{w_i-w_j+1}\right].
}
\tag{11}
\]

The exact row-sum identity is

\[
\boxed{H_\kappa\mathbf1=(\kappa-1)\mathbf1.}
\tag{12}
\]

For example, it follows directly from

\[
\frac{Q(x)}{P(x)}=1+\sum_j\frac{q_j}{x-w_j}
\]

by substituting $x=w_i-1$ and $x=w_i+1$ into (11). Thus the identity remains valid before every train fusion. It will determine the compressed diagonal without taking a finite part of a divergent entry.

## Pole removal by prefix rows

Work first on one train of length $s$, with its exact internal displacement coordinates not yet set to zero. Use one-based positions within this paragraph and define

\[
l_1=1,\qquad
l_{j+1}=-\kappa l_j\frac{B_j}{A_{j+1}},
\qquad
T_j=\sum_{i=1}^{j}l_i M_\kappa(i,:).
\tag{13}
\]

The ratio $B_j/A_{j+1}$ has a removable singularity at the corresponding train divisor. It is holomorphic at the generic full train intersection. The prefix operation is triangular and multiplies the determinant by $\prod_{j=1}^{s}l_j$. Initially take $\kappa\ne0$; polynomial continuation will remove this restriction.

Because $\kappa l_jB_j=-l_{j+1}A_{j+1}$ exactly, each prefix row has the form

\[
\begin{aligned}
T_j={}&A_1C(w_1-1)+\kappa l_jB_jC(w_j)\\
&+\sum_{i=1}^{j-1}l_{i+1}A_{i+1}
\big[C(w_{i+1}-1)-C(w_i)\big].
\end{aligned}
\tag{14}
\]

The difference in brackets cancels its corresponding internal simple pole. For $j<s$, only the boundary term at edge $j$ remains singular; for $j=s$ the entire row has a finite limit, denoted $T_\alpha$.

At the fused train,

\[
l_j=(-\kappa)^{j-1}\binom{s-1}{j-1}
\frac{R_\alpha(u_\alpha+j-1)}{R_\alpha(u_\alpha)}
=\kappa^{j-1}\frac{q_{\alpha,j-1}}{q_{\alpha0}}.
\tag{15}
\]

Let $\beta_j$ be the residue of $B_j$ at edge $j$, namely

\[
\beta_j=\frac{(-1)^{s-j}R_\alpha(u_\alpha+j)}{j!(s-j-1)!},
\qquad 1\leq j<s.
\]

After taking the $s-1$ residues in the prefix rows, the common rows are $C(u_\alpha),\ldots,C(u_\alpha+s-2)$ followed by $T_\alpha$. Their scalar multiplier is

\[
c_\alpha
=\frac{\kappa^{s-1}}{l_s}\prod_{j=1}^{s-1}\beta_j
=(-1)^{s-1}\frac{R_\alpha(u_\alpha)}{R_\alpha(v_\alpha)}
\prod_{j=1}^{s-1}\beta_j.
\tag{16}
\]

It is independent of $\kappa$. For $s=1$, use $c_\alpha=1$ and $T_\alpha=M_\kappa(\alpha,:)$. Prefix operations on distinct train blocks commute, and all their coefficients remain holomorphic in the other trains' displacement coordinates. Therefore this construction takes the complete simultaneous residue, including every cross-train dependence in $R_\alpha$.

## Compression and normalization

Multiply the resulting row matrix by $X^{-1}$ evaluated at the exact train nodes. Its common rows become $e_{\alpha j}-e_{\alpha,j+1}$. Let $\mathbf1_\beta$ denote the vector that equals one on train $\beta$ and zero elsewhere. Elementary column operations, replacing the last column of each train block by the sum of its block's columns, give

\[
\mathop{\rm Res}_{\mathcal T}\det M_\kappa
=\det X\left(\prod_\alpha c_\alpha\right)
\det_{\alpha\beta}\left[T_\alpha X^{-1}\mathbf1_\beta\right].
\tag{17}
\]

There is no extra sign: in each block the adjacent-difference rows give a unit triangular minor, leaving the last row and last column in their original order.

For $\beta\ne\alpha$, every entry in the sum over train $\beta$ is regular before train $\alpha$ is fused. Equations (11) and (15) therefore imply

\[
T_\alpha X^{-1}\mathbf1_\beta
=\frac{\mathsf K_{\alpha\beta}(\kappa)}{q_{\alpha0}}.
\tag{18}
\]

For the diagonal, summing (18) over all train labels and using the exact pre-fusion identity (12) gives (6) and (18) also when $\alpha=\beta$. In particular, no displacement derivative of the singular diagonal entries has been omitted.

The remaining scalar factor is

\[
d_\alpha:=\frac{c_\alpha}{q_{\alpha0}}
=(-1)^{s_\alpha-1}
\frac{\prod_{j=0}^{s_\alpha-1}q_{\alpha j}}
{q_{\alpha0}q_{\alpha,s_\alpha-1}}.
\tag{19}
\]

The endpoint multiplicity in (19) is intentional. For a singleton it gives $d_\alpha=1/q_{\alpha0}$; for a pair it gives $d_\alpha=-1$. Equations (17)–(19) first prove

\[
\mathop{\rm Res}_{\mathcal T}\det M_\kappa
=\det X\left(\prod_\alpha d_\alpha\right)\det\mathsf K.
\tag{20}
\]

Finally, the Cauchy identity and the derivative product of a monic polynomial give

\[
\det X=(-1)^{n(n-1)/2}\frac{\Delta(w)\Delta(z)}{\prod_iQ(w_i)},
\qquad
\prod_iP'(w_i)=(-1)^{n(n-1)/2}\Delta(w)^2.
\]

Substituting (19) into (20), then using

\[
P'(u_\alpha)=(-1)^{s_\alpha-1}(s_\alpha-1)!P_{{\rm out},\alpha}(u_\alpha),
\qquad
P'(v_\alpha)=(s_\alpha-1)!P_{{\rm out},\alpha}(v_\alpha),
\]

produces (8). These endpoint identities also hold for a singleton, when their two occurrences refer to the same derivative. This finishes the proof of (7) for generic nonzero $\kappa$, hence for every $\kappa$ by polynomial continuation.

## Interaction and source

At the counting point, the compressed matrix is a symmetric complex Laplacian with the sign convention of positive off-diagonal entries:

\[
\mathsf K_{\alpha\beta}(1)
=2\sum_{i\in\alpha,j\in\beta}
\frac{q_iq_j}{(w_i-w_j)^2-1},
\qquad \alpha\ne\beta,
\qquad \mathsf K(1)\mathbf1=0.
\tag{21}
\]

No sign assumption is made on these complex weights. For general $\kappa$,

\[
\mathsf K(\kappa)\mathbf1=(\kappa-1)S(\kappa),
\qquad
\sum_\alpha S_\alpha(1)
=\sum_iq_i=\sum_iw_i-\sum_az_a.
\tag{22}
\]

The last identity follows from the coefficient at infinity of $Q/P$. Thus the universal untwisted determinant zero survives compression, while the off-diagonal interactions between trains remain. Neither a separate factor $\kappa-1$ for every train nor a cutoff to a fixed number of trains follows from (21)–(22).

For one train, $\det\mathsf K=(\kappa-1)S_1(\kappa)$. Equations (4), (7) and (8) immediately reproduce the weighted finite-difference polynomial in the single-train note. For all singleton trains, (20) is the identity $\det M=\det X\det H$. These are algebraic specializations of the proof, not extra hypotheses.

To restore the complete physical source, multiply (7) by the full second determinant and rational prefactor evaluated at the same train configuration, by the fused phase, and by the original normalization and remaining differentials. In a sector with $\ell$ unshifted and $r$ shifted source variables, the residual explicit counting factor is $\kappa^{m-\ell}$. Both source contours remain present. The required second counting derivative and centered spatial difference can be applied directly to the finite $k\times k$ polynomial (7); no singular first-determinant operation remains implicit.

This note does not perform those source integrals, specify a global contour deformation, or estimate the sum over partitions as $n,k,s_\alpha$ grow. In particular, the factors $P_{{\rm out},\alpha}$, the interpolation weights (2), and all cross-pair denominators in (5) must remain in a collective analysis. Dropping them would change the residue. The first-determinant compression reduces the matrix dimension to the number of trains while retaining their exact interaction; it does not yet evaluate the stationary KPZ profile.
