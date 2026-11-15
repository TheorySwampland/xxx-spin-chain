# Complete train positive-anchor resummation

Date: 2026-11-15. Status: exact history-family identification and fixed-terminal-length resummation, not independently reviewed. No numerical calculation was performed. The later [negative resummation and length telescope](rational-complete-train-negative-resummation.md), using [the compact source norm](rational-compact-train-length-bound.md), now sums the full one-train family with free and negative stopping terms grouped at each terminal length. Every other train partition and the collective large-time asymptotic remain separate.

Consecutive positive anchors on one complete train have an actual convergent resummation once the [complete-train contour transport](rational-anchor-contour-transport.md) is used after each removal. The row and source multiplicities give exactly the proposed factorial coefficient. For terminal length $L\geq3$ the free contour is the centered line; for $L=2$ it is the prescribed left detour around the source band. The infinite sum at each fixed $L$ is a generalized hypergeometric multiplier of the ordinary complete-train density, with an explicit uniform truncation bound. The finite-order statement keeps all negative-anchor termination branches.

## Ordinary complete-train normalization

Let $\mathcal J_{K;\ell,r}(v;q)$ be the ordinary complete-train density with $K=\ell+r$ physical rows, top $v$, and common sources $q=(a,b)$. It includes both determinants, the full generating source and phases, and the normalization

\[
\frac1{2^K(K!)^2}.
\]

It does not include the source-sector binomial coefficient or the multiplicity of ordered row labels. Write

\[
P_q(x)=\prod_{j=1}^{K}(x-q_j),\qquad
R_{K,d}(v;q)=\frac{P_q(v)P_q(v+1)}{P_q(v+d)P_q(v+d+1)},
\qquad R_{K,0}=1.
\tag{1}
\]

The $k=1$ term of [the exact train partition sum](rational-train-partition-sum.md) has $K!$ ordered-row assignments. Its root operation $V_0-\sum_j A_j^-$ equals the compact top circle $C_0$ by the one-variable chamber identity. Thus the complete-train component at original order $n\geq2$ is exactly

\[
\boxed{
Q_n^{[1]}
=n!\sum_{\ell+R=n}\binom nR
\oint_{a,b}\oint_{C_0}
\mathcal J_{n;\ell,R}(v;q)\frac{dv}{2\pi i}.
}
\tag{2}
\]

The source differentials are understood in $\oint_{a,b}$. Equation (2) recombines the free and old-anchor choices for this one complete train; it does not add another copy of either choice.

## Exact terminating history

Choose the following fixed recursive contour procedure for (2). At a node with current length $K\geq2$ and $d\geq0$ preceding positive removals, its complete density is a scalar times $R_{K,d}\mathcal J_K$ on $C_0$.

For $K\geq3$, move the top circle to the upward centered line

\[
\Gamma_K=\{K/2+iy:y\in\mathbb R\}.
\tag{3}
\]

Retain every crossed pole with the contour-difference sign minus. A free branch terminates on $\Gamma_K$. A negative-anchor branch terminates on its retained positive local loop. A positive branch at a remaining shifted source $v=b_j+1$ removes that source and the top row; transport its inherited top circle back to $C_0$ using the complete-train transport theorem, and repeat.

At $K=2$, use the [left pair detour](rational-pair-boundary-chamber.md), denoted $\Gamma_2=V_{2,L}(\delta)$, with $0<\delta<1/8$ and $|q_j|<\delta/8$. Retain negative-anchor branches and terminate the free branch on $\Gamma_2$. The whole positive band near $1$ stays to the right, so this algorithm takes no further positive removal at length two. In particular, the endpoint is never replaced by an unindented line through the source band.

Here is the complete pole check needed for this procedure. At $d=0$, the source poles are among

\[
v=a_i,\ a_i-1,\ a_i+K-1;
\qquad v=b_j-1,\ b_j+1,\ b_j+K.
\tag{4}
\]

For $d\geq1$, the endpoint cancellation in the transport theorem leaves only

\[
v=a_i,\ a_i+K-1,\ b_j+1,\ b_j+K,
\qquad v=q_j-d,\ q_j-d-1.
\tag{5}
\]

A displayed pole may cancel, in which case its loop contributes zero. For $K\geq3$, the only crossed positive band is $b_j+1$. The negative stopping loops are $q_j-1$ at $d=0$, and $q_j-d,q_j-d-1$ at $d\geq1$. The $a_i$ group stays inside both $C_0$ and the closing half-plane. The endpoint bands $a_i+K-1,b_j+K$ stay to the right. The essential points $0,K$ retain their prescribed sides. For $K=2$, the detour additionally keeps $a_i+1,b_j+1$ to the right.

For fixed $K,d$, the multiplier $R_{K,d}$ tends to one at infinity, so the complete-train one-center decay justifies the closing arcs. The transport theorem applies after every positive deletion: there are no spectator trains or extra factors depending on deleted sources. Each positive step decreases $K$ by one and removes one remaining shifted source. Therefore the tree terminates after at most $n-2$ positive steps.

This specifies the history family without a first-anchor selector or a marked-occurrence convention. A terminal free branch with $h$ positive steps is a unique chronological sequence of $h$ distinct shifted-source choices followed by free termination at $L=n-h$. Every negative branch is a separate terminal branch of the same exact tree. No branch continues after either kind of termination.

## Local chain weight

The [complete-chain residue formula](rational-anchor-chain.md) can equivalently be applied one step at a time as

\[
\boxed{
\operatorname*{Res}_{v=b+1}
\big[R_{K,d}(v;q)\mathcal J_K(v;q)\big]
=-\frac{K+1}{4K(d+1)(d+2)}
R_{K-1,d+1}(v';q')\mathcal J_{K-1}(v';q'),
\qquad v'=b.
}
\tag{6}
\]

For clarity, this is an identity for the complete scalar train formula, not an instruction to reuse a bare second-kernel cofactor after modification. To derive it, the removed source contributes $2/[(d+1)(d+2)]$ to $R_{K,d}$ at $v=b+1$. Multiply this by the ordinary complete-train anchor factor $-(K+1)/(8K)$, and telescope the remaining source factors with the one-anchor insertion. This gives (6), including at $d=0$.

Starting from $n=L+h$ and iterating (6) gives the positive local-residue scalar

\[
\frac{(-1)^h(n+1)}{4^h(L+1)h!(h+1)!}
\tag{7}
\]

times $R_{L,h}\mathcal J_L$. Each of the $h$ positive contour crossings supplies another minus sign. Consequently the actual terminal-free branch has the positive scalar obtained by removing $(-1)^h$ from (7). The transport steps add no residue contribution after the specified source integrations.

## Actual row and source multiplicity

Fix a terminal sector $\ell+r=L$. Its parent sector has $\ell$ unshifted and $r+h$ shifted sources. There are exactly

\[
\frac{(r+h)!}{r!}
\tag{8}
\]

ordered choices of the $h$ removed shifted sources. There is no division by $h!$: two different chronological orders are distinct branches of the specified recursive contour expansion.

Every choice gives the same terminal integral after transport and source relabelling. This equality is special to the complete train. Its scalar formula depends only on the surviving sources, the final top, and $h$; no reference to a deleted source remains. The surviving source circles can be put on common prescribed family cycles. Indeed, the complete-train source ratio has no same-family collision pole in the small source disk, its same-family denominators are $1-(q_i-q_j)^2$, and all mixed poles remain between the separated unshifted and shifted bands. On $\Gamma_L$ the row-source denominators stay separated from those bands; the pair detour has the same property. Compact source deformation and fixed-order absolute integrability justify these identifications. No general multitrain source-rank equivalence is used.

The initial row count and source-sector multiplicity are $n!\binom n{r+h}$, while the ordinary terminal complete-train count is $L!\binom Lr$. Their exact ratio, including (8), is

\[
\boxed{
\frac{n!\binom n{r+h}\,(r+h)!/r!}
{L!\binom Lr}
=\left(\frac{n!}{L!}\right)^2.
}
\tag{9}
\]

Combining (7), the crossing signs, and (9) gives the actual multiplier relative to the ordinary final complete-train component:

\[
\boxed{
a_{L,h}R_{L,h}(v;q),\qquad
a_{L,h}
=\frac{(L+h)!(L+h+1)!}
{4^h h!(h+1)!L!(L+1)!}.
}
\tag{10}
\]

The $h=0$ term is one. No extra train factorial, history interleaving factor, or anchor-order division remains.

Define the fully counted terminal-free contribution by

\[
\boxed{
\mathscr F_{L,h}
=L!\sum_{\ell+r=L}\binom Lr
\oint_{a,b}\int_{\Gamma_L}
a_{L,h}R_{L,h}(v;q)\mathcal J_{L;\ell,r}(v;q)
\frac{dv}{2\pi i}.
}
\tag{11}
\]

Let $\mathscr N_n$ be the sum of the negative-anchor termination branches of the exact tree above, with their original signs, source cycles, and local densities. Then the finite-order identity is

\[
\boxed{
Q_n^{[1]}=\sum_{L=2}^{n}\mathscr F_{L,n-L}+\mathscr N_n,
\qquad n\geq2.
}
\tag{12}
\]

The negative branches at depth $d\geq1$ include both families in (5), not only the original $q-1$ family. Their possible subsequent cancellation is not assumed. The one-row component and every partition with more than one train remain outside (12).

## Fixed-length hypergeometric sum

For a fixed terminal length $L\geq2$, put

\[
\mathscr H_L(v;q)=\sum_{h=0}^{\infty}a_{L,h}R_{L,h}(v;q).
\tag{13}
\]

There are exactly $L$ surviving common sources. With $x_j=v-q_j$ and the rising factorial $(x)_h$, elementary cancellation gives

\[
R_{L,h}=\prod_{j=1}^{L}\frac{(x_j)_h}{(x_j+2)_h},
\qquad
a_{L,h}=\frac{(L+1)_h(L+2)_h}{(2)_h h!}\,4^{-h}.
\]

Thus the exact scalar resummation is

\[
\boxed{
\mathscr H_L(v;q)
={}_{L+2}F_{L+1}\!\left(
\begin{matrix}L+1,L+2,v-q_1,\ldots,v-q_L\\
2,v+2-q_1,\ldots,v+2-q_L
\end{matrix};\frac14\right).
}
\tag{14}
\]

This notation denotes the explicitly convergent series (13); no analytic-continuation prescription is needed on the contours used here.

Assume $|q_j|\leq\epsilon<1/4$. On $\Gamma_L$ for $L\geq3$, $\operatorname{Re}(v-q_j)>0$. The same inequality holds on the whole pair detour when $\epsilon<\delta/8$ and $\delta<1/8$, since $\operatorname{Re}v\geq1-\delta$. Therefore

\[
\left|\frac{(v-q_j)(v+1-q_j)}
{(v+h-q_j)(v+h+1-q_j)}\right|\leq1,
\qquad h\geq0,
\tag{15}
\]

uniformly along the entire terminal contour and over the allowed sources. This follows from $|x+h|\geq|x|$ for $\operatorname{Re}x>0$ and real $h\geq0$. Consequently

\[
|\mathscr H_L(v;q)|\leq M_L:=\sum_{h=0}^{\infty}a_{L,h}<\infty.
\tag{16}
\]

For an explicit truncation bound, define

\[
\rho_{L,H}=\frac{(H+L+2)(H+L+3)}{4(H+2)(H+3)}.
\]

The successive majorant ratio is

\[
\frac{a_{L,h+1}}{a_{L,h}}
=\frac14\left(1+\frac L{h+1}\right)
\left(1+\frac L{h+2}\right),
\tag{17}
\]

which decreases to $1/4$. If $H\geq L-2$, then $\rho_{L,H}<1$ and the geometric majorant gives

\[
\boxed{
\sup_{v\in\Gamma_L,\,q}
\left|\mathscr H_L(v;q)-\sum_{h=0}^{H}a_{L,h}R_{L,h}(v;q)\right|
\leq\frac{a_{L,H+1}}{1-\rho_{L,H}}.
}
\tag{18}
\]

For $H\geq2L-2$, one may use the simpler upper bound $(16/7)a_{L,H+1}$. These are fixed-$L$ bounds uniform in the free top and the prescribed compact source bands.

## Integrated meaning and finite window

The ordinary complete-train density is absolutely integrable on the terminal root and compact source cycles at fixed $L$. Define its finite absolute norm, with the actual row/sector multiplicity, by

\[
\mathcal C_L
=L!\sum_{\ell+r=L}\binom Lr
\int_{\text{source cycles}}\int_{\Gamma_L}
|\mathcal J_{L;\ell,r}(v;q)|\,
\left|\frac{dv\,d^\ell a\,d^r b}{(2\pi i)^{L+1}}\right|.
\tag{19}
\]

Equations (15)–(18) justify summation inside these integrals and give

\[
\sum_{h=0}^{\infty}|\mathscr F_{L,h}|\leq M_L\mathcal C_L,
\qquad
\left|\sum_{h>H}\mathscr F_{L,h}\right|
\leq\mathcal C_L\frac{a_{L,H+1}}{1-\rho_{L,H}}
\quad(H\geq L-2).
\tag{20}
\]

The summed integral is exactly (11) with $a_{L,h}R_{L,h}$ replaced by $\mathscr H_L$. Since every multiplier is independent of counting field, separation and time, the same reasoning applies after the complete counting Hessian, spatial difference and time subtraction, using the corresponding absolute norm in (19).

In an original finite-order window $n\leq N$, the exact terminal-$L$ multiplier is the truncation of (13) at $H=N-L$. Replacing it by (14) has the explicit error (20) whenever its stated lower bound on $H$ holds. This replacement does not remove $\mathscr N_n$ or any other partition term from the finite physical-window identity.

At infinite original order, a fixed-$L$ subfamily can be extracted from the original order-grouped source because its own series is absolutely convergent by (20). The subsequent [length estimate](rational-anchor-resummation-length-bound.md) gives the sharp majorant $M_L\sim2\sqrt{2/\pi}\,4^L L^{-3/2}$. This estimate alone does not justify a length sum. The later [compact length theorem](rational-compact-train-length-bound.md) controls the actual compact source norm, and [the negative-stop telescope](rational-complete-train-negative-resummation.md) uses it to prove convergence over $L$ when free and negative stopping terms are grouped together. It does not assert separate absolute length sums for those two terminal families. Multitrain interactions and the collective long-time asymptotic remain unresolved.
