# Shifted anchor second determinant

Date: 2026-11-15. Status: exact dressed-determinant insertion identity, not independently reviewed. No numerical quadrature or simulation was performed. The calculation retains both source families and their mixed denominators. It evaluates the finite second-determinant factor at a shifted-source train anchor; the first-determinant pole, coefficient normalization, spin mark, and contour-crossing orientation remain separate factors.

The anchor is a train top $v=b+1$, where $b$ is a shifted-source coordinate and its original first-determinant source is $z=b+1$. A train of length at least two also has a row at $b$. For length at least three it has a row at $b-1$ as well. The latter row contributes to the anchor limit and cannot be omitted.

## Convention

Select the last shifted source $b=b_r$, and write

\[
A(x)=\prod_{i=1}^{\ell}(x-a_i),\qquad
B_0(x)=\prod_{h=1}^{r-1}(x-b_h),\qquad
B(x)=(x-b)B_0(x),\qquad n=\ell+r.
\tag{1}
\]

Put

\[
D_n=
\prod_{i,i'}(a_i-a_{i'}-1)
\prod_{h,h'}(b_h-b_{h'}-1)
\prod_{i,h}(b_h-a_i)^2,
\qquad c_n=\frac{(-1)^{\ell r}}{D_n},
\tag{2}
\]

and let $D_0,c_0$ denote the same quantities after deleting $b$. Define

\[
N_0(x)=A(x-1)B_0(x),\qquad
G(x)=\big(g(x-q_j)\big)_{q_j\in(a,b_1,\ldots,b_{r-1})},
\qquad g(y)=\frac1{y(y^2-1)}.
\tag{3}
\]

The reduced dressed row is $K_0(x)=N_0(x)G(x)$. For an ordered list $Y$ of $n-1$ row positions, set

\[
U_0(Y)=c_0\det[K_0(y)]_{y\in Y}.
\tag{4}
\]

This is exactly the ordinary dressed second determinant with the selected shifted source removed. It is defined for arbitrary row positions, including the configurations with a moved endpoint used below.

The full dressed second determinant is

\[
U_n(w)=c_n\det K_n(w),
\]

where its row at $x$ has the entries

\[
\boxed{
K_n(x)=
\left((x-b)K_0(x),\;rac{N_0(x)}{(x-b)^2-1}\right).
}
\tag{5}
\]

Equation (5) follows by multiplying the $g$-kernel row by $A(x-1)B(x)$ and canceling the factor $x-b$ in the selected $b$ column. It retains the original source denominator through $c_n$.

The source-prefactor ratio is

\[
\boxed{
\frac{c_n}{c_0}
=\frac{(-1)^n}{A(b)^2B_0(b-1)B_0(b+1)}.
}
\tag{6}
\]

Indeed,

\[
\frac{D_n}{D_0}
=-A(b)^2\prod_{h<r}[1-(b-b_h)^2]
=(-1)^rA(b)^2B_0(b-1)B_0(b+1).
\]

Combining this with $(-1)^{\ell r-\ell(r-1)}=(-1)^\ell$ proves (6). Thus no mixed-source denominator is lost in the reduction.

## Length-two anchor

Place the selected train last in the row order, and write its last two rows as

\[
b+\varepsilon,\qquad b+1+\varepsilon.
\]

Let $X$ denote all other rows, in their inherited order. Assume these other rows are distinct from $b-1,b,b+1$ and avoid the remaining source poles. They may depend holomorphically on $\varepsilon$; only their values at zero enter the answer. The dressed determinant is regular at $\varepsilon=0$, with

\[
\boxed{
\left.U_n(X,b+\varepsilon,b+1+\varepsilon)\right|_{\varepsilon=0}
=R_b(X)
\left[
\frac{N_0(b+1)}2U_0(X,b)
+N_0(b)U_0(X,b+1)
\right],
}
\tag{7}
\]

where

\[
R_b(X)=\frac{(-1)^n\prod_{x\in X}(x-b)}
{A(b)^2B_0(b-1)B_0(b+1)}.
\tag{8}
\]

For a proof, expand the determinant in its selected last column. At the lower row, the selected entry tends to $-N_0(b)$ and its other entries are $\varepsilon K_0(b)+O(\varepsilon^2)$. At the top row, the selected entry is $N_0(b+1)/(2\varepsilon)+O(1)$, while its other entries tend to $K_0(b+1)$. The lower-column cofactor has sign minus, canceling the sign of $-N_0(b)$; the top-column cofactor has sign plus. Every other cofactor contains the vanishing lower row and tends to zero. Extracting $(x-b)$ from every spectator row and using (6) proves (7).

In kernel-row notation, the two surviving terms have the common scalar $N_0(b)N_0(b+1)$ and replace the final reduced row by

\[
\frac12G(b)+G(b+1).
\tag{9}
\]

This is a row insertion, not generally a scalar multiple of the ordinary reduced determinant.

## Longer-train anchor

For a train of length $s\geq3$, its last three rows are

\[
b-1+\varepsilon,\qquad b+\varepsilon,\qquad b+1+\varepsilon.
\tag{10}
\]

Let $X$ now denote the other $n-3$ rows, which avoid these three values and the remaining source poles. The exact anchor value is

\[
\boxed{
\begin{aligned}
&\left.U_n(X,b-1+\varepsilon,b+\varepsilon,b+1+\varepsilon)\right|_{\varepsilon=0}\\
&\quad=\widetilde R_b(X)
\left[
\frac{N_0(b+1)}2U_0(X,b-1,b)
+N_0(b)U_0(X,b-1,b+1)
+\frac{N_0(b-1)}2U_0(X,b,b+1)
\right],
\end{aligned}
}
\tag{11}
\]

with

\[
\widetilde R_b(X)
=\frac{(-1)^{n+1}\prod_{x\in X}(x-b)}
{A(b)^2B_0(b-1)B_0(b+1)}.
\tag{12}
\]

There are three contributions to the selected-column expansion. The top row has residue $N_0(b+1)/2$; the bottom row in (10) has residue $-N_0(b-1)/2$; the middle row has finite value $-N_0(b)$. Every pole is canceled by the single factor $\varepsilon$ in the middle row of the corresponding cofactor. Accounting for the ordered cofactor signs and the factor $-1$ in the nonselected entries of the $b-1$ row gives

\[
\begin{aligned}
\left.\det K_n\right|_{\varepsilon=0}
=-\prod_{x\in X}(x-b)\Big[
&\frac{N_0(b+1)}2\det K_0(X,b-1,b)\\
&+N_0(b)\det K_0(X,b-1,b+1)\\
&+\frac{N_0(b-1)}2\det K_0(X,b,b+1)
\Big].
\end{aligned}
\tag{13}
\]

Multiplying by $c_n/c_0$ proves (11). Derivatives of spectator rows and scalar factors cannot enter: they multiply either an already finite contribution or a cofactor which vanishes at least to first order before the simple selected-column pole is used.

The last term in (11) is absent at length two and is essential at every longer train. It comes from the genuine source divisor at $w=b-1$ which meets the train at the same anchor value. Treating only the top-row pole and the middle-row zero would miss it.

In the undressed kernel rows, all three terms in (11) have the common scalar $N_0(b-1)N_0(b)N_0(b+1)$. Their two-row alternating form is

\[
\frac12G(b-1)\wedge G(b)
+G(b-1)\wedge G(b+1)
+\frac12G(b)\wedge G(b+1)
\]

\[
\boxed{
=[G(b-1)+\tfrac12G(b)]\wedge[G(b+1)+\tfrac12G(b)].
}
\tag{14}
\]

Thus the anchor is an explicit update of two rows of the reduced kernel determinant. Formula (14) keeps their determinant coupling to every spectator row; no inverse matrix or generic nonzero minor is needed.

## Scalar ratio on a complete train

Suppose the selected train is the complete row configuration, so $n=s\geq2$ and

\[
u=b+2-s,\qquad w=(u,u+1,\ldots,b,b+1).
\]

Let $U_{s-1}^{\rm short}$ denote the ordinary dressed second determinant after deleting the top row $b+1$ and the selected source $b$, leaving the consecutive train $(u,\ldots,b)$. The closed product from [the dressed-train note](rational-train-dressed-determinant.md) yields

\[
\boxed{
\left.U_s^{\rm train}\right|_{v=b+1}
=\frac{(s+1)!}{4(s-1)}
\frac{B_0(b)}{A(b+2)B_0(b-1)B_0(b+2)}
\;U_{s-1}^{\rm short}.
}
\tag{15}
\]

This identity includes the source denominator $D_n$. To derive it directly, divide the length-$s$ product by the length-$(s-1)$ product. Their factorial ratio is $(s+1)!$, their power-of-two ratio is $1/2$, and the Vandermonde ratio is $A(b)B_0(b)$. The endpoint factors contribute

\[
\frac{A(b)}{A(b+2)}\,
\frac{B_0(b+1)}{2B_0(b+2)}\,
\frac1{1-s}.
\]

Combine these with (6) and the train-sign ratio $(-1)^{s-1}$. Since $n=s$, all signs cancel and all remaining factors reduce to (15).

For the mixed length-two case, $A(x)=x-a$ and $B_0=1$. With $d=b-a$, (15) gives

\[
\frac{U_2^{\rm train}(b,b+1;a,b)}{U_1(b;a)}
=\frac{3}{2(d+2)},
\qquad
U_1(b;a)=-\frac1{d(d+1)}.
\tag{16}
\]

This is the dressed second-determinant factor of the explicit two-row shifted-source anchor. Its coefficient normalization and first-determinant anchor residue are additional factors.

## Scope

Equations (7) and (11) apply with arbitrary spectator rows and therefore with arbitrary generic spectator-train partitions. The shortened configuration does not close under a scalar multiplier in general: one or two endpoint rows acquire the explicit insertions (9) or (14). A complete single train is special because the kernel determinant has the closed product which reduces that insertion to (15).

All formulas are local meromorphic identities with the chosen row and source orders. Selecting a different shifted-source label or placing the anchored train elsewhere requires the corresponding determinant permutation signs; these cancel in the complete two-determinant integrand when both factors are reordered consistently. Extra simultaneous anchors or source collisions require their own joint prescription.

The dressed second determinant is regular at the anchor under these genericity conditions. The complete master-equation anchor residue must still combine its value with the first-determinant residue, the exact phase cancellation of the deleted row and source, the original occupation and factorial normalization, and the full spin operation. The identities do not assign an independent physical weight to this anchor or justify a long-time asymptotic.
