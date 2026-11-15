# Compact complete-train length bound

Date: 2026-11-15. Status: analytic terminal-length majorant and absolute compact resummation, not independently reviewed. No numerical calculation was performed. The proof uses the explicit ordinary complete-train endpoint formula, retains both source families and the complete counting field, and does not evaluate the long-time profile.

The compact complete-train source, with its actual row and sector multiplicity, has a Gaussian terminal-length bound. The same is true after multiplication by the full consecutive-positive-anchor sum. Thus both the terminal length and positive-chain depth can be summed absolutely on the compact top contour. This is a statement about compact source integrals; it supplies the compact side of a separate contour identity involving free and negative-anchor termination, without discarding either terminal family.

## Counted compact integral

For $L\geq2$, let $\mathcal J_{L;\ell,r}$ be the normalized complete-train generating density used in [the positive-anchor resummation](rational-complete-train-anchor-resummation.md), with $\ell+r=L$. It includes $1/[2^L(L!)^2]$, both determinants after their train residue, and every physical phase and counting factor. Its physical top is $v$ and bottom is $u=v-L+1$.

Fix

\[
|v|=c=\frac18,
\qquad |a_i|=\epsilon,
\qquad |b_k|=\frac\epsilon2,
\qquad 0<\epsilon<\frac1{32},
\qquad |\kappa-1|\leq\frac12.
\tag{1}
\]

Write $C_0$ for the top circle. For a multiplier $f_L(v;q)$, define the actual counted compact integral

\[
\boxed{
\mathcal C_L[f_L]
=L!\sum_{\ell+r=L}\binom Lr
\oint_q\oint_{C_0}
f_L(v;q)\mathcal J_{L;\ell,r}(v;q)
\frac{dv}{2\pi i}.
}
\tag{2}
\]

The source differentials are included in $\oint_q$. Define its corresponding absolute norm

\[
\mathcal B_L[f_L]
=L!\sum_{\ell+r=L}\binom Lr
\int_{q,C_0}|f_L\mathcal J_{L;\ell,r}|
\frac{|dv|\,|d^\ell a|\,|d^r b|}{(2\pi)^{L+1}}.
\tag{3}
\]

In particular, $|\mathcal C_L[f_L]|\leq\mathcal B_L[f_L]$. The norm (3) is on the compact top circle; it is distinct from the free-line norm denoted $\mathcal C_L$ in the fixed-terminal-length resummation note.

## Explicit endpoint estimate

Put

\[
A(x)=\prod_i(x-a_i),\quad B(x)=\prod_k(x-b_k),\quad
Q(x)=A(x)B(x-1),\quad z=(a,1+b),\quad q=(a,b),
\]

\[
\mathcal D(a,b)=
\prod_{i,i'}(a_i-a_{i'}-1)
\prod_{k,k'}(b_k-b_{k'}-1)
\prod_{i,k}(b_k-a_i)^2,
\qquad
\mathscr S_{\ell,r}=\frac{\Delta(q)\Delta(z)}{\mathcal D(a,b)}.
\tag{4}
\]

The exact [complete-train endpoint formula](rational-anchor-contour-transport.md) is

\[
\mathcal J_{L;\ell,r}
=C_{L,\ell,r}\kappa^{m-\ell}(\kappa-1)
\frac{\mathscr S_{\ell,r}\mathcal P_L(\kappa;u,z)}
{A(u)A(v)^2A(v+1)B(u-1)^2B(v-1)B(v+1)}
W^m e^{itE},
\tag{5}
\]

where

\[
\mathcal P_L(\kappa;u,z)
=\sum_{s=0}^{L-1}(-1)^{L-1-s}
\binom{L-1}s\kappa^sQ(u+s),
\quad
|C_{L,\ell,r}|=\frac{(L+1)(L-1)!}{4^L},
\tag{6}
\]

\[
W=\frac v{v-L}\prod_kh(z_k)^{-1},
\qquad E=\sum_ke(z_k)-\frac{L}{2(v-L)v},
\quad h(x)=\frac x{x-1},\quad e(x)=\frac1{2x(x-1)}.
\tag{7}
\]

The notation $\mathcal P_L$ in this note is the finite counting polynomial in (6), not the anchor-fugacity polynomial of the marked-family construction.

Every endpoint denominator in (5) is separated on (1). More precisely,

\[
|u-a_i|\geq L-1-c-\epsilon\geq\frac L3,
\qquad |u-1-b_k|\geq L-c-\epsilon\geq\frac L2.
\tag{8}
\]

The remaining factors have lower bounds $|v-a_i|\geq3/32$ and $|v\pm1-q_k|\geq27/32$. Consequently

\[
|A(u)A(v)^2A(v+1)B(u-1)^2B(v-1)B(v+1)|
\geq C^{-L}L^{\ell+2r}.
\tag{9}
\]

For every $0\leq s<L$, all factors in $Q(u+s)$ have modulus at most $2L$. The binomial sum therefore gives

\[
|\mathcal P_L|
\leq(1+|\kappa|)^{L-1}(2L)^L
\leq(CL)^L.
\tag{10}
\]

Combining (9) and (10), and using $\ell+r=L$, proves

\[
\boxed{
\left|\frac{\mathcal P_L}
{A(u)A(v)^2A(v+1)B(u-1)^2B(v-1)B(v+1)}\right|
\leq C^L L^{-r}.
}
\tag{11}
\]

Thus the counting polynomial's apparent $L^L$ growth is canceled by actual endpoint denominators. No estimate of a general polynomial at $L$ row positions of size $O(L)$ is used.

## Source suppression and phase

The complete source factor in (4) obeys

\[
|\mathscr S_{\ell,r}|
\leq C^{L^2}
\frac{|\Delta(a)|^2|\Delta(b)|^2}
{\prod_{i,k}|b_k-a_i|}
\leq C^{L^2}\epsilon^{D_{\ell,r}-L},
\tag{12}
\]

\[
D_{\ell,r}=\ell^2+r^2-\ell r
=\frac{L^2+3(\ell-r)^2}{4}\geq\frac{L^2}{4}.
\tag{13}
\]

For the first inequality, same-family shifted denominator factors are bounded below independently of $L$, and each mixed factor in $\Delta(z)$ is $1+b_k-a_i$, of bounded modulus. The mixed factor of $\Delta(q)$ cancels one of the two mixed denominators in $\mathcal D$. The source differentials contribute at most $\epsilon^L$, restoring the quadratic exponent in (13). This explicitly retains both source alternants and both source families.

On the compact top circle,

\[
\left|\frac v{v-L}\right|\leq\frac{c}{L-c}<1,
\qquad
\left|\frac{L}{2(v-L)v}\right|\leq C.
\tag{14}
\]

The other $L$ energies in (7) are at most $C/\epsilon$. Hence for integer $m\geq0$ and complex $t$,

\[
|W^me^{itE}|
\leq e^{C|t|L/\epsilon}(C/\epsilon)^{mL}.
\tag{15}
\]

This estimate uses the fused physical phase exactly; the row phase does not acquire a factor growing with $L$ or $m$. A sharper source-sector bound retains $\epsilon^{-m(\ell-r)}$ and $(C/L)^m$, but (15) suffices here. The explicit counting factor in (5) costs at most $(3/2)^m2^\ell$, times an absolute constant.

Since $|C_{L,\ell,r}|\leq(3/2)L!/4^L$ and $\sum_r\binom Lr=2^L$, equations (5)–(15), with the actual outer $L!$ in (3), prove

\[
\boxed{
\mathcal B_L[1]
\leq
\left(\frac32\right)^m(L!)^2
\left[C_1e^{C_2|t|/\epsilon}(C_1/\epsilon)^m\right]^L
\left(C_0\epsilon^{1/4}\right)^{L^2},
\qquad L\geq2.
}
\tag{16}
\]

All constants before fixing $\epsilon$ are independent of $L,\ell,r,m,t,\kappa$ and $\epsilon$ in (1).

## Positive-chain multiplier on the compact circle

The resummed consecutive-anchor multiplier is

\[
\mathcal A_L(v;q)=\sum_{h\geq0}a_{L,h}R_{L,h}(v;q),
\qquad
R_{L,h}=\prod_{k=1}^L
\frac{(v-q_k)(v+1-q_k)}{(v+h-q_k)(v+h+1-q_k)},
\tag{17}
\]

\[
a_{L,h}
=\frac{(L+h)!(L+h+1)!}{4^h h!(h+1)!L!(L+1)!},
\qquad R_{L,0}=1.
\tag{18}
\]

On the free contour the ratio bound follows from a right-half-plane inequality. On the compact circle a different elementary estimate is needed. Put $a=c+\epsilon<1/2$. For $h\geq1$ and $|q|\leq\epsilon$,

\[
\left|\frac{(v-q)(v+1-q)}{(v+h-q)(v+h+1-q)}\right|
\leq\frac{a(1+a)}{(h-a)(h+1-a)}
\leq1.
\tag{19}
\]

The denominator increases with $h\geq1$, and at $h=1$ its excess over the numerator is $2-4a\geq0$. Therefore $|R_{L,h}|\leq1$ on the full compact product cycle, uniformly in both $L$ and $h$. Every finite truncation of (17) has the same majorant

\[
|\mathcal A_L(v;q)|\leq S_L:=\sum_{h\geq0}a_{L,h}.
\tag{20}
\]

The proved [length majorant](rational-anchor-resummation-length-bound.md) gives

\[
S_L\leq C4^L L^{-3/2}.
\tag{21}
\]

Equations (19)–(21) imply both

\[
\mathcal B_L[\mathcal A_L]\leq S_L\mathcal B_L[1]
\tag{22}
\]

and the stronger absolute depth estimate

\[
\sum_{h\geq0}\mathcal B_L[a_{L,h}R_{L,h}]
\leq S_L\mathcal B_L[1].
\tag{23}
\]

Thus fixed-$L$ compact depth summation requires no new contour deformation. It follows directly from uniform convergence on the actual product of compact cycles.

## Gaussian length bound

Choose a fixed $\epsilon$ in (1) so small that $\theta=C_0\epsilon^{1/4}<1$. Put $\gamma_0=-\log\theta$. For every fixed $\gamma_0>0$ there is $C_{\gamma_0}$ such that

\[
2\log(L!)\leq2L\log L
\leq\frac{\gamma_0}{2}L^2+C_{\gamma_0}L.
\tag{24}
\]

The factor $4^L$ in (21) contributes only another linear term. Consequently (16) and (21)–(24) prove constants $c,C>0$, independent of $L,m,t,\kappa$, such that

\[
\boxed{
\begin{aligned}
|\mathcal C_L[1]|&\leq\mathcal B_L[1],\\
|\mathcal C_L[\mathcal A_L]|&\leq\mathcal B_L[\mathcal A_L]
\leq\sum_{h\geq0}\mathcal B_L[a_{L,h}R_{L,h}],\\
\mathcal B_L[1]+\sum_{h\geq0}\mathcal B_L[a_{L,h}R_{L,h}]
&\leq C\exp\{-cL^2+CL(1+m+|t|)+Cm\}.
\end{aligned}
}
\tag{25}
\]

In particular,

\[
\sum_{L\geq2}\sum_{h\geq0}
\mathcal B_L[a_{L,h}R_{L,h}]<\infty
\tag{26}
\]

locally uniformly in complex time and the counting disk, for each $m\geq0$. Every interchange of terminal-length summation, positive-chain depth summation, and compact source/root integration in (26) is therefore justified. The same majorant holds for every finite depth truncation.

This absolute compact convergence is stronger than convergence of $\sum_L\mathcal C_L[\mathcal A_L]$ alone. It controls the actual depth terms before any cancellation between different depths or source sectors.

## Complete source tail

For $f_L=1$, $f_L=\mathcal A_L$, or the full absolutely summed depth family, Cauchy's formula on a fixed counting circle gives the same type of bound after $\partial_\kappa^2|_1$. Exact time subtraction costs a second copy of the $t=0$ estimate. A centered spatial difference at $m\geq1$ uses the bounds at $m-1,m,m+1$ and preserves their form.

There are therefore constants $A,c,C>0$ such that, for either counted compact family,

\[
\boxed{
\sum_{L>K}\left|
2\Delta_m\left.\partial_\kappa^2
\big[\mathcal C_L[f_L](\kappa;m,t)
-\mathcal C_L[f_L](\kappa;m,0)\big]\right|_{\kappa=1}
\right|
\leq Ce^{-cK^2},
\quad K\geq A(2+m+|t|).
}
\tag{27}
\]

The stronger summed absolute bound over chain depths is valid as well. The multiplier is independent of $\kappa,m,t$, so no derivative of it is omitted. The same assertion without $2\Delta_m$ holds for $m=0$ with cutoff $A(1+m+|t|)$.

The proof of (27) absorbs the positive linear terms in (25) into half its negative quadratic term and then sums a Gaussian tail. Thus on a finite spatial window $m\leq Bt$, a terminal-length cutoff proportional to $1+t$ suffices, even after a bounded-weight sum over $O(t)$ separations.

## Scope

The theorem settles the compact complete-train length summation for both $1$ and the full positive-chain multiplier $\mathcal A_L$, with the actual row/source normalization. It does not equate a compact integral with a free terminal line by itself. Such a move crosses the prescribed negative and positive stopping bands, whose full contour identity and signs must be retained. Nor does a bound for their compact combination automatically bound each separated free or negative family.

Equation (26) supplies an absolute compact endpoint for a length telescope using those exact contour identities. The terminal-length cutoff does not by itself give a Gaussian cutoff in the original order $L+h$, since the chain depth is a different summation index. No dominant train sector or stationary KPZ profile is inferred from this source-tail control.
