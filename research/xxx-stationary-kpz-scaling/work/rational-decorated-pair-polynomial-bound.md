# Rational decorated-pair polynomial bound

Date: 2026-11-15. Status: exact algebraic cancellation and uniform analytic majorant, not independently reviewed. No numerical computation was performed. The result bounds a prescribed compact density with any number of identical decorated pairs; it does not establish a contour transport or a multiple-mark normalization.

The apparent center-coincidence singularity between two decorated pairs is removable already in their fused first determinant. A polynomial representation gives a quantitative bound uniform in the number of pairs, without separating their center radii. Combining it with the full source alternant of the modified second determinant proves Gaussian source suppression for the absolute compact integral. The actual offsite physical rows, both source families, and both determinants are retained.

## Configuration

Let $N=2j+p$, where $j,p\geq0$. Use $j$ physical pairs

\[
(v_\alpha-1,v_\alpha),\qquad 1\leq\alpha\leq j,
\]

and $p$ ordinary singleton rows $w_1,\ldots,w_p$. List each pair consecutively and the singleton rows afterward; write $x=(x_1,\ldots,x_N)$ for this full physical row list. The source list is

\[
z=(a_1,\ldots,a_\ell,1+b_1,\ldots,1+b_r),
\qquad q=(a,b),\qquad \ell+r=N.
\tag{1}
\]

The first determinant is the exact simultaneous internal-pair residue of $M_\kappa$ from [the rational master equation](high-temperature-determinant-route.md). In the second determinant, each pair has the two rows

\[
G_{v_\alpha-1}+\frac12G_{v_\alpha},\qquad
G_{v_\alpha+1}+\frac12G_{v_\alpha},
\qquad G_y=(g(y-q_k))_{k=1}^N,
\quad g(u)=\frac1{u(u^2-1)}.
\tag{2}
\]

Every ordinary singleton has row $G_w$. All scalar dressing factors and phases use the physical list $x$, including the bottom $v_\alpha-1$ of each pair. Formula (2) changes only the second determinant.

Fix

\[
|v_\alpha|=c=\frac18,\qquad |w_i|=d=\frac14,
\qquad |a_i|=\epsilon,\quad |b_k|=\frac\epsilon2,
\qquad 0<\epsilon<\frac1{32},
\quad |\kappa-1|\leq\frac12.
\tag{3}
\]

The strict order $c<d$ matches the marked compact contour prescription. The proof below bounds the specified compact density directly; it does not deform any of these cycles.

## Polynomial representation of the first determinant

For initially unfused physical rows $x$, put

\[
P(u)=\prod_{i=1}^N(u-x_i),\qquad
Q(u)=\prod_{k=1}^N(u-z_k),\qquad
E(x)=\prod_{i<h}[(x_i-x_h)^2-1].
\tag{4}
\]

The two entries in the first-determinant row satisfy

\[
M_{ik}=
\frac1{x_i-z_k}
\left\{
\frac{\prod_{h\ne k}(x_i-1-z_h)}{P(x_i-1)}
+\kappa\frac{\prod_{h\ne k}(x_i+1-z_h)}{P(x_i+1)}
\right\}.
\tag{5}
\]

Define the polynomial matrix

\[
\begin{aligned}
K_{ik}={}&\prod_{h\ne k}(x_i-z_h)\,
\bigg\{
\prod_{h\ne k}(x_i-1-z_h)P(x_i+1)\\
&\hspace{38mm}
+\kappa\prod_{h\ne k}(x_i+1-z_h)P(x_i-1)
\bigg\}.
\end{aligned}
\tag{6}
\]

In evaluating $P(x_i\pm1)$, its self factor is $\pm1$. Thus (6) is a polynomial without any hidden denominator, and

\[
\det M_\kappa
=\frac{(-1)^N\det K}{E(x)^2\prod_i Q(x_i)}.
\tag{7}
\]

Indeed, the row multiplier in (6) is $Q(x_i)P(x_i-1)P(x_i+1)$, and

\[
\prod_i P(x_i-1)P(x_i+1)=(-1)^N E(x)^2.
\]

The [duplicate-row pole cancellation](rational-row-train-residue.md) says that $\det M_\kappa$ has at most a simple pole on each generic shifted-row divisor. Consequently $\det K$ is divisible by $E(x)$ as a polynomial. It is alternating under row permutations and under source permutations, so it is divisible by both $\Delta(x)$ and $\Delta(z)$. These three polynomial factors are pairwise relatively prime. Hence there is a polynomial $T_N$ such that

\[
\boxed{
\det K=E(x)\Delta(x)\Delta(z)T_N(x,z,\kappa),\qquad
\det M_\kappa
=(-1)^N\frac{\Delta(x)}{E(x)}
\frac{\Delta(z)T_N(x,z,\kappa)}{\prod_iQ(x_i)}.
}
\tag{8}
\]

The divisibility assertion is a polynomial identity. Generic pole cancellation suffices to prove it, so no additional hypothesis at an intersection of row divisors is needed.

## Quantitative polynomial division

For a polynomial $F$ in any finite number of variables, let $\|F\|_1$ be the sum of the absolute values of its coefficients, and let

\[
\mathcal M(F)=\exp\int_{\mathbb T^s}\log|F(\xi_1,\ldots,\xi_s)|\,d\mu(\xi)
\]

be its Mahler measure, with normalized angular measure. If the separate degrees are $d_1,\ldots,d_s$, then

\[
\boxed{\|F\|_1\leq2^{d_1+\cdots+d_s}\mathcal M(F).}
\tag{9}
\]

Here is a self-contained proof. For a one-variable polynomial of degree at most $d$, factorization and the elementary symmetric-polynomial bound give

\[
|[u^k]F(u)|\leq\binom dk\mathcal M(F).
\]

Apply this inequality with the other variables fixed on their unit circles, take logarithms, and integrate those variables. Successive coefficient extraction yields

\[
|[\xi_1^{k_1}\cdots\xi_s^{k_s}]F|
\leq\prod_{i=1}^s\binom{d_i}{k_i}\mathcal M(F).
\]

Summing proves (9). Zeros on a unit circle do not invalidate this argument: the logarithm is integrable for every nonzero polynomial. Induct on the number of variables to see this directly. Its positive part is bounded on the torus, while one-variable Jensen bounds its angular mean below by the logarithm of any nonzero leading coefficient polynomial in the remaining variables. The induction hypothesis bounds the integral of that logarithm below. Tonelli applied to the nonnegative negative part then proves integrability and permits Fubini. Exceptional remaining variables at which the whole one-variable polynomial vanishes have measure zero. Equivalently, the logarithms may first be truncated below and the same limit taken by monotone convergence.

Mahler measure is multiplicative. Every linear factor $x_i-x_h\pm1$ in $E(x)$ has Mahler measure at least one: for fixed $x_h$ on the unit circle, its measure in the monic variable $x_i$ is $\max(1,|x_h\mp1|)$. Each difference in either Vandermonde has measure one. Therefore

\[
\mathcal M(E\Delta(x)\Delta(z))\geq1,
\qquad
\mathcal M(T_N)\leq\mathcal M(\det K)\leq\|\det K\|_1.
\tag{10}
\]

Each entry (6), considered also as a polynomial in $\kappa$, has

\[
\|K_{ik}\|_1\leq2\cdot18^{N-1},
\qquad
\|\det K\|_1\leq N!\,[2\cdot18^{N-1}]^N.
\tag{11}
\]

The separate degree of $\det K$ is at most $4N-4$ in each $x_i$, at most $2N-2$ in each $z_k$, and at most $N$ in $\kappa$. Division by a polynomial cannot increase any separate degree, so

\[
\sum\deg_{\text{individual variable}}T_N
\leq6N^2-5N.
\tag{12}
\]

Equations (9)–(12) prove, with an absolute constant $C$,

\[
\boxed{\|T_N\|_1\leq N!C^{N^2}.}
\tag{13}
\]

The total degree of $T_N$ is at most $N^2$: (6) has total degree at most $3N-2$, whereas $E\Delta(x)\Delta(z)$ has degree $2N(N-1)$. Thus on any fixed coordinate polydisk, evaluation of (13) still costs only $C^{N^2}$. In particular, this applies to all physical rows, sources, and counting variables in (3). There is no factor of the form $N^{cN^2}$ and no radius that decreases with $N$.

## Exact pair interaction and center coincidence

Take the $j$ internal residues in (8), each with coordinate $x_{\alpha,+}-x_{\alpha,-}-1$ and its bottom held fixed. The internal factor of $\Delta(x)/E(x)$ has residue $1/2$ for each pair. The cross factors simplify before any center is set equal to another:

\[
\begin{array}{c|c}
\text{row type}&\text{cross factor of }\Delta(x)/E(x)\\\hline
\text{singleton }w_i,w_h&
\displaystyle\frac{w_h-w_i}{(w_i-w_h)^2-1}\\[2mm]
\text{pair top }v\text{ and singleton }w&
\displaystyle\frac1{(v-w-2)(v-w+1)}\\[2mm]
\text{pair top }v\text{ and pair top }u&
\displaystyle\frac1{((v-u)^2-1)((v-u)^2-4)}.
\end{array}
\tag{14}
\]

For example, with $h=v-u$, the pair–pair numerator before cancellation is $h^2(h^2-1)$, and the denominator is $h^2(h^2-1)^2(h^2-4)$. This proves the last line of (14), including its removable center-coincidence singularity at $h=0$.

Let $\mathcal R_j(x)$ be the product of the cross factors (14). The exact residue is

\[
\boxed{
\operatorname{Res}_{\rm pair}\det M_\kappa
=(-1)^N2^{-j}\mathcal R_j(x)
\frac{\Delta(z)T_N(x,z,\kappa)}{\prod_iQ(x_i)}.
}
\tag{15}
\]

This formula has no center-coincidence denominator. On (3), every denominator in (14) is separated from zero by an absolute positive constant, as are all physical row–source differences in $\prod_iQ(x_i)$. Hence (13) and (15) imply

\[
\boxed{
\left|\operatorname{Res}_{\rm pair}\det M_\kappa\right|
\leq N!C^{N^2}|\Delta(a)\Delta(b)|,
}
\tag{16}
\]

uniformly in $0\leq j\leq N/2$, the source sector, and all root configurations on the stated cycles. The mixed factors of $\Delta(z)$ have absolute value at most a fixed constant and have been included in $C^{N^2}$.

At a coincidence $v_\alpha=v_\beta$, the modified second determinant additionally has two pairs of equal rows. It is divisible by $(v_\alpha-v_\beta)^2$, by subtracting the corresponding rows before taking the coincidence. This zero is additional; it is not needed to cancel a pole in (15). In particular, bounding the complete first determinant by (16) does not discard an essential cancellation with a source denominator.

## Absolute density bound with both source alternants

Let $\mathcal U^{(j)}_{N;\ell,r}$ be the complete unnormalized compact density specified in (1)–(2), including its counting factor $\kappa^{m-\ell}$, scalar source dressing, physical phase, and internal-pair residue constants, but excluding any occupation, sector, train, or mark factorial. With

\[
\mathcal D(a,b)=
\prod_{i,i'}(a_i-a_{i'}-1)
\prod_{k,k'}(b_k-b_{k'}-1)
\prod_{i,k}(b_k-a_i)^2,
\]

the scalar source dressing is

\[
(-1)^{\ell r}
\frac{\prod_{h,i}(x_h-a_i-1)\prod_{h,k}(x_h-b_k)}{\mathcal D(a,b)}.
\tag{17}
\]

Every second-kernel row in (2) is analytic and uniformly bounded in its source argument on $|q|\leq R_0=1/16$. The same holds for each ordinary row. The column divided-difference bound, with no expansion or replacement of either source family, therefore gives

\[
|\det G^{(j)}|
\leq N^{N/2}C^{N^2}|\Delta(a,b)|.
\tag{18}
\]

Combining (16)–(18) retains exactly

\[
\frac{|\Delta(a)|^2|\Delta(b)|^2}
{\prod_{i,k}|b_k-a_i|}.
\tag{19}
\]

On the prescribed source cycles this is at most

\[
C^{N^2}\epsilon^{\ell(\ell-1)+r(r-1)-\ell r}.
\]

The absolute source differentials contribute at most $\epsilon^N$, while all root differentials contribute at most one. Thus the final source exponent is

\[
D_{\ell,r}=\ell^2+r^2-\ell r
=\frac{N^2+3(\ell-r)^2}{4}\geq\frac{N^2}{4}.
\tag{20}
\]

The physical phase obeys, for $m\geq0$ and complex $t$,

\[
\left|\prod_{h=1}^N\frac{b_{m,t}(x_h)}{b_{m,t}(z_h)}\right|
\leq\exp(C|t|N/\epsilon)(C/\epsilon)^{mN}.
\tag{21}
\]

This bound uses the physical bottom $v-1$, whose energy and momentum factors are uniformly bounded; it never substitutes the inserted spectral node $v+1$ into the phase. The explicit counting factor is at most $(3/2)^mC^N$.

Define the absolute contour integral with $|du|/(2\pi)$ for every remaining variable. Equations (16)–(21) prove

\[
\boxed{
\int_{q,v,w}|\mathcal U^{(j)}_{N;\ell,r}|
\leq
\left(\frac32\right)^m
N!N^{N/2}C^{N^2+N}
\epsilon^{D_{\ell,r}}
e^{C|t|N/\epsilon}(C/\epsilon)^{mN}.
}
\tag{22}
\]

All constants before fixing $\epsilon$ are independent of $N,j,\ell,r,m,t,\kappa$ and $\epsilon$ in (3). This is an absolute bound on the full compact density in each sector, not merely on its integrated cancellation.

Choose one sufficiently small fixed $\epsilon$. Since $\log(N!N^{N/2})=O(N\log(N+1))$, (20) and (22) then imply constants $\gamma,C_\epsilon>0$ such that

\[
\boxed{
\int_{q,v,w}|\mathcal U^{(j)}_{N;\ell,r}|
\leq
\exp\{-\gamma N^2+C_\epsilon N(1+m+|t|)+C_\epsilon m\}.
}
\tag{23}
\]

The constants are uniform for every $j\leq N/2$. Summing the $N+1$ source sectors and at most $1+N/2$ values of $j$ costs only $O(N^2)$, which may be absorbed into the linear term of (23). The same statement holds after multiplication by any factorial normalization of modulus at most one. More generally, an additional coefficient bounded by $\exp[O(N\log(N+1))]$ is also harmless after reducing $\gamma$.

For any such specified compact family, its order tail is bounded by $Ce^{-cK^2}$ once $K\geq A_\epsilon(1+m+|t|)$. A fixed counting derivative at one follows by Cauchy's formula on a smaller disk. A centered spatial difference and exact $t=0$ subtraction use the same bound at the neighboring values of $m$ and retain this sufficient linear cutoff.

## Scope

The bound proves uniform analytic control for the explicitly defined compact family of $j$ identical decorated pairs and $N-2j$ singletons. In parent-order notation $n=N+j$, the range is exactly $j\leq n/3$, and $N\geq2n/3$ preserves Gaussian decay in $n$. It supplies the analytic estimate needed by any separately proved multi-mark compactification with coefficients of at most factorial growth.

No transport of a multi-mark inherited contour, no history bijection, and no identification with a factorial derivative of a chamber polynomial is inferred from the bound. Those remain algebraic and contour questions. The one-mark fixed-order identity is available in [the marked-anchor telescope](rational-marked-anchor-telescoping.md); the bound here directly applies to its canonical pair density. Neither this source-tail control nor the center-coincidence cancellation determines a dominant integration order or the stationary KPZ scaling function.
