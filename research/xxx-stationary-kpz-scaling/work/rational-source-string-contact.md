# Rational source string contact

Date: 2026-11-15. Status: an exact source-contact kernel, a source-specific time grading, and one fully integrated nonvanishing spin coefficient, not independently reviewed. No numerical simulation or quadrature was performed. The stationary KPZ limit remains unresolved.

Same-family source contacts generate actual string phases in the complete rational source. Both determinants remain, with every source column in the string retained. The contact is not an ordinary smaller-order coefficient. At original order two, the sum of the specified unshifted and shifted source-string channels has a nonzero time-subtracted spin coefficient $3t^4/512$ at separation one. Thus a source-phase evolution system cannot simply discard all same-family shifted contacts.

This note evaluates a labelled contact family. It does not supply a global source-contour deformation, a positive source-string measure, or a noncancellation theorem after summing every contour piece.

## Exact string residue

Use the factored complete source of [the convergence note](rational-series-convergence.md), at original order $n=L+K$ and generating separation $M$. Select $s\geq2$ unshifted sources and label them from their top downward:

\[
a_j=v-j+1,\qquad 1\leq j\leq s.
\tag{1}
\]

The remaining unshifted sources are $a'$, and all shifted sources are $b$. Take the iterated residue in the local coordinates

\[
\delta_j=a_{j+1}-a_j+1,\qquad 1\leq j<s,
\tag{2}
\]

with $v=a_1$ held fixed. The coordinate change from $(a_2,\ldots,a_s)$ to $(\delta_1,\ldots,\delta_{s-1})$ has determinant one. At a generic point of this source string, the only singular factors in these coordinates are the $s-1$ adjacent same-family source denominators. Both determinants are regular there.

The internal source denominator gives the scalar

\[
\boxed{
r_s=\operatorname*{Res}_{\delta=0}
\frac1{\prod_{i,j=1}^s(a_i-a_j-1)}
=\frac{(-1)^{1+s(s-1)/2}}
{(s-1)!s!\displaystyle\prod_{j=1}^{s-2}(j!)^2}.
}
\tag{3}
\]

Indeed, the diagonal factors contribute $(-1)^s$, each adjacent pair contributes $2\delta_j+O(\delta^2)$, and a pair at distance $d\geq2$ contributes $1-d^2$. Thus the denominator magnitude after taking residues is

\[
2^{s-1}\prod_{d=2}^{s-1}(d^2-1)^{s-d}
=(s-1)!s!\prod_{j=1}^{s-2}(j!)^2,
\]

and its sign is the one in (3). In particular $r_2=1/2$, $r_3=1/12$, and $r_4=-1/576$. Reversing the residue-coordinate convention changes the corresponding orientation signs; (2) fixes them here.

Write

\[
C_{L-s,K}(a',b)=
\frac{(-1)^{(L-s)K}}
{\prod_{a',\widetilde a'}(a'-\widetilde a'-1)
\prod_{b,\widetilde b}(b-\widetilde b-1)
\prod_{a',b}(a'-b)^2},
\tag{4}
\]

\[
N_{\rm rem}(w;a',b)
=\prod_{r,a'}(w_r-a'-1)\prod_{r,b}(w_r-b),
\]

\[
T_s(w;v)=\prod_{r=1}^n\prod_{j=0}^{s-1}(w_r-v+j-1),
\tag{5}
\]

and retain the complete external source interaction

\[
\boxed{
E_s(v;a',b)=
\prod_{a'}\prod_{j=0}^{s-1}
\frac1{1-(v-j-a')^2}
\prod_b\prod_{j=0}^{s-1}\frac1{(v-j-b)^2}.
}
\tag{6}
\]

Let $z_s$ be the full original source list with the selected unshifted entries set to (1), and let $q_s$ be its translated source list. The complete unnormalized residue, excluding only the original common normalization $1/[2^n(n!)^2]$ and differentials, is

\[
\boxed{
\begin{aligned}
\operatorname*{Res}_{\delta=0}\mathcal I_\kappa
={}&r_s(-1)^{sK}\kappa^{M-L}
C_{L-s,K}(a',b)E_s(v;a',b)T_s(w;v)N_{\rm rem}(w;a',b)\\
&\times\det M_\kappa(w,z_s)\det[g(w_r-q_{s,k})]\\
&\times
\frac{\prod_{r=1}^n b_{M,t}(w_r)}
{B_s(v;M,t)\prod_{a'}b_{M,t}(a')\prod_b b_{M,t}(1+b)},
\end{aligned}
}
\tag{7}
\]

where

\[
\boxed{
B_s(v;M,t)
=\left(\frac v{v-s}\right)^M
\exp\left[-\frac{its}{2v(v-s)}\right].
}
\tag{8}
\]

Equation (8) is the telescoped product $\prod_{j=0}^{s-1}b_{M,t}(v-j)$. The extra sign in (7) is the ratio of the mixed-family signs before and after removing the selected sources from (4). No source column is deleted from either determinant: the first retains the $s$ columns at $v,v-1,\ldots,v-s+1$, and the second retains the corresponding $s$ shifted Cauchy columns. The remaining rows, their mutual interaction and all counting factors remain unchanged. There is no extra source-label or string factorial in (7); any summation over selected labels must be performed separately.

These residues are not identically zero as generating-function integrands, for any finite $s$. At $\kappa=0$, away from denominators, the first determinant is a nonzero row prefactor times the determinant of the functions

\[
\frac1{(w-z_k)(w-z_k-1)}
=\frac1{w-z_k-1}-\frac1{w-z_k}.
\]

On a finite consecutive source block these functions are linearly independent: the residue at an extreme endpoint first kills the extreme coefficient, and induction kills the rest. The same endpoint argument applies to the columns $g(w-q_k)$, whose shifted outer endpoint has a unique pole before the extreme column is removed. Generic spectator source locations are disjoint from those endpoint sets. Both determinants are consequently nonzero for a common generic choice of rows. This proves generic nonvanishing of (7); it does not by itself prove a nonzero integrated spin mark at every $s$.

## Pure-string time grading

For a pure unshifted source string, $n=L=s$ and $K=0$, combine the row numerator with the second determinant as in [the actual source-pole factorization](rational-source-pole-residue.md). Its column at $a_j=v-j+1$ is

\[
K_{r,j}
=\frac{\prod_{i\ne j}(w_r-a_i-1)}
{(w_r-a_j)(w_r-a_j+1)}.
\tag{9}
\]

For $j<s$, the factor from $i=j+1$ cancels $w_r-a_j$; for $j<s-1$, the factor from $i=j+2$ cancels $w_r-a_j+1$ as well. Thus the only possible row-source poles left in (9) lie at the bottom two nodes

\[
w_r=v-s+1,\qquad w_r=v-s.
\tag{10}
\]

They lie outside the original small row disks when $s\geq2$ and $v$ stays near zero. In the first determinant, the only source contact inside those disks is $w_r=v$. At that contact, the row phase cancels only the top source phase:

\[
\frac{b_{M,t}(v)}{B_s(v;M,t)}
=\prod_{j=1}^{s-1}b_{M,t}(v-j)^{-1}.
\tag{11}
\]

The right side is holomorphic near $v=0$, as is the complete rational contact coefficient. The reduced first determinant has only the lower source positions $v-1,\ldots,v-s+1$, and (9) has only (10). Shifted row differences remain outside. Consequently each $w_r=v$ contact integrates to zero in the remaining $v$ source integral, also if other rows have already been contracted.

All $s$ rows may therefore contract inside the $v$ circle. Their two determinants still supply $\Delta(w)^2$. The spatial row phase and differentials give the same origin-degree count as in [the holomorphic-row theorem](rational-holomorphic-row-delay.md): if $R_{s,\kappa}(M,t)$ denotes the complete normalized labelled string residue after its remaining row and source integrals, then

\[
\boxed{
[t^d]R_{s,\kappa}(M,t)=0,
\qquad d<s(M+s),\qquad M\geq0.
}
\tag{12}
\]

The common time parameter is retained in (11); independent row and source times would not give that cancellation. Formula (12) is a necessary grading for this pure source-string family, not a proof that its first allowed coefficient is always nonzero.

## Integrated two-source spin contact

Take $n=s=2$, with top source $v$ and bottom source $v-1$. Put

\[
P=(w_1-v)(w_2-v),\quad
R=(w_1-v+1)(w_2-v+1),\quad
S=(w_1-v+2)(w_2-v+2),
\quad E=(w_1-w_2)^2-1.
\tag{13}
\]

For source columns ordered as $(v-1,v)$, the two entries of the dressed second row are

\[
\frac{w-v-1}{(w-v+1)(w-v+2)},\qquad
\frac1{w-v+1},
\]

so its determinant is $3(w_1-w_2)/(RS)$. Directly evaluating the first determinant gives

\[
\det M_\kappa
=-\frac{2(\kappa-1)(w_1-w_2)(\kappa R-P)}{PRE}.
\tag{14}
\]

Reversing both source-column orders leaves their product unchanged. Using $r_2=1/2$ and the original normalization $1/16$, the exact labelled residue density is

\[
\boxed{
\mathcal J_{\kappa,M,t}(w_1,w_2;v)
=-\frac3{16}\kappa^{M-2}(\kappa-1)
\frac{(w_1-w_2)^2(\kappa R-P)}{PR^2SE}
\frac{b_{M,t}(w_1)b_{M,t}(w_2)}{B_2(v;M,t)}.
}
\tag{15}
\]

This expression retains the full counting polynomial. In particular its zero at $\kappa=1$ is generically simple on this actual source-contact divisor.

By (12), the first possible time degree is $2(M+2)$. At the physical spatial separation $m=1$, the centered stencil uses $M=0,1,2$. Its time-four coefficient therefore comes only from $M=0$. At that degree every negative row power comes from $\exp[it/(2w_r)]$. All source phases and analytic row-phase corrections are evaluated at time zero.

After dividing the unnormalized rational part of (15) by $(w_1-w_2)^2$ and evaluating both rows at zero, the remaining rational quotient is

\[
A_0(v)=
\frac{3(\kappa-1)[\kappa(v-1)^2-v^2]}
{v^2(v-1)^4(v-2)^2},
\qquad
\operatorname*{Res}_{v=0}A_0(v)=\frac94\kappa(\kappa-1).
\tag{16}
\]

The exact two-row moment is

\[
[t^4]\oint\frac{dw_1dw_2}{(2\pi i)^2}
(w_1-w_2)^2e^{it/(2w_1)+it/(2w_2)}
=2\left(\frac i2\right)^4
\det\begin{pmatrix}1&1/2\\1/2&1/6\end{pmatrix}
=-\frac1{96}.
\tag{17}
\]

Restoring $\kappa^{-2}/16$ gives

\[
[t^4]R_{2,\kappa}(0,t)
=-\frac{3(\kappa-1)}{2048\kappa}.
\tag{18}
\]

The corresponding shifted-source string has translated coordinates $(b_1,b_2)=(v,v-1)$ and original positions $(v+1,v)$. Its source phase is

\[
b_{M,t}(v+1)b_{M,t}(v)
=\left(\frac{v+1}{v-1}\right)^M
\exp\left[-\frac{it}{v^2-1}\right],
\tag{19}
\]

which is holomorphic and nonzero near $v=0$. For fixed original outer row contours, every rational $v$ pole lies outside the small $v$ circle. Hence this entire shifted-string source integral is zero at every time, before the row integrations. The mixed source sector has no same-family length-two contact. Thus including both same-family source assignments does not change (18).

For this specified labelled source-contact family, counting differentiation, the spatial difference and exact time subtraction now give the nonzero result

\[
\boxed{
[t^4]\,2\Delta_m\left.
\partial_\kappa^2[R_{2,\kappa}(m,t)-R_{2,\kappa}(m,0)]
\right|_{\kappa=1,\ m=1}
=\frac3{512}.
}
\tag{20}
\]

The scalar extractions in (16)–(18) were also evaluated with exact symbolic rational arithmetic; no approximate integration enters. Equation (20) does not include an unspecified source-contour crossing sign or a sum over alternative labelled source histories. Such factors belong to a concrete global deformation, not to the local residue definition used here.

## Phase-system implication

The string phase is a scaled instance of the elementary source phase:

\[
B_s(v;M,t)^{-1}
=b_{M,t/s}(v/s)^{-1}.
\tag{21}
\]

An elementary two-endpoint Hardy splitting can therefore be applied at every string length after rescaling. What cannot be removed is the string's determinant column block and the actual external interaction (6). At fixed original order, only finitely many source labels can enter such a string. Across all original orders, the local residue algebra contains every finite length, and (20) proves that the first nontrivial new length is not universally null after the complete physical mark.

This supplies a concrete interaction channel for a proposed source jump/evolution system. It does not prove that infinitely many lengths survive the final collective source integral, or that no finite matrix representation can encode them implicitly. A valid closure must reproduce (6)–(8), or prove the relevant integrated cancellation, while retaining the spatial and counting operation.
