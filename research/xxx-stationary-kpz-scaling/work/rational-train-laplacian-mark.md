# Rational train Laplacian mark

Date: 2026-11-15. Status: exact interacting-train counting-source algebra, not independently reviewed. No numerical quadrature or simulation was performed. No global contour decomposition or long-time asymptotic is claimed.

The [multi-train first determinant](rational-multitrain-first-determinant.md) reduces a partition into $k$ disjoint consecutive trains to a $k\times k$ determinant, retaining every cross-train factor. This note evaluates its first two counting derivatives using an additional symmetry of the actual interaction weights. The result is a complete spin mark on the train graph, with two global row–source moments and a rooted cofactor derivative. It is a reduction of matrix dimension from the number of rows to the number of trains, without a truncation in either number.

## Interacting train matrix

Write the row positions as

\[
w_{\alpha,j}=u_\alpha+j,
\qquad 0\leq j<s_\alpha,
\qquad n=\sum_{\alpha=1}^k s_\alpha.
\]

Assume generic centers, so different trains do not meet any additional row collision or source pole. Let

\[
P(x)=\prod_i(x-w_i),\qquad
Q(x)=\prod_i(x-z_i),\qquad
c_i=\frac{Q(w_i)}{P'(w_i)},
\tag{1}
\]

where the single index $i$ labels a train and its integer offset $r_i=j$. These $c_i$ are barycentric weights, unrelated to the shifted source coordinates $q=(a,b)$ in the second determinant.

Define

\[
S_\alpha(\kappa)=\sum_{i\in\alpha}\kappa^{r_i}c_i,
\tag{2}
\]

\[
b_{\alpha\beta}(\kappa)=
\sum_{i\in\alpha}\sum_{j\in\beta}
\kappa^{r_i}c_ic_j
\left[\frac1{w_i-w_j-1}-\frac{\kappa}{w_i-w_j+1}\right],
\qquad\alpha\ne\beta.
\tag{3}
\]

The row Laplacian $L(\kappa)$ has off-diagonal entry $-b_{\alpha\beta}(\kappa)$ and diagonal entry $\sum_{\beta\ne\alpha}b_{\alpha\beta}(\kappa)$. The reduced first-determinant matrix is

\[
\mathsf K(\kappa)
=(\kappa-1)\operatorname{diag}S_\alpha(\kappa)-L(\kappa).
\tag{4}
\]

The companion derivation proves the entire counting-polynomial identity

\[
\operatorname*{Res}_{\mathcal T}\det M_\kappa
=\mathcal N_{\mathcal T}\det\mathsf K(\kappa),
\tag{5}
\]

where $v_\alpha=u_\alpha+s_\alpha-1$, $P_{{\rm out},\alpha}$ is the row polynomial with train $\alpha$ removed, and

\[
\mathcal N_{\mathcal T}
=\frac{\Delta(z)}{\Delta(w)}
\prod_{\alpha=1}^k
\frac{[(s_\alpha-1)!]^2
P_{{\rm out},\alpha}(u_\alpha)P_{{\rm out},\alpha}(v_\alpha)}
{Q(u_\alpha)Q(v_\alpha)}.
\tag{6}
\]

Singleton trains are included, with their repeated endpoint factors kept. The residue orientation and original row ordering are those in the companion note. The normalization (6) is independent of $\kappa$.

## Untwisted interaction symmetry

At $\kappa=1$, the actual off-diagonal weights are symmetric:

\[
b_{\alpha\beta}:=b_{\alpha\beta}(1)
=\sum_{i\in\alpha,j\in\beta}
\frac{2c_ic_j}{(w_i-w_j)^2-1}
=b_{\beta\alpha}.
\tag{7}
\]

No sign condition is imposed. Hence $L:=L(1)$ is a complex symmetric Laplacian. Its counting derivative has the more specific relation

\[
\boxed{
b'_{\alpha\beta}(1)-b'_{\beta\alpha}(1)
=(u_\beta-u_\alpha)b_{\alpha\beta}.
}
\tag{8}
\]

For a pair of constituent rows, put $d=w_i-w_j$ and $a=r_i-r_j$. Differentiating (3) and subtracting its reversed term gives

\[
c_ic_j\left[\frac{a-1}{d-1}-\frac{a+1}{d+1}\right]
=\frac{2c_ic_j(a-d)}{d^2-1}.
\]

Since $d=u_\alpha-u_\beta+a$, this equals $(u_\beta-u_\alpha)2c_ic_j/(d^2-1)$. Summation proves (8). Thus the antisymmetric part of the first counting derivative is a difference of the train centers times the untwisted edge weight.

## Root cofactor identity

Let $\tau_\alpha(\kappa)$ be the principal cofactor of $L(\kappa)$ obtained by deleting row and column $\alpha$. It is the sum of directed trees whose arrows point toward root $\alpha$. At the symmetric point all these cofactors agree; denote their common value by $\tau$. For $k=1$, use $\tau_1(\kappa)=\tau=1$.

The derivative of the rooted cofactor obeys

\[
\boxed{
\tau'_\alpha(1)-\tau'_\beta(1)
=\tau(u_\alpha-u_\beta).
}
\tag{9}
\]

To prove (9), the directed cofactor identity gives

\[
(\tau_1(\kappa),\ldots,\tau_k(\kappa))L(\kappa)=0.
\]

Differentiate at one. The column sums of $L'(1)$, using (8), are

\[
(\mathbf1^{\mathsf T}L')_\beta
=\sum_{\alpha\ne\beta}(b'_{\beta\alpha}-b'_{\alpha\beta})
=-(Lu)_\beta,
\qquad u=(u_1,\ldots,u_k)^{\mathsf T}.
\]

Because $L$ is symmetric, differentiation therefore yields

\[
(\tau'(1)-\tau u)^{\mathsf T}L=0.
\]

At generic rank $k-1$, its left kernel is spanned by $\mathbf1^{\mathsf T}$, which proves (9). Both sides are rational functions of the initial variables, so the identity extends wherever they are defined. The generic rank condition is nonvacuous: at fixed well-separated real train centers, the $c_i$ may be chosen positive by choosing the monic polynomial $Q=P+\sum_i c_iP/(x-w_i)$; then every cross-train weight in (7) is positive and the train graph is connected.

Consequently

\[
\chi:=\tau'_\alpha(1)-u_\alpha\tau
\tag{10}
\]

is independent of the chosen root. It can be evaluated by differentiating any one $(k-1)\times(k-1)$ cofactor, with every edge derivative explicit in (3).

## Two global moments

Set $S_\alpha=S_\alpha(1)$ and

\[
S=\sum_\alpha S_\alpha=\sum_i c_i,
\qquad T=\sum_i w_i c_i.
\tag{11}
\]

The partial fraction identity

\[
\frac{Q(x)}{P(x)}=1+\sum_i\frac{c_i}{x-w_i}
\]

evaluates these moments exactly:

\[
\boxed{
S=\sum_iw_i-\sum_i z_i,
\qquad
T=\frac12\left[S^2+\sum_iw_i^2-\sum_i z_i^2\right].
}
\tag{12}
\]

The constant vector in the original source identity thus reappears after fusion as a global row–source moment, rather than one independent zero per train.

Let $\mathcal F_2$ be the spanning undirected forests on the train labels with exactly two components. For a component $A$, put $S(A)=\sum_{\alpha\in A}S_\alpha$. Define

\[
\mathcal W_2
=\sum_{F\in\mathcal F_2}
\left(\prod_{\{\alpha,\beta\}\in F}b_{\alpha\beta}\right)
S(A_F)S(B_F).
\tag{13}
\]

The two components are unordered. Set $\mathcal W_2=0$ for $k=1$. Equation (13) retains every train as a vertex, including those without a counting root.

## Exact counting Hessian

Write $D(\kappa)=\det\mathsf K(\kappa)$. The first two derivatives are

\[
\boxed{
D'(1)=(-1)^{k-1}\tau S,
\qquad
D''(1)=2(-1)^{k-1}
\big[\tau T+\chi S-\mathcal W_2\big].
}
\tag{14}
\]

For proof, apply the finite directed-forest determinant identity to (4), allowing the diagonal root weight $S_\alpha(\kappa)$. Through second order in $\epsilon=\kappa-1$,

\[
D(\kappa)
=(-1)^{k-1}\epsilon F_1(\kappa)
+(-1)^{k-2}\epsilon^2F_2(\kappa)+O(\epsilon^3),
\]

where

\[
F_1(\kappa)=\sum_\alpha S_\alpha(\kappa)\tau_\alpha(\kappa),
\qquad F_2(1)=\mathcal W_2.
\]

The latter equality follows by choosing one root in each component of an undirected two-component forest. At the symmetric point, the edge product does not depend on the root orientations. Equation (9) then gives

\[
\begin{aligned}
F_1'(1)
&=\tau\sum_i r_i c_i+
\sum_\alpha S_\alpha(u_\alpha\tau+\chi)\\
&=\tau\sum_iw_i c_i+\chi S
=\tau T+\chi S.
\end{aligned}
\]

This proves (14), including the sign of the two-root term. For $k=1$, $\chi=-u_1$ and (14) reduces to $D''(1)=2\sum_i r_i c_i$, as required by $D(\kappa)=(\kappa-1)\sum_i\kappa^{r_i}c_i$.

There is also a matrix form for (13). On the generic rank-$k-1$ locus, let $L^{\#}$ be the inverse of $L$ on the subspace orthogonal to $\mathbf1$, extended as zero on $\mathbf1$, and put $s=(S_1,\ldots,S_k)^{\mathsf T}$. Then

\[
\mathcal W_2
=\tau\left[
S\operatorname{tr}\big(L^{\#}\operatorname{diag}s\big)
-s^{\mathsf T}L^{\#}s\right].
\tag{15}
\]

This follows by a block determinant expansion of $L+\epsilon\operatorname{diag}s$ along its constant null vector; its nonzero block determinant is $k\tau$. Equation (13) remains the polynomial definition at exceptional points, so the inverse in (15) does not introduce a contour prescription or an extra physical pole.

## Complete spin source

Keep the original source coordinates $z=(a,1+b)$ and both source families, with $\ell$ unshifted sources. Let $\mathcal U_{\mathcal T}$ be the complete twist-independent dressed second determinant evaluated on the train partition, given explicitly by equation (15) of [the multi-train dressed determinant](rational-multitrain-dressed-determinant.md). Its remaining matrix has size $2(k-1)$; its source coordinates $q=(a,b)$ remain distinct from the original $z=(a,1+b)$ used here. Define

\[
W=\frac{\prod_{\alpha=1}^k (u_\alpha+s_\alpha-1)/(u_\alpha-1)}
{\prod_i h(z_i)},
\qquad
E=\sum_i e(z_i)
-\sum_{\alpha=1}^k\frac{s_\alpha}{2(u_\alpha-1)(u_\alpha+s_\alpha-1)},
\]

with $h(z)=z/(z-1)$ and $e(z)=1/[2z(z-1)]$. Apart from the original factor $1/[2^n(n!)^2]$ and remaining differentials, the complete generating residue is

\[
\mathcal N_{\mathcal T}\mathcal U_{\mathcal T}
e^{itE}W^m\kappa^{m-\ell}D(\kappa).
\]

Applying $2\Delta_m\partial_\kappa^2|_1$ and substituting (14) gives the completely evaluated train-graph source

\[
\boxed{
\begin{aligned}
4(-1)^{k-1}\mathcal N_{\mathcal T}\mathcal U_{\mathcal T}e^{itE}W^m
\Big\{&(W+W^{-1}-2)
\big[\tau T+(\chi+(m-\ell)\tau)S-\mathcal W_2\big]\\
&+(W-W^{-1})\tau S\Big\}.
\end{aligned}
}
\tag{16}
\]

The second line is required by the $m$ dependence of the counting prefactor. Time subtraction replaces $e^{itE}$ by $e^{itE}-1$. The source family variables have not been merged, integrated out, or interpreted as probabilities.

Equation (16) reduces the counting source to quantities on a graph of $k$ interacting trains. The first derivative retains one collective zero, while the Hessian includes a weighted two-component forest term and the explicit center-dependent edge response. Cross-train weights can be complex and can have either sign. The result supplies a finite collective algebra suitable for further contour work; it does not establish a sum over disjoint trains, cancel all other contour configurations, or control the growing-time and growing-train limits.
