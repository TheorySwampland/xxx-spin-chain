# Dressed determinant for interacting rational trains

Date: 2026-11-15. Status: exact arbitrary-length algebra with complete derivation, not independently reviewed. A few exact rational specializations were used to fix the global sign; no numerical quadrature or dynamical simulation was performed.

For rows partitioned into $k$ consecutive trains, the rational dressed second determinant reduces to a matrix of size $2(k-1)$, independent of the individual train lengths. The reduction retains the interactions between trains. Its one-train specialization is [the product identity](rational-train-dressed-determinant.md); the first nontrivial interaction is an explicit two-by-two moment determinant for two trains.

This is an identity on a specified multitrain residue locus. It does not assert a decomposition of the original integration cycle into disjoint trains, and its factors must not be assigned independent physical probabilities.

## Train and augmented node

Let $s_\alpha\geq1$, $1\leq\alpha\leq k$, and $n=\sum_\alpha s_\alpha$. Order the rows by train and then by increasing integer displacement:

\[
w_{\alpha,j}=u_\alpha+j,\qquad 0\leq j<s_\alpha.
\tag{1}
\]

Each train has two additional nodes,

\[
X_\alpha=\{u_\alpha-1,u_\alpha,\ldots,u_\alpha+s_\alpha\},
\qquad X=\bigsqcup_{\alpha=1}^{k}X_\alpha,
\qquad N=n+2k.
\tag{2}
\]

The order on $X$ is the same block order. Assume all augmented nodes are distinct and avoid the source points initially. Define

\[
P(x)=\prod_{a=1}^{n}(x-q_a),\qquad
R(x)=\prod_{x_i\in X}(x-x_i),\qquad
\Delta(X)=\prod_{i<j}(x_j-x_i),
\]

\[
T_h^\alpha=\sum_{x\in X_\alpha}\frac{x^hP(x)}{R'(x)},\qquad h\geq0.
\tag{3}
\]

The common source coordinates are $q=(a,b)$, while the original source coordinates of the first determinant are $z=(a,1+b)$. The present determinant uses $q$.

For $k\geq2$, form a $2(k-1)\times2(k-1)$ matrix $Z$ with rows $h=0,\ldots,2k-3$ and paired columns $(\alpha,0),(\alpha,1)$ for $1\leq\alpha<k$:

\[
Z_{h,(\alpha,0)}=T_h^\alpha,\qquad
Z_{h,(\alpha,1)}=T_{h+1}^\alpha.
\tag{4}
\]

For $k=1$, take $\det Z=1$. Any one train can be omitted instead of the last one, by the total-moment identities proved below.

## Exact determinant reduction

With $g(v)=1/[v(v^2-1)]$ and $N_n=n(n-1)/2$,

\[
\boxed{
\det[g(w_{\alpha,j}-q_a)]
=\frac{(-1)^{N_n+k+1}}{2^n}
\frac{\Delta(q)\Delta(X)\det Z}
{\prod_{x\in X}P(x)}.
}
\tag{5}
\]

All equalities extend meromorphically. Coincident augmented nodes can introduce apparent poles in (3), but their combined expression in (5) must be continued as a whole. Such apparent poles are not additional divisors of the original determinant.

To prove (5), use $g(v)=[(v-1)^{-1}-2v^{-1}+(v+1)^{-1}]/2$. Let $D$ be the block-diagonal second-difference matrix with block sizes $s_\alpha\times(s_\alpha+2)$, and let $C_{ia}=1/(x_i-q_a)$. The left side of (5) equals $\det(DC)$.

Let $V$ be the $N\times n$ polynomial evaluation matrix $V_{ih}=x_i^h$, $0\leq h<n$. Multiplying the $a$th Cauchy column by $P(x_i)$ gives the polynomial $P(x)/(x-q_a)$, whose coefficient determinant is $(-1)^{N_n}\Delta(q)$. Therefore

\[
\det(DC)=(-1)^{N_n}\Delta(q)
\det[D\operatorname{diag}(P(x_i)^{-1})V].
\tag{6}
\]

The kernel of $D$ has the following $N\times2k$ basis $K$: on block $\alpha$, its two corresponding columns are $1,x_i$, and they vanish on every other block. Complementary minors give, for any $N\times n$ matrix $B$,

\[
\det(DB)=2^{-n}\det[K,B].
\tag{7}
\]

The normalization can be fixed by deleting the first two nodes of every block from $D$. Its retained minor is triangular with determinant $2^{-n}$, and the corresponding $K$ minor has determinant one. The complementary sign is positive: the deleted zero-based row-index sum has parity $k$, as does $0+1+\cdots+(2k-1)$. All other complementary minors obey the same identity because $DK=0$ and both matrices have full respective rank.

Apply (7) to $B=\operatorname{diag}(P^{-1})V$, and multiply each row of the resulting large determinant by $P(x_i)$:

\[
\det(DC)=\frac{(-1)^{N_n}}{2^n}
\frac{\Delta(q)}{\prod_iP(x_i)}
\det[\operatorname{diag}(P)K,V].
\tag{8}
\]

The remaining determinant is a polynomial interpolation determinant. Move its $n$ monomial columns to the left, which has even sign $(-1)^{2kn}=1$. Express the other columns in the full monomial evaluation basis of degrees $0,\ldots,N-1$. The low $n$ degrees are already occupied, so only the highest $2k$ coefficients enter. Lagrange interpolation gives these high coefficients as triangular combinations of the moments (3), with the moment index reversed. Thus

\[
\det[\operatorname{diag}(P)K,V]
=(-1)^k\Delta(X)\det\widetilde Z,
\tag{9}
\]

where $\widetilde Z$ has rows $h=0,\ldots,2k-1$ and all $k$ pairs of columns $(T_h^\alpha,T_{h+1}^\alpha)$. More explicitly, the coefficient of $x^{N-1-h}$ in $R(x)/(x-x_i)$ is a monic degree-$h$ polynomial in $x_i$, plus lower powers determined by $R$. The associated row change is triangular with diagonal one. Reversing $2k$ rows contributes $(-1)^{(2k)(2k-1)/2}=(-1)^k$, proving (9).

Finally, for every polynomial $f$ of degree at most $N-1$,

\[
\sum_{x_i\in X}\frac{f(x_i)}{R'(x_i)}=[x^{N-1}]f(x).
\tag{10}
\]

Since $P$ is monic of degree $n$, (10) implies

\[
\sum_\alpha T_h^\alpha=0\quad(0\leq h\leq2k-2),
\qquad \sum_\alpha T_{2k-1}^\alpha=1.
\tag{11}
\]

The next total moment is $\sum_\alpha T_{2k}^\alpha=\sum_i x_i-\sum_a q_a$, from the remainder of $x^{2k}P(x)$ modulo $R(x)$. Replace the final pair of columns of $\widetilde Z$ by the sums of each type over all trains. Its upper-right block vanishes, and its lower-right block is

\[
\begin{pmatrix}0&1\\1&\sum_i x_i-\sum_aq_a\end{pmatrix}.
\]

Hence $\det\widetilde Z=-\det Z$. Combining this with (8)–(9) proves (5). For one train, the same two-by-two block gives $\det\widetilde Z=-1$, recovering the earlier product formula exactly.

## Finite difference and interaction

The moment sums can be evaluated without any determinant whose size grows with train length. Put

\[
R_{{\rm out},\alpha}(x)=\prod_{\beta\ne\alpha}\prod_{y\in X_\beta}(x-y).
\]

At the $r$th node $x=u_\alpha-1+r$, $0\leq r\leq s_\alpha+1$,

\[
R'(x)=(-1)^{s_\alpha+1-r}r!(s_\alpha+1-r)!
R_{{\rm out},\alpha}(x).
\]

Therefore the exact moments are the rational finite differences

\[
\boxed{
T_h^\alpha=\frac1{(s_\alpha+1)!}
\left.\Delta^{s_\alpha+1}
\left[\frac{x^hP(x)}{R_{{\rm out},\alpha}(x)}\right]
\right|_{x=u_\alpha-1}.
}
\tag{12}
\]

Here $\Delta f(x)=f(x+1)-f(x)$. Equivalently, (3) is the sum of residues of $x^hP(x)/R(x)$ around the nodes in block $\alpha$. These auxiliary residue cycles describe the algebraic moments, not a deformation of the physical source contour.

For two trains, the entire nontrivial determinant is

\[
\det Z=T_0^1T_2^1-(T_1^1)^2
=\sum_{\substack{x,y\in X_1\\x<y}}
\frac{P(x)P(y)(x-y)^2}{R'(x)R'(y)}.
\tag{13}
\]

The order symbol in the sum means the fixed node order. All interactions with the other train remain in $R'$. Equation (13) has no positivity interpretation on the complex source contours. It also shows explicitly why multiplying two independent single-train product formulas would omit a necessary factor.

## Complete dressed second determinant

Write $n=\ell+r$, $P=AB$, where $A(x)=\prod_i(x-a_i)$ and $B(x)=\prod_j(x-b_j)$. Use the source denominator

\[
\mathcal D(a,b)=\prod_{i,i'}(a_i-a_{i'}-1)
\prod_{j,j'}(b_j-b_{j'}-1)\prod_{i,j}(b_j-a_i)^2.
\tag{14}
\]

The twist-independent dressed second determinant is $\mathcal U=(-1)^{\ell r}\prod_wA(w-1)B(w)\det g/\mathcal D$. The row numerator cancels the interior factors of $\prod_{x\in X}P(x)$ independently in each train, leaving

\[
\boxed{
\mathcal U_{\rm multi}
=\frac{(-1)^{\ell r+N_n+k+1}}{2^n}
\frac{\Delta(q)\Delta(X)\det Z}
{\mathcal D(a,b)
\prod_{\alpha=1}^{k}
A(u_\alpha+s_\alpha-1)A(u_\alpha+s_\alpha)
B(u_\alpha-1)B(u_\alpha+s_\alpha)}.
}
\tag{15}
\]

As in the original source factorization, the full dressed second factor is $\kappa^r\mathcal U_{\rm multi}$. The original occupation/factorial coefficient $1/[2^n(n!)^2]$ is separate and has not been included in (15).

For any fixed number of trains, equations (12) and (15) keep every length through scalar products and finite differences, together with a matrix of size $2(k-1)$. If every train is a singleton, this size can exceed the original $n$; the reduction is useful for a few long trains and is not a uniform reduction for all partitions.

## Complete spin residue with endpoint factor

The [first-determinant reduction](rational-multitrain-first-determinant.md) and [train Laplacian mark](rational-train-laplacian-mark.md) complete the source on the same train configuration. Their reduced graph has $k$ vertices, with tree cofactor $\tau$, root-independent derivative $\chi$, two-component forest weight $\mathcal W_2$, and global source moments

\[
S=\sum_iw_i-\sum_i z_i,
\qquad
T=\frac12\left[S^2+\sum_iw_i^2-\sum_i z_i^2\right].
\tag{16}
\]

All of these quantities are explicitly defined in the Laplacian note. In particular, $\mathcal W_2$ retains the source sum in each of its two components, and $\chi$ is not an arbitrary gauge constant.

Write $v_\alpha=u_\alpha+s_\alpha-1$, and define the row polynomial outside train $\alpha$ by

\[
P_{{\rm row,out},\alpha}(x)=\prod_{\beta\ne\alpha}\prod_{j=0}^{s_\beta-1}(x-u_\beta-j).
\]

Let $Y$ be the ordered list of the $2k$ extra endpoints,

\[
Y=(u_1-1,v_1+1,\ldots,u_k-1,v_k+1),
\]

and define

\[
\mathcal A_{\mathcal T}=
\prod_{\alpha=1}^{k}\big[(s_\alpha-1)!s_\alpha!\big]^2
P_{{\rm row,out},\alpha}(u_\alpha-1)
P_{{\rm row,out},\alpha}(u_\alpha)
P_{{\rm row,out},\alpha}(v_\alpha)
P_{{\rm row,out},\alpha}(v_\alpha+1),
\tag{17}
\]

\[
\mathcal B_{\mathcal T}=
\prod_{\alpha=1}^{k}
A(u_\alpha)A(v_\alpha)^2A(v_\alpha+1)
B(u_\alpha-1)^2B(v_\alpha-1)B(v_\alpha+1).
\tag{18}
\]

The complete ordered train spin residue, including the original $1/[2^n(n!)^2]$ coefficient normalization and time subtraction, is

\[
\boxed{
\begin{aligned}
\mathcal R_{\mathcal T}
={}&\frac{4(-1)^{\ell r+N_n}}{4^n(n!)^2}
\frac{\Delta(q)\Delta(z)\Delta(Y)\det Z\,\mathcal A_{\mathcal T}}
{\mathcal D(a,b)\mathcal B_{\mathcal T}}
W^m(e^{itE}-1)\\
&\times\left\{
d(W)\big[\tau T+(\chi+(m-\ell)\tau)S-\mathcal W_2\big]
+(W-W^{-1})\tau S
\right\}.
\end{aligned}}
\tag{19}
\]

Here $d(W)=W+W^{-1}-2$, $W=\prod_i h(w_i)/h(z_i)$, $E=\sum_i[e(z_i)-e(w_i)]$, $h(x)=x/(x-1)$ and $e(x)=1/[2x(x-1)]$. The remaining differentials, train-label multiplicities and contour-crossing signs are not included. Removing the time subtraction replaces $e^{itE}-1$ by $e^{itE}$.

For completeness, the simplification of its scalar prefactor uses the elementary endpoint identity

\[
\frac{\Delta(X)}{\Delta(w)}
=\Delta(Y)\prod_{\alpha=1}^{k}(s_\alpha!)^2
P_{{\rm row,out},\alpha}(u_\alpha-1)
P_{{\rm row,out},\alpha}(v_\alpha+1).
\tag{20}
\]

To prove (20), move all extra endpoints to the end of the augmented-node list. This changes the Vandermonde sign by $(-1)^n$. The resulting cross product is $\prod_{y\in Y}P_{\rm row}(y)$. The internal row product at $u_\alpha-1$ is $(-1)^{s_\alpha}s_\alpha!$, and at $v_\alpha+1$ it is $s_\alpha!$. Their total sign cancels $(-1)^n$, giving (20).

Multiply (15) by the first-determinant normalization from the Laplacian note and use $Q(x)=A(x)B(x-1)$. This yields (17)–(18). The physical counting/spatial operation contributes $4(-1)^{k-1}$ times the bracket in (19). Combining it with the sign in (15) removes the dependence of the overall sign on $k$, and restoring $1/[2^n(n!)^2]$ gives the coefficient shown.

For one train, $\tau=1$, $\chi=-u_1$, $\mathcal W_2=0$, and $\Delta(Y)=s_1+1$. Formula (19) reduces exactly to the previously evaluated [complete one-train spin weight](rational-train-dressed-determinant.md). For general $k$, it uses only matrices indexed by trains, with the individual lengths retained through scalar products and finite differences. [The vertical-chamber theorem](rational-vertical-chamber.md) supplies a complete finite contour recursion in grouped, ordered cutoff limits. Source integration, cancellation between its anchor families and uniform long-time estimates remain required before a physical asymptotic can be inferred.
