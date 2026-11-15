# Rational row-train residue

Date: 2026-11-15. Status: exact local meromorphic identities, not independently reviewed. No numerical quadrature or dynamical simulation was performed. Exact rational examples helped identify the formula; the statements below have algebraic proofs.

The [rational pole-train note](rational-pole-train.md) evaluates the phase of a consecutive rapidity train. This note computes the residue of the first determinant for a train of arbitrary length, retains the entire second determinant and both source families, and applies the physical spin mark. For a full train $n=s$, the complete counting polynomial is a weighted finite difference of $Q(x)=\prod_k(x-z_k)$, multiplied by $\kappa-1$ and explicit rational factors. Its zero at $\kappa=1$ is generically simple for every $s$, and its first two counting derivatives reduce to explicit polynomials of degree one and two in the train position and source elementary symmetric functions. These are pointwise statements. They do not assert that the source-integrated contribution survives a specified global contour deformation or dominates at long time.

The precise source contour and its fixed-radius prescription are those in [the source-contour note](rational-source-contour.md), and the physical identification is that in [the endpoint note](physical-rational-source.md).

## Train coordinate

Use the first determinant $M_\kappa$ from [the determinant source note](rational-determinant-source.md). Define

\[
Q(x)=\prod_{k=1}^{n}(x-z_k),\qquad
C(x)_k=\frac1{(x-z_k)(x-z_k+1)}.
\tag{1}
\]

Its $j$th row is

\[
M_\kappa(j,:)=A_jC(w_j-1)+\kappa B_jC(w_j).
\tag{2}
\]

Select the first $s$ rows, $2\leq s\leq n$, and use local coordinates

\[
w_1=u,\qquad
w_j=u+j-1+\sum_{a=1}^{j-1}\delta_a,
\qquad 2\leq j\leq s.
\tag{3}
\]

Thus $\delta_a=w_{a+1}-w_a-1$. The Jacobian from $(u,\delta_1,\ldots,\delta_{s-1})$ to $(w_1,\ldots,w_s)$ is one. All other variables are generic: they stay away from source poles, endpoint poles and every other shifted collision. Define

\[
P_{\rm out}(x)=\prod_{j=s+1}^{n}(x-w_j),\qquad
R(x)=\frac{Q(x)}{P_{\rm out}(x)}.
\tag{4}
\]

An empty product is one. The residue below is the coefficient of $\delta_1^{-1}\cdots\delta_{s-1}^{-1}$ in these coordinates. Since the full determinant has at most a simple pole on each of these divisors, it is also their iterated residue in any order.

## Pair cancellation

At a single collision $w_2=u+1+\delta$, the singular pieces of rows one and two are proportional to $C(u)$ and $C(u+\delta)$. They coincide at $\delta=0$. Their exterior product is consequently $O(\delta)$, which cancels the apparent double pole. The other rows are holomorphic there. Therefore $\det M_\kappa$ has at most a simple pole along every generic divisor $w_j-w_i=1$, and similarly along its reversed divisor.

This statement extends across the generic intersection (3). A common local denominator is a product of powers of the independent $\delta_a$; removal of one excess factor along each generic divisor removes it identically. Thus multiplying $\det M_\kappa$ by $\prod_a\delta_a$ gives a holomorphic function at the train, under the genericity condition already imposed.

For reference, a single-pair residue can be written directly. Let the two first rows be the colliding pair, set $R=Q/P_{\rm out}$ with all other rows in the outside polynomial, and evaluate those other rows at $(u,u+1)$. Then

\[
\begin{aligned}
\mathop{\rm Res}_{\delta=0}\det M_\kappa
={}&\kappa R(u)R(u+1)
\det[C(u),C'(u),M_\kappa(3,:),\ldots]\\
&-\frac{R(u-1)R(u)}2
\det[C(u-1),C(u),M_\kappa(3,:),\ldots]\\
&-\frac{\kappa^2R(u+1)R(u+2)}2
\det[C(u),C(u+1),M_\kappa(3,:),\ldots].
\end{aligned}
\tag{5}
\]

All displayed vectors are rows. This formula keeps the first-order zero of the duplicate rows; retaining only the leading singular row on each side would incorrectly give zero.

## Arbitrary train formula

Define scalar coefficients

\[
\begin{aligned}
\alpha_1&=\frac{(-1)^sR(u-1)}{s!},\\
\alpha_j&=\frac{(-1)^{s-j+1}R(u+j-2)}{(j-2)!(s-j+1)!},
&&2\leq j\leq s,\\
\beta_j&=\frac{(-1)^{s-j}R(u+j)}{j!(s-j-1)!},
&&1\leq j<s,\\
\beta_s&=\frac{R(u+s)}{s!}.
\end{aligned}
\tag{6}
\]

Here $\alpha_1$ and $\beta_s$ are the regular endpoint values of $A_1$ and $B_s$. For the interior coefficients, $\alpha_j=\lim\delta_{j-1}A_j$ and $\beta_j=\lim\delta_jB_j$ at the train. Each follows by multiplying the nonvanishing integer differences in the denominator of the corresponding row factor.

Let $\mathcal D_0$ be the determinant whose first $s$ rows are

\[
C(u-1),C(u),\ldots,C(u+s-2),
\]

and let $\mathcal D_s$ have first $s$ rows

\[
C(u),C(u+1),\ldots,C(u+s-1).
\]

For $1\leq k<s$, let $\mathcal D_k$ have first $s$ rows

\[
C(u),\ldots,C(u+k-1),\ C'(u+k-1),\ C(u+k),\ldots,C(u+s-2).
\tag{7}
\]

For all these determinants, append the unchanged outside rows $M_\kappa(s+1,:),\ldots,M_\kappa(n,:)$ evaluated at the exact train. There is only one derivative row in (7), including the cases $k=1$ and $k=s-1$.

The complete train residue is

\[
\boxed{
\mathcal P_s(\kappa;u,z,w_{\rm out})
:=\mathop{\rm Res}_{\delta_1=\cdots=\delta_{s-1}=0}\det M_\kappa
=\sum_{k=0}^{s}\kappa^k
\left(\prod_{j=1}^{k}\beta_j\right)
\left(\prod_{j=k+1}^{s}\alpha_j\right)\mathcal D_k.
}
\tag{8}
\]

The outside rows in $\mathcal D_k$ retain their counting dependence, so the degree of (8) is at most $n$, rather than necessarily $s$.

To prove (8), expand each selected row into its $A$ and $\kappa B$ terms. Only $B_j$ and $A_{j+1}$ can supply the pole in $\delta_j$. A choice $A$ at row $j$ followed by $B$ at row $j+1$ therefore leaves that variable without a pole and gives zero residue. The choices which remain are exactly

\[
B^kA^{s-k},\qquad 0\leq k\leq s.
\tag{9}
\]

At $k=0,s$, each edge pole is used once; direct evaluation gives the corresponding endpoint determinant in (8). At $0<k<s$, edge $k$ is used twice and all other edges once. The two relevant row arguments are $u+k-1$ and $u+k-1+\delta_k$. Their first-order difference supplies $C'(u+k-1)$ and removes the extra pole. A derivative of any scalar factor, outside row, or other selected row is multiplied by the determinant with the two duplicate rows, hence is zero. This gives exactly (7) and proves (8). There are $s+1$ terms, with no uncomputed higher derivative or sum over all $2^s$ row choices.

## Simple counting zero at every full train length

Suppose now $n=s$, so there are no outside rows. The identity $\det M_1=0$ gives $\mathcal P_s(1)=0$. More strongly, this is a generically simple zero for every $s\geq2$.

Set

\[
G_s=\prod_{j=0}^{s-2}(j!)^2,
\qquad
v_s^{\rm tr}=\frac{\prod_{j=0}^{s-1}(z_s-u-j)}{\prod_{k=1}^{s-1}(z_s-z_k)},
\]

\[
D_s=\det_{\substack{0\leq j\leq s-2\\1\leq k\leq s-1}}
\frac1{(u+j-z_k)(u+j-z_k+1)}.
\tag{10}
\]

On the chart $v_s^{\rm tr}\ne0$, the exact first derivative is

\[
\boxed{
\mathcal P_s'(1)
=\frac{(-1)^{s(s-1)/2+1}D_s}{v_s^{\rm tr}}
\frac{\prod_{j=1}^{s-2}Q(u+j)}{G_s}
\left[su+\frac{s(s-1)}2-\sum_{k=1}^{s}z_k\right].
}
\tag{11}
\]

The proof uses the bordered determinant $H_1$ from the source note, for which $\partial_\kappa\det M_\kappa|_1=-H_1/v_s$. Expand $H_1$ along its last, constant column. If row $r$ is omitted, the remaining $s-1$ rows can supply all $s-1$ edge poles only by choosing $B$ on every row left of $r$ and $A$ on every row right of $r$. The resulting row arguments are always $u,u+1,\ldots,u+s-2$, in that order. Consequently

\[
\mathop{\rm Res}H_1
=D_s\sum_{r=1}^{s}(-1)^{r+s}
\prod_{j<r}\beta_j\prod_{j>r}\alpha_j.
\tag{12}
\]

In (12), $R=Q$. The product of the scalar numerators is

\[
Q(u+r-1)\prod_{j=1}^{s-2}Q(u+j),
\]

the factorial denominator is $G_s(r-1)!(s-r)!$, and the product sign before the cofactor sign is $(-1)^{s(s-1)/2}$. Therefore the scalar sum in (12) is

\[
\frac{(-1)^{s(s-1)/2}}{G_s(s-1)!}
\prod_{j=1}^{s-2}Q(u+j)\,\Delta^{s-1}Q(u).
\tag{13}
\]

Here $\Delta f(u)=f(u+1)-f(u)$. Since $Q$ is monic of degree $s$,

\[
\Delta^{s-1}Q(u)
=(s-1)!\left[su+\frac{s(s-1)}2-\sum_kz_k\right].
\tag{14}
\]

Combining (12)–(14) with the bordered identity gives (11). No derivative of $v_s$ is needed: the determinant and the bordered determinant have at most a simple pole on each train divisor.

In fact the remaining determinant can be evaluated, giving the fully factored expression

\[
\boxed{
\mathcal P_s'(1)
=\frac{(s-1)!}{\prod_{j=1}^{s-2}j!}\,
\frac{\Delta(z_1,\ldots,z_s)}{Q(u)Q(u+s-1)}
\left[su+\frac{s(s-1)}2-\sum_{k=1}^{s}z_k\right].
}
\tag{15}
\]

To verify this simplification, put $N=s-1$ and $x_k=u-z_k$. Multiplying the $k$th column of $D_s$ by $\prod_{r=0}^{N}(x_k+r)$ gives the evaluation matrix of the polynomials

\[
p_j(x)=\prod_{\substack{0\leq r\leq N\\r\ne j,j+1}}(x+r),\qquad 0\leq j<N.
\]

At the nodes $x_k=-k$, $0\leq k<N$, the evaluation matrix is triangular, with diagonal $(-1)^j j!(N-j)!$. Dividing its determinant by the Vandermonde of these nodes shows that the determinant of the polynomial coefficient matrix is $\prod_{j=1}^{N}j!$. Therefore

\[
D_s=(-1)^{(s-1)(s-2)/2}
\frac{\left(\prod_{j=1}^{s-1}j!\right)\Delta(z_1,\ldots,z_{s-1})}
{\prod_{r=0}^{s-1}\prod_{k=1}^{s-1}(u+r-z_k)}.
\tag{16}
\]

Substituting (16) and $v_s^{\rm tr}$ into (11) cancels all interior factors $Q(u+j)$ and all signs, proving (15). It also removes the artificial chart denominator. The displayed rational function is generically nonzero, proving simplicity at every finite train length, rather than just at finitely many sample lengths.

The bracket in (15) is the difference between the sum of train row positions and the sum of source positions. It identifies one genuine exceptional zero of the first counting mark; it does not make the second mark vanish automatically on that exceptional hypersurface.

The same polynomial-determinant evaluation gives the two extreme coefficients of (8), still for $n=s$:

\[
[\kappa^0]\mathcal P_s(\kappa)
=\frac{(-1)^s\Delta(z)}{Q(u+s-1)\prod_{j=1}^{s-2}j!},
\qquad
[\kappa^s]\mathcal P_s(\kappa)
=\frac{\Delta(z)}{Q(u)\prod_{j=1}^{s-2}j!}.
\]

Indeed, apply (16) with one extra row to $\mathcal D_0$ and $\mathcal D_s$ in (8), then cancel their consecutive $Q$ factors against the scalar products in (6). These identities are useful endpoint checks on the train polynomial, without presuming a closed form for its middle coefficients.

### Full counting polynomial

In fact, the bordered argument determines every coefficient. Set

\[
F_s=\prod_{j=1}^{s-2}j!,\qquad
K_s=\frac{\Delta(z)}{F_sQ(u)Q(u+s-1)},
\]

\[
B_s(\kappa)=\sum_{j=0}^{s-1}
(-1)^{s-1-j}\binom{s-1}{j}\kappa^j Q(u+j).
\]

Then the full-train residue has the closed form

\[
\boxed{\mathcal P_s(\kappa)=(\kappa-1)K_s B_s(\kappa).}
\tag{17}
\]

To prove (17), repeat the expansion of the bordered determinant with $H_\kappa$ in place of $H_1$. In the cofactor omitting row $r$, the unique admissible pole-covering choice remains $B$ left of $r$ and $A$ right of $r$. Its additional counting weight is precisely $\kappa^{r-1}$. Thus (12) holds with that factor in its summand, while (13) holds with $\Delta^{s-1}Q(u)$ replaced by $B_s(\kappa)$. Combine this with $\det M_\kappa=(1-\kappa)H_\kappa/v_s$ and the evaluated determinant (16). All scalar factors reduce to (17). The bordered determinant has at most a simple pole on each train divisor by the same duplicate-row argument, so its multiplication by $1/v_s$ introduces no derivative terms. This proves the entire counting polynomial, without reconstructing it from the endpoint coefficients and derivatives.

For a fully explicit spin mark, let $e_1=\sum_kz_k$, $e_2=\sum_{i<j}z_iz_j$, and define

\[
L_s=su+\frac{s(s-1)}2-e_1,
\qquad
J_s=\frac{s(s-1)}2\left[\left(u+\frac s2\right)^2+\frac{s-2}{12}\right]
-(s-1)e_1\left(u+\frac s2\right)+e_2.
\]

Then

\[
\boxed{
\mathcal P_s'(1)=(s-1)!K_sL_s,
\qquad
\mathcal P_s''(1)=2(s-1)!K_sJ_s.
}
\tag{18}
\]

Indeed, $B_s(1)=\Delta^{s-1}Q(u)=(s-1)!L_s$, while

\[
B_s'(1)=(s-1)\Delta^{s-2}Q(u+1)=(s-1)!J_s.
\]

The final equality follows by applying the finite difference to $Q(x)=x^s-e_1x^{s-1}+e_2x^{s-2}+\cdots$; all lower powers vanish. Consequently the full counting Hessian is explicit at arbitrary train length, with no unevaluated first-determinant derivative remaining.

## Full marked residue

Keep both source families, with $n=\ell+r$,

\[
z=(a_1,\ldots,a_\ell,1+b_1,\ldots,1+b_r),\qquad q=(a,b).
\]

Define the twist-independent factor from the source-contour factorization,

\[
\mathcal U(w;a,b)
=(-1)^{\ell r}
\frac{\prod_{j,i}(w_j-a_i-1)\prod_{j,k}(w_j-b_k)}
{\prod_{i,i'}(a_i-a_{i'}-1)
\prod_{k,k'}(b_k-b_{k'}-1)
\prod_{i,k}(b_k-a_i)^2}
\det[g(w_j-q_k)].
\tag{19}
\]

Thus the original rational product times its second determinant is $\kappa^r\mathcal U$. Evaluate (19) at the train after taking (8). It is holomorphic in the train displacement variables under the stated genericity conditions, so no derivative of it enters the residue. It is not to be replaced by its bare scalar product or by a sign.

Let

\[
W=\prod_{j=1}^{n}\frac{h(w_j)}{h(z_j)},\qquad
E=\sum_{j=1}^{n}[e(z_j)-e(w_j)],\qquad
p=m-\ell,
\tag{20}
\]

with $e(x)=1/[2x(x-1)]$ and $h(x)=x/(x-1)$. All row positions in (20) are evaluated at the train. Its phase includes the exact fused factors

\[
\prod_{j=0}^{s-1}h(u+j)=\frac{u+s-1}{u-1},\qquad
\sum_{j=0}^{s-1}e(u+j)=\frac{s}{2(u-1)(u+s-1)}.
\tag{21}
\]

Apart from the remaining differentials and the original normalization $1/[2^n(n!)^2]$, the complete generating-function residue is

\[
\mathcal U_{\rm tr}\,e^{itE}W^m\kappa^{p}\mathcal P_s(\kappa).
\tag{22}
\]

For all $s\leq n$, $\mathcal P_s(1)=0$, so the counting Hessian in (22) is exactly

\[
\mathcal U_{\rm tr}\,e^{itE}W^m
\left[\mathcal P_s''(1)+2p\mathcal P_s'(1)\right].
\tag{23}
\]

Applying the physical operation $2\Delta_m$, the complete nonzero-order spin residue becomes

\[
\boxed{
2\mathcal U_{\rm tr}\,e^{itE}W^m
\left\{
(W+W^{-1}-2)
\left[\mathcal P_s''(1)+2(m-\ell)\mathcal P_s'(1)\right]
 +2(W-W^{-1})\mathcal P_s'(1)
\right\}.
}
\tag{24}
\]

The order normalization and remaining contour differentials are still those in (22). Equation (24) makes the counting mark explicit through the finite sum (8). For a full train $n=s$, substitution of (18) gives the particularly simple expression

\[
\boxed{
4(s-1)!\mathcal U_{\rm tr}\,e^{itE}W^m K_s
\left\{(W+W^{-1}-2)[J_s+(m-\ell)L_s]+(W-W^{-1})L_s\right\}.
}
\tag{25}
\]

The first determinant has now been evaluated completely. The full second determinant and both source contours remain in $\mathcal U_{\rm tr}$; [the dressed-train product](rational-train-dressed-determinant.md) evaluates that second determinant and the complete local residue explicitly. Time subtraction replaces $e^{itE}$ by $e^{itE}-1$ without changing this local residue algebra.

For a full train $n=s$, equation (15) shows that the coefficient of $m$ in the bracket of (24) is generically nonzero for every $s$. The factor (19) does not remove this conclusion identically: the translated rational functions $g(w_j-q)$ are linearly independent on a full consecutive train, as follows by removing the unique endpoint pole successively. Their source evaluation determinant is generically nonzero on either source polydisk. Consequently there is no universal cutoff in train length imposed by the pointwise spin source. This argument does not prove nonvanishing at every particular fixed value of $m$: at a fixed value, the terms containing $\mathcal P_s''(1)$ and $\mathcal P_s'(1)$ can still cancel.

## Scope

Equations (8), (17) and (25) are local residue formulas. They supply a finite formula for every train length, evaluate the complete first-determinant polynomial for a full train, and rule out a universal pointwise train cutoff from the spin mark. They do not prove that a desired contour deformation crosses each of these train divisors or that its total residue is a sum of disjoint pure trains. Mixed row-source collisions and intersecting cluster patterns still require their own prescriptions. The two-row source integration is treated separately in [the pair-train source note](rational-pair-train-source.md). At arbitrary length, [the first static source coefficient](rational-train-first-source-coefficient.md) and [its fused contour integral](rational-train-fused-residue.md) now prove integrated survival at separation $s-1$; general dynamic integration remains open.

No positive measure, independent-edge model or stochastic interpretation is used. In particular, (25) is not a thermodynamic string density. A collective asymptotic must still sum these complex weights with the remaining contour pieces, control the unbounded train length and integration order, and retain the source differences. The compatibility of (21) with a slow length-$s$ dispersion remains kinematic until that global resummation is established.
