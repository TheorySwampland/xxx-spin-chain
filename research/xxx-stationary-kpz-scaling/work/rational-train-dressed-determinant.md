# Dressed determinant on a complete rational train

Date: 2026-11-15. Status: exact algebraic identity with a complete derivation, not independently reviewed. No numerical computation was performed.

The second determinant in the rational source has a closed product on every complete consecutive row train. Combining it with [the complete first-determinant counting polynomial](rational-row-train-residue.md) evaluates both determinants and the entire local spin mark at arbitrary train length. All interior row factors cancel from the dressed second determinant. This provides explicit residue weights for a future contour decomposition; it does not supply that decomposition or its long-time asymptotic.

## Product identity

Let $s\geq1$, take $w_j=u+j$ for $0\leq j<s$, and define

\[
g(x)=\frac1{x(x^2-1)},\qquad
P(x)=\prod_{k=1}^{s}(x-q_k),\qquad
\Delta(q)=\prod_{i<j}(q_j-q_i),\qquad N_s=\frac{s(s-1)}2.
\tag{1}
\]

For generic variables, with meromorphic continuation elsewhere,

\[
\boxed{
\det_{\substack{0\leq j<s\\1\leq k\leq s}}g(u+j-q_k)
=\frac{(-1)^{N_s}}{2^s}
\frac{\Delta(q)\displaystyle\prod_{r=1}^{s+1}r!}
{\displaystyle\prod_{r=-1}^{s}P(u+r)}.
}
\tag{2}
\]

The source coordinates $q$ in (2) are the common small-circle coordinates $(a,b)$, not the original shifted coordinates $z=(a,1+b)$ of the first determinant. Keeping this distinction is necessary in a mixed source sector.

To prove (2), use

\[
g(x)=\frac12\left(\frac1{x-1}-\frac2x+\frac1{x+1}\right).
\tag{3}
\]

Let $D$ be the $s\times(s+2)$ second-difference matrix, with row $j$ having entries $(1,-2,1)/2$ at columns $j,j+1,j+2$. Let $C_{pk}=1/(u+p-1-q_k)$, $0\leq p\leq s+1$. The determinant on the left of (2) is $\det(DC)$.

The maximal minor of $D$ obtained by deleting columns $p<r$ is

\[
\det D_{\widehat p\widehat r}
=2^{-s}(-1)^{p+r+1}(r-p).
\tag{4}
\]

One derivation observes that the kernel of $D$ is spanned by the vectors $(1)_p$ and $(p)_p$. Complementary maximal minors are therefore the signed two-by-two minors of these two vectors. Deleting columns zero and one leaves a triangular matrix with determinant $2^{-s}$, fixing the normalization and sign in (4).

Write $x_p=u+p-1$ and $P_p=P(x_p)$. The Cauchy determinant on the retained $s$ rows is

\[
\det C_{\widehat p\widehat r}
=(-1)^{N_s}\frac{\Delta(x_{\widehat p\widehat r})\Delta(q)}
{\prod_{j\ne p,r}P_j}.
\tag{5}
\]

The full equally spaced Vandermonde is $\Delta(x_0,\ldots,x_{s+1})=\prod_{j=1}^{s+1}j!$, and removing the two rows gives

\[
\Delta(x_{\widehat p\widehat r})
=\frac{\Delta(x_0,\ldots,x_{s+1})(r-p)}
{p!(s+1-p)!r!(s+1-r)!}.
\tag{6}
\]

Cauchy–Binet, (4)–(6), and a common denominator reduce (2) to

\[
\sum_{p<r}
\frac{(-1)^{p+r+1}(r-p)^2P_pP_r}
{p!(s+1-p)!r!(s+1-r)!}=1.
\tag{7}
\]

For an explicit evaluation, put $v_p=(-1)^p\binom{s+1}{p}$ and $A_j=\sum_pv_pp^jP_p$. Since $P(u+p-1)$ is monic of degree $s$ in $p$, finite differences give

\[
A_0=0,\qquad A_1=(-1)^{s+1}(s+1)!.
\]

On the other hand,

\[
\sum_{p<r}v_pv_r(r-p)^2P_pP_r=A_0A_2-A_1^2=-[(s+1)!]^2.
\tag{8}
\]

Dividing by the squared factorial and changing the sign gives (7), completing the proof. No large-$s$ approximation or generic nonvanishing argument is needed.

## Cancellation in the complete dressed source

In a sector with $\ell+r=s$, let

\[
A(x)=\prod_{i=1}^{\ell}(x-a_i),\qquad
B(x)=\prod_{k=1}^{r}(x-b_k),\qquad P=AB,
\]

\[
\mathcal D(a,b)=
\prod_{i,i'}(a_i-a_{i'}-1)
\prod_{k,k'}(b_k-b_{k'}-1)
\prod_{i,k}(b_k-a_i)^2.
\tag{9}
\]

The twist-independent dressed second determinant from [the source-contour factorization](rational-source-contour.md) is

\[
\mathcal U(w;a,b)=
\frac{(-1)^{\ell r}}{\mathcal D(a,b)}
\prod_j A(w_j-1)B(w_j)\det[g(w_j-q_k)].
\tag{10}
\]

On the complete train, the numerator in (10) cancels every interior factor in the denominator of (2). The result is

\[
\boxed{
\mathcal U_{\rm tr}
=\frac{(-1)^{\ell r+N_s}}{2^s}
\frac{\Delta(q)\displaystyle\prod_{j=1}^{s+1}j!}
{\mathcal D(a,b)A(u+s-1)A(u+s)B(u-1)B(u+s)}.
}
\tag{11}
\]

The empty-source polynomials equal one. Formula (11) retains the mixed source pole and both endpoint families. It is generally nonzero on either source polydisk.

## Complete local spin weight

For $s\geq2$, use the first-determinant notation

\[
Q(x)=\prod_{k=1}^{s}(x-z_k)=A(x)B(x-1),\qquad
K_s=\frac{\Delta(z)}{\left(\prod_{j=1}^{s-2}j!\right)Q(u)Q(u+s-1)}.
\tag{12}
\]

The first two counting derivatives of its train residue are $(s-1)!K_sL_s$ and $2(s-1)!K_sJ_s$, where

\[
L_s=su+\frac{s(s-1)}2-e_1(z),
\]

\[
J_s=\frac{s(s-1)}2\left[\left(u+\frac s2\right)^2+\frac{s-2}{12}\right]
-(s-1)e_1(z)\left(u+\frac s2\right)+e_2(z).
\tag{13}
\]

Let $W=\prod_jh(w_j)/h(z_j)$ and $E=\sum_j[e(z_j)-e(w_j)]$, evaluated on the train, and $d(W)=W+W^{-1}-2$. Multiplying (11) by (12), the physical spin mark, and the original coefficient normalization gives the following complete time-subtracted local residue for this one labelled train:

\[
\boxed{
\begin{aligned}
\mathcal R_{s,\ell}(m,t;u,a,b)
={}&\frac{4(-1)^{\ell r+N_s}(s+1)[(s-1)!]^2}{4^s}
\frac{\Delta(q)\Delta(z)}{\mathcal D(a,b)\mathcal E_s(u;a,b)}
W^m(e^{itE}-1)\\
&\times\left\{d(W)[J_s+(m-\ell)L_s]+(W-W^{-1})L_s\right\},
\end{aligned}}
\tag{14}
\]

where the endpoint denominator is

\[
\mathcal E_s=
A(u)A(u+s-1)^2A(u+s)
B(u-1)^2B(u+s-2)B(u+s).
\tag{15}
\]

All remaining contour differentials, and the sector and train multiplicities of any future contour decomposition, remain to be included. Without time subtraction, replace $e^{itE}-1$ by $e^{itE}$. The factorial coefficient in (14) comes from

\[
\frac{4(s-1)!}{2^s(s!)^2}\,
\frac1{2^s}\,
\frac{\prod_{j=1}^{s+1}j!}{\prod_{j=1}^{s-2}j!}
=\frac{4(s+1)[(s-1)!]^2}{4^s}.
\]

The source ratio itself has the useful factorization

\[
\frac{\Delta(q)\Delta(z)}{\mathcal D(a,b)}
=(-1)^s
\frac{\Delta(a)^2\Delta(b)^2}
{\prod_{i<i'}[1-(a_{i'}-a_i)^2]
\prod_{k<k'}[1-(b_{k'}-b_k)^2]}
\prod_{i,k}\frac{1+b_k-a_i}{b_k-a_i}.
\tag{16}
\]

Thus the complete train has double alternants within each source family and only a simple mixed source pole. This does not authorize merging the source contours before integration. The fixed nested prescription remains in force.

Equations (11), (14), and (16) leave no determinant unevaluated for a complete train. [The first static source coefficient](rational-train-first-source-coefficient.md) evaluates the source integral at its first nonzero separation, and [the fused-residue theorem](rational-train-fused-residue.md) proves that its remaining contour integral survives with alternating signs at every length. General dynamic source integration, partial trains and their mutual interactions, and cancellation against other residue families remain separate tasks. A nonzero local residue is not a positive physical mode, and its slow fused dispersion alone does not determine the stationary KPZ profile.
