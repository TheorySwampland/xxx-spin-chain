# Antisymmetric cut current

Date: 2026-10-29. Status: analytic low-weight full-current obstruction, not independently reviewed. Finite rational tensor contractions were simplified symbolically; no numerical sampling or dynamics was used.

The antisymmetric one-cut auxiliary gauge permitted by [the parity analysis](internal-gauge-parity.md) can overlap the midpoint current, but it still cannot make that current small. On an explicit family of weight-four output words, every scalar Casimir choice $A=f(J^2)$ acts through the single parameter $f(6)-f(2)$. Its leading coefficient has a different dependence on the two long gaps from the midpoint current. The resulting optimized lower bound is

\[
\boxed{
\liminf_{a\to\infty}\inf_{\beta\in\mathbb R}
\|j_{\rm mid,-}-\beta\delta B\|_0^2
\geq\frac{1679}{14211072}>0,
}
\tag{1a}
\]

with $B$ normalized by $f(6)-f(2)=1$. The bound covers this entire family, including auxiliary-spin-dependent real coefficients.

The argument concerns the full microscopic current. It neither replaces it by its conserved projection nor excludes more general auxiliary insertions.

## Family and output sector

Let $b_{A;r,j}$ be the cut coefficient in [the internal-current construction](internal-current-gauge.md), and define

\[
B_A=\sum_{r\geq2}\sum_{j=1}^{r-1}(2j-r)b_{A;r,j}.
\tag{1}
\]

Take its Hermitian odd-rapidity component. It is reflection even and has odd Pauli weight. Its two- and three-spin sectors vanish. The first sector that can change a weight-four current is its five-spin component.

Write $f_1=f(2)$ and $f_2=f(6)$. A five-spin word contains only three internal vector insertions. Every nonconstant auxiliary path contributing to (1) visits spin two exactly once before returning to spin one. Thus the entire five-spin component is proportional to $f_2-f_1$. Set that difference to one and denote the resulting relevant gauge by $B$. Values of $f$ on spin three and higher do not enter any weight-four coefficient of $\delta B_A$.

Use

\[
\nu=\frac1{2a^2},\qquad r_1=1-\nu,\qquad r_2=1-3\nu,
\]

\[
b=\frac23a\left(a^2-\frac14\right)\nu^2,
\qquad c=\frac1{2a},\qquad d=bc,
\qquad k=-\frac65(a^2-1)\nu^2.
\tag{2}
\]

The selected output words are

\[
w_{R,S}=\sigma_0^x\sigma_1^y\sigma_R^x\sigma_S^y,
\qquad R\geq4,\qquad S-R\geq3.
\tag{3}
\]

Their two long-gap variables are $x=\nu R$ and $y=\nu(S-R)$.

## Spin-two tensor reduction

Let $E^\alpha_{ij}=\epsilon_{i\alpha j}$ and let

\[
P_{i\alpha,\beta j}
=\frac12(\delta_{i\beta}\delta_{\alpha j}
+\delta_{ij}\delta_{\alpha\beta})
-\frac13\delta_{i\alpha}\delta_{\beta j}
\tag{4}
\]

be the symmetric traceless projector. In the spin-one Cartesian basis, the diagonal vector tensor is $cE^\alpha$. The product of the spin-one-to-two and spin-two-to-one blocks is

\[
(P_1\mathbb X^\alpha P_2\mathbb X^\beta P_1)_{ij}
=kP_{i\alpha,\beta j}.
\tag{5}
\]

The normalization of $k$ follows without a large-spin approximation. Since $D=S_1-S_2$ obeys $D^2=4s(s+1)-J^2$, its spin-one-to-two contraction is

\[
\sum_\alpha P_1D^\alpha P_2D^\alpha P_1
=\frac83(a^2-1)P_1.
\]

The spin-one-to-zero contribution subtracted here is $4s(s+1)P_1/3$. Since $\sum_\alpha P_{i\alpha,\alpha j}=5\delta_{ij}/3$, the unsummed product has coefficient $8(a^2-1)/5$. The two vector-block factors in the right-vacuum convention multiply to $-3\nu^2/4$, giving (5).

There are three paths for a five-spin coefficient with endpoint labels $i,j$ and internal labels $\alpha,\beta,\gamma$. Their invariant tensors are

\[
F_{12}=\sum_\ell P_{i\alpha,\beta\ell}\epsilon_{\ell\gamma j},
\]

\[
F_{13}=\sum_\ell\left[
\epsilon_{\ell\beta\gamma}P_{i\alpha,\ell j}
+\epsilon_{\ell\beta j}P_{i\alpha,\gamma\ell}
\right],
\]

\[
F_{23}=\sum_\ell\epsilon_{i\alpha\ell}P_{\ell\beta,\gamma j}.
\tag{6}
\]

The indices indicate the first and last internal positions bounding the spin-two interval. The middle expression includes the diagonal spin-two vector action. Each path carries the common factor $bkc$.

For physical positions $p_0<p_1<p_2<p_3<p_4$, let $L=p_4-p_0$. For $(u,v)=(1,2),(1,3),(2,3)$, set $m=1,2,1$, respectively, and define

\[
\mathcal W_{uv}(p)
=(p_v-p_u)(p_u+p_v-p_0-p_4)
r_1^{L-(p_v-p_u)+m-4}
r_2^{p_v-p_u-m}.
\tag{7}
\]

The polynomial factor is the exact antisymmetric cut sum while the path is in spin two. The powers count the identity tensors in spin one and spin two. Thus the five-spin coefficient of $B$ is exactly

\[
bkc\left(\mathcal W_{12}F_{12}
+\mathcal W_{13}F_{13}
+\mathcal W_{23}F_{23}\right).
\tag{8}
\]

## Exact removal coefficient

Only six five-spin predecessor supports can produce (3). A left-site removal on an occupied bond contributes $+i\epsilon_{\alpha\beta\gamma}/2$ to $[H,\cdot]$; a right-site removal contributes the negative of this. Contracting (6) with that tensor and the fixed output labels gives the following rational table.

| Predecessor position $p$ | Removal sign $\varepsilon_p$ | $F_{12}$ contraction | $F_{13}$ contraction | $F_{23}$ contraction |
| --- | ---: | ---: | ---: | ---: |
| $(-1,0,1,R,S)$ | $+1$ | $0$ | $0$ | $1$ |
| $(0,1,2,R,S)$ | $-1$ | $5/6$ | $3/2$ | $-1/2$ |
| $(0,1,R-1,R,S)$ | $+1$ | $-1/2$ | $3/2$ | $5/6$ |
| $(0,1,R,R+1,S)$ | $-1$ | $-1/2$ | $3/2$ | $5/6$ |
| $(0,1,R,S-1,S)$ | $+1$ | $1$ | $0$ | $0$ |
| $(0,1,R,S,S+1)$ | $-1$ | $1$ | $0$ | $0$ |

If $C_{p,uv}$ denotes the corresponding entry, the full coefficient of $\delta B=i[H,B]$ at (3) is therefore

\[
\boxed{
(\delta B)_{R,S}
=-\frac{bkc}{2}
\sum_p\varepsilon_p
\sum_{uv}C_{p,uv}\mathcal W_{uv}(p).
}
\tag{9}
\]

There is no omitted higher-weight contribution: a nearest-neighbor commutator changes Pauli weight by one, and the three-spin sector of $B$ vanishes. Formula (9) thus gives an exact microscopic coefficient, not a truncation of the current in this output sector.

## Long-gap limit

The exact expression in (9) can be expanded uniformly on a fixed compact set of $x=\nu R>0$ and $y=\nu(S-R)>0$. Each of the six signed rows has a potential term of order $\nu^{-2}$; before multiplication by its removal sign, that term is the same in every row:

\[
-xy\,e^{-3x-y}\nu^{-2}.
\]

The three positive and three negative signs cancel it. The next term in the signed sum is

\[
\sum_p\varepsilon_p\sum_{uv}C_{p,uv}\mathcal W_{uv}(p)
=\frac{x+y}{6\nu}
\left(9e^{-3x-y}+5e^{-x-y}\right)+O(1).
\tag{10}
\]

One direct way to reproduce this expansion is to write a path interval as $\Delta=\Delta_0/\nu+\Delta_1$ and its full span as $L=L_0/\nu+L_1$. The first correction to the exponential part in (7) is

\[
r_1^{L-\Delta+m-4}r_2^{\Delta-m}
=e^{-L_0-2\Delta_0}
\left[1+\nu\left(4+2m-L_1-2\Delta_1-\frac{L_0}{2}-4\Delta_0\right)+O(\nu^2)\right].
\tag{11}
\]

Substitution of the six position lists and the rational table gives (10). Since $bkc=dk=-\nu^2/10+O(\nu^3)$,

\[
\boxed{
\frac{(\delta B)_{R,S}}\nu
\longrightarrow
h(x,y):=\frac{x+y}{120}e^{-x-y}\left(5+9e^{-2x}\right).
}
\tag{12}
\]

For the midpoint current of the odd charge, its left-creation term gives the leading coefficient on (3). Its endpoint-removal term is $O(\nu^2)$. Using the exact three-spin density coefficient,

\[
\boxed{
\frac{(j_{\rm mid,-})_{R,S}}\nu
\longrightarrow
g(x,y):=\frac1{24}e^{-x-y}.
}
\tag{13}
\]

Thus the ratio of the two limits is

\[
\boxed{\frac{h(x,y)}{g(x,y)}
=(x+y)\left(1+\frac95e^{-2x}\right).}
\tag{14}
\]

It varies with both long gaps. No constant multiple of this cut correction cancels the midpoint coefficient uniformly.

## Positive optimized residual

On the compact square $\Omega=[1,2]^2$, set

\[
G_{00}=\int_\Omega g^2,
\qquad G_{01}=\int_\Omega gh,
\qquad G_{11}=\int_\Omega h^2,
\]

\[
\boxed{\kappa_\Omega=G_{00}-\frac{G_{01}^2}{G_{11}}>0.}
\tag{15}
\]

Strict positivity follows because $h/g$ in (14) is nonconstant on a set of positive area. The selected Pauli words are orthogonal, and their discrete two-gap Gram matrix converges to the matrix in (15). Consequently

\[
\boxed{
\liminf_{a\to\infty}\inf_{\beta\in\mathbb R}
\|j_{\rm mid,-}-\beta\delta B\|_0^2
\geq\kappa_\Omega>0.
}
\tag{16}
\]

The compact region can be exhausted without assuming uniform asymptotics at zero or infinite gap. Replace $\Omega$ by $[L^{-1},L]^2$, apply the same Gram bound for every fixed $L$, and then let $L\to\infty$. The limiting integrals over the positive quadrant are

\[
I_{00}=\frac1{2304},\qquad
I_{01}=\frac{67}{92160},\qquad
I_{11}=\frac{257}{153600}.
\tag{17}
\]

For example, the last integral reduces to the elementary identity
$\int_0^\infty\!\int_0^\infty(x+y)^2e^{-ax-2y}dx\,dy=a^{-3}+(2a^2)^{-1}+(4a)^{-1}$ at $a=2,4,6$. The quadratic form on this selected sector has optimizer and residual

\[
\beta_*^{\rm sector}=\frac{I_{01}}{I_{11}}=\frac{335}{771},
\qquad
\boxed{I_{00}-\frac{I_{01}^2}{I_{11}}
=\frac{1679}{14211072}.}
\tag{18}
\]

The optimizer is for the selected sector, not for the unknown full current Gram. The compact Gram minima converge to (18), proving (1a). Since the finite-$a$ quadratic form was minimized before taking each compact limit, this argument is uniform over a spin-dependent coefficient $\beta$; it does not assume convergence of those coefficients.

A finite linear combination of antisymmetric scalar one-cut gauges has exactly the same selected coefficient with
$\beta=\sum_\alpha c_\alpha[f_\alpha(6)-f_\alpha(2)]$. Therefore (16) rules out the desired $O(C_a/a^2)$ full-current estimate throughout this entire cut-weight family, even though its symmetry permits a nonzero improvement of the norm.

Adding the uniform-cut family cannot remove the residual: its current correction is combined-reflection-and-time-reversal odd and is orthogonal to both the midpoint current and the antisymmetric-cut correction, by the parity note.

The next viable class needs additional dependence on the internal path or physical cut coordinate. A second independent long-gap response is necessary already in the explicit weight-four sector (3); controlling the rest of the current and its spatial locality would remain a separate requirement.
