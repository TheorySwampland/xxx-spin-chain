# Rational static grading

Date: 2026-11-15. Status: an all-order static coefficient identity for the original master-equation grading, not independently reviewed. No simulation or numerical quadrature was performed.

## Result

Let $Q_n(\kappa;M,0)$ be the original complete order-$n$ coefficient of the compact rational master series at integer separation $M\geq0$, including its original factor $1/[2^n(n!)^2]$. Then

\[
\boxed{
Q_n(\kappa;M,0)
=\binom Mn\kappa^{M-n}\left(\frac{1-\kappa}{2}\right)^n,
\qquad 0\leq n\leq M,
}
\tag{1}
\]

and $Q_n=0$ for $n>M$. In particular, the integrated static coefficient has a zero of order $n$ at $\kappa=1$, although its first determinant generically has only a simple zero before integration. The integration order has not been regrouped.

The proof first establishes invariance of every fixed static coefficient under addition of a jointly holomorphic kernel to its second determinant. A product-state magnetic bias then separates the original integration orders as distinct powers of its occupation probability.

## Static coefficient

At $t=0$, every shifted-source sector vanishes and the remaining orders satisfy $n\leq M$. This is the static reduction of [Sakai, arXiv:cond-mat/0703319v4, equation (5.1)](https://arxiv.org/html/cond-mat/0703319v4). It also follows from the separate-source shrinking criterion in [the separated-jet note](rational-source-separated-jet.md): a nonzero static sector requires $K(M+K)\leq0$ and $L(L-M)\leq0$.

Choose $|w_j|=c<1/2$ and $|z_j|=\epsilon<c$, with $c+\epsilon<1$. Put

\[
h(w)=\frac{w}{w-1},\qquad
F_M(w)=h(w)^M,
\]

\[
P_n(w,z)=\prod_{i,j=1}^{n}\frac{w_i-z_j-1}{z_i-z_j-1},
\]

\[
A_i=\prod_{l=1}^{n}\frac{w_i-z_l-1}{w_i-w_l-1},
\qquad
B_i=\prod_{l=1}^{n}\frac{w_i-z_l+1}{w_i-w_l+1},
\]

\[
M_\kappa(i,j)
=\frac{A_i}{(w_i-z_j)(w_i-z_j-1)}
+\frac{\kappa B_i}{(w_i-z_j)(w_i-z_j+1)}.
\tag{2}
\]

For a kernel $G$, define the coefficient without the external occupation and counting factors by

\[
I_n[G;\kappa,M]
=\frac1{(n!)^2}
\oint\frac{d^nw\,d^nz}{(2\pi i)^{2n}}
\prod_{i=1}^{n}\frac{F_M(w_i)}{F_M(z_i)}
\,P_n(w,z)\det M_\kappa\det[G(w_i,z_j)].
\tag{3}
\]

The actual unpolarized coefficient is $Q_n=2^{-n}\kappa^{M-n}I_n[g;\kappa,M]$, where $g(w-z)=1/[(w-z)((w-z)^2-1)]$. For $n=0$, set $I_0=1$.

## Holomorphic-kernel invariance

Suppose $G(w,z)$ has only its diagonal pole $w=z$ inside the row disk, and is holomorphic as a source function on $|z|<c$ when $w$ lies on the row circle. Let $H(w,z)$ be jointly holomorphic on a neighborhood of the row/source disks. Then

\[
\boxed{
I_n[G+H;\kappa,M]=I_n[G;\kappa,M].
}
\tag{4}
\]

To prove this, differentiate the second determinant along $G+sH$. Each term has one marked row, say row $k$, replaced by $H(w_k,z_j)$. This marked row is holomorphic in $w_k$. The factor $F_M(w_k)$ is also holomorphic throughout the row disk, including zero, because $M\geq0$. The only enclosed $w_k$ poles are therefore the simple poles of the first determinant at $w_k=z_j$. The translated row and source poles lie outside because $2c<1$ and $c+\epsilon<1$.

Work first with distinct source positions. At $w_k=z_j$, define the contact values

\[
A_{k|j}=\frac{\prod_{l\ne j}(z_j-z_l-1)}{\prod_{i\ne k}(z_j-w_i-1)},
\qquad
B_{k|j}=\frac{\prod_{l\ne j}(z_j-z_l+1)}{\prod_{i\ne k}(z_j-w_i+1)}.
\]

Only column $j$ of the first determinant has a pole there, and its residue is $\kappa B_{k|j}-A_{k|j}$. In every other row, the factor containing source $z_j$ cancels the factor containing the deleted row $w_k=z_j$. Thus the cofactor is exactly the $(n-1)$-row matrix with that row and source removed.

The product preceding the determinants obeys

\[
P_n\big|_{w_k=z_j}=\frac{P_{n-1}}{B_{k|j}}.
\]

Consequently the combined residue of that product and the first determinant is

\[
\boxed{
\operatorname*{Res}_{w_k=z_j}
\{P_n\det M_\kappa\}
=(-1)^{k+j}P_{n-1}
\left(\kappa-\frac{A_{k|j}}{B_{k|j}}\right)
\det M_\kappa^{(n-1)}.
}
\tag{5}
\]

The ratio $A_{k|j}/B_{k|j}$ has only shifted differences in its denominators. It is therefore holomorphic in $z_j$ inside its source contour. The phase factors cancel exactly as $F_M(w_k)/F_M(z_j)=1$. In the marked second determinant, row $k$ becomes $H(z_j,z_l)$ and is holomorphic in $z_j$; every other row depends on $z_j$ only through its $j$th entry $G(w_i,z_j)$, whose source poles lie outside that contour. All remaining factors in (5) are independent of $z_j$.

Thus the entire contact residue is holomorphic in $z_j$. Its subsequent $z_j$ integral vanishes. Summing over every contact and marked row proves that the derivative with respect to $s$ is zero, establishing (4). The identity extends across coincident source positions by the original determinant's holomorphy; no isolated pole introduced by a residue decomposition is retained.

The lemma applies at fixed $n$. It does not move a contribution between integration orders.

## Separating the original order by a magnetic bias

Introduce a product-state up-spin probability $p\in(0,1)$, with one-site density matrix $\rho_p=\operatorname{diag}(p,1-p)$. Equivalently keep the dimensionless magnetic bias fixed in the static high-temperature specialization. The auxiliary occupation is then

\[
\frac1{1+a}=p,\qquad a=\frac{1-p}{p}.
\]

The linear auxiliary equation is explicitly solved by

\[
\begin{aligned}
G_p(w,z)
&=\frac1{(w-z)(w-z-1)}
-p\frac{2}{(w-z)^2-1}\\
&=-\frac1{w-z}
+\frac{1-p}{w-z-1}
+\frac{p}{w-z+1}.
\end{aligned}
\tag{6}
\]

Indeed, its diagonal residue is $-1$; the convolution in the linear equation therefore gives minus the displayed regular kernel, multiplied by $p$. The shifted poles are outside the compact row/source disks. In particular, $G_p-G_{p'}$ is jointly holomorphic there. Equation (4) proves that

\[
I_n[G_p;\kappa,M]=I_n[G_{1/2};\kappa,M]=:I_n(\kappa,M)
\tag{7}
\]

for every $n$. One may even replace $G_p$ by the pure Cauchy principal part $-1/(w-z)$ in these static coefficients.

The original static master-equation coefficient in this biased state is therefore exactly

\[
Q_n^{(p)}(\kappa;M,0)
=p^n\kappa^{M-n}I_n(\kappa,M).
\tag{8}
\]

Here $p^n$ is the product of the $n$ occupation factors in that same coefficient. No statement about a probability interpretation of $n$ has been used.

The static generating operator is the product of $M$ diagonal factors $\operatorname{diag}(1,\kappa)$. In the product state its expectation is

\[
Q^{(p)}_\kappa(M,0)
=[p+(1-p)\kappa]^M
=[\kappa+(1-\kappa)p]^M.
\tag{9}
\]

This is also the static specialization of the adopted generating formula. The limit with a fixed dimensionless bias is entirely static: the exchange contribution to the Gibbs exponent tends to zero and the local state tends to $\rho_p^{\otimes\mathbb Z}$. Its auxiliary limit is the constant $a=(1-p)/p$ and (6). Only $0\leq n\leq M$ remain, so this specialization involves a finite sum, not a hidden uniform-in-order interchange.

Combining (8) and (9) gives the polynomial identity

\[
\sum_{n=0}^{M}p^n\kappa^{M-n}I_n(\kappa,M)
=[\kappa+(1-\kappa)p]^M.
\]

The coefficients of the distinct powers of $p$ agree. For $\kappa\ne0$,

\[
I_n(\kappa,M)=\binom Mn(1-\kappa)^n.
\tag{10}
\]

Both sides are polynomials in $\kappa$, so the identity extends to zero. Setting $p=1/2$ in (8) proves (1).

## Consequence for a contour deformation

At every $n\geq3$, the integrated static coefficient makes no contribution to either of the first two counting derivatives at $\kappa=1$. This cancellation includes all original row choices and all compact-contour residues at that order. It is stronger than the generic simple-zero property of $\det M_\kappa$, and is consistent with the nonzero isolated static train residues already computed: those residues must be canceled by their partners in any correct global contour deformation.

The result does not impose an order-$n$ counting zero at nonzero time. The proof of (4) uses that $F_M(w)=h(w)^M$ is holomorphic at the row origin. The real-time factor $e^{-it/[2w(w-1)]}$ introduces an essential singularity there, so the marked-row contour acquires an additional contribution and the static proof stops at that explicit point. Time subtraction removes (1) order by order, while the surviving collective dynamical terms remain to be evaluated.
