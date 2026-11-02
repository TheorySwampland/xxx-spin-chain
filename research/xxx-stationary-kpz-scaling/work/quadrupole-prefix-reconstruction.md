# A quadrupole source improves polynomial prefix reconstruction

Date: 2026-11-01. Status: analytic uniform-source and complete Fourier-covariance estimate, not independently reviewed. No numerical computation was performed.

The physical-to-cut reconstruction holds on the improved sufficient regime

\[
\boxed{
a\longrightarrow\infty,\qquad
\frac{N}{a^4\log(e+aN)}\longrightarrow\infty.
}
\tag{1}
\]

This reduces the previous sufficient power $26$ to $4$, with a logarithmic factor. The actual rooted residual is a bounded physical spin contracted with a normalized carrier quadrupole. Its operator norm, every spatial fiber norm, and its relative-rotation constants can be controlled explicitly in the target spin. A finite-block physical channel then propagates the approximate source eigenvector through arbitrarily many equal-carrier rows without multiplying its error by that row count. The complete remote composite-carrier tail is retained below.

The window (1) remains on $a=o(N^{1/4})$ up to logarithms. It does not reach $a\geq\sqrt N$ or eliminate the instantaneous generator-cutoff discrepancy. The improvement is a static source theorem, not a growing-time quantum/classical comparison.

## The rooted source is an exact quadrupole

Set

\[
\chi_a=\frac{a^2-1/4}{3},\qquad
v_a=4\chi_a,\qquad r_a=1-a^{-2},\qquad
n=B_{a,1}/a.
\]

The normalized anchored residual from [the polynomial prefix argument](polynomial-prefix-reconstruction.md) is

\[
F_a^\beta
=B_{a,0}^\beta-r_aB_{a,1}^\beta
-\frac{v_a}{a^2}S_0^\beta.
\tag{2}
\]

The exact boundary recursion gives the stronger representation

\[
\boxed{
F_a^\beta=-\sum_\alpha\sigma_0^\alpha Q_a^{\alpha\beta}(n),
\qquad
Q_a^{\alpha\beta}(n)
=\frac12\{n^\alpha,n^\beta\}
-\frac{1-1/(4a^2)}3\delta_{\alpha\beta}I.
}
\tag{3}
\]

The future carrier commutes with the physical spin at zero. Thus $\|F_a\|_\infty\leq C$ uniformly in $a$. The source has zero trace over site zero, and its entire physical one-spin projection vanishes because the quadrupole has zero mean. It is odd under spin time reversal and has no Pauli word of weight below three.

Distinct spatial translates of $F_a$ are orthogonal: the leftmost occupied site belongs to only one of the two factors and has zero partial trace. The same fact holds for any physical conditional expectation of $F_a$ and for its conditional-expectation increments. In particular

\[
\boxed{\sup_k\|F_a(k)\|_k=\|F_a\|_2\leq C.}
\tag{4}
\]

This avoids the growing range factor used in the earlier unoptimized target-spin estimate.

Let $F_{a,L}=\mathbb E_{[0,L-1]}F_a$. The normalized boundary-spin tail is exponentially small on length $a^2$. Replacing $n$ in the bounded quadratic polynomial (3) by its finite-train approximation, and then taking conditional expectation, gives

\[
\boxed{
\|F_a-F_{a,L}\|_2
=\sup_k\|F_a(k)-F_{a,L}(k)\|_k
\leq Ce^{-\kappa L/a^2}.
}
\tag{5}
\]

All constants are absolute. The equality of the point and fiber norms follows from the same left-root orthogonality. Write $F_a=\sum_{\ell\geq3}F_{a,\ell}$ for its orthogonal exact-span increments. Squaring (5), summing by parts, and then using weighted Cauchy–Schwarz show that, for each fixed $m\geq0$,

\[
\boxed{
\sum_{\ell\geq3}\ell^m\|F_{a,\ell}\|_2
\leq C_m a^{2m+1}.
}
\tag{6}
\]

Indeed the tail bound implies $\sum_\ell e^{\kappa'\ell/a^2}\|F_{a,\ell}\|_2^2\leq C$ for a smaller $\kappa'>0$, while $\sum_\ell\ell^{2m}e^{-\kappa'\ell/a^2}\leq C_ma^{4m+2}$. Only $m=5/2,7/2$ is needed below.

## A polynomial fused relative-rotation bound

The fixed-target interpolation constant in [the relative-source theorem](quantum-relative-source.md) can be replaced by a polynomial bound. Let $A$ have spin $t=a-1/2$ and $C$ have spin $c-1/2$ in commuting factors, with $c\geq2a$. Put

\[
X=A\cdot C/c,\qquad
Y=\sqrt{c^2+2cX+t(t+1)}=J_{\rm total}+\frac12.
\]

The total-spin spectrum gives $\|Y-cI\|\leq t$ and $Y\geq(c-t)I$. Up to a scalar phase the zero-rapidity fused intertwiner is $e^{-i\pi Y}$. For each target component,

\[
Y[Y,A^\alpha]+[Y,A^\alpha]Y=2c[X,A^\alpha].
\]

The inverse Sylvester map has norm at most $[2(c-t)]^{-1}$. Subtract the corresponding equation for $[X,A^\alpha]$ to obtain

\[
\boxed{
\|[Y-cI-X,A^\alpha]\|
\leq\frac{t}{c-t}\|[X,A^\alpha]\|
\leq C a^2/c.
}
\tag{7}
\]

Since $X$ commutes with $Y$, conjugation by $e^{-i\pi Y}$ and $e^{-i\pi X}$ differs on $A$ by at most $Ca^2/c$.

For the latter conjugation, the normalized bath $C/c$ changes by at most $Ca/c$ over the bounded time interval $[0,\pi]$. Freeze that bath in the target Heisenberg equation. Its coefficient matrix is skew-adjoint on the three vector components, so its propagator is unitary; variation of constants bounds the resulting target error by $Ca^2/c$. The frozen propagator is $e^{\pm i\pi J_{(1)}\cdot C/c}$. On the three coupled spin sectors, $J_{(1)}\cdot C$ has eigenvalues $c-1/2,-1,-c-1/2$. Its exponential differs by $C/c$ from the ordered tensor $\mathsf O_c(C)$ of the relative-source note: that tensor has the respective eigenvalues $-1+c^{-1},1-c^{-2},-1-c^{-1}$. Consequently

\[
\boxed{
\|R_{a,c}(0)A^\alpha R_{a,c}(0)^*
-[\mathsf O_c(C)A]^\alpha\|_\infty
\leq Ca^2/c.
}
\tag{8}
\]

No coefficient depending exponentially on $a$ occurs. The exact sequential-pair exchange transfers (8) to same-input boundary spins as in the relative-source note. In particular $\theta_c(B_a/a)$ has relative-rotation error at most $Ca/c$.

Apply this to the normalized carrier in (3), and use the exact physical Pauli rotation at site zero. Reordering the large-carrier coefficients costs at most $Ca/c$: a sequential bath commuting with $B_a/a$ differs from the same-input bath by $O(a)$, and the normalized bath commutators are $O(c^{-1})$. Also $\mathsf O_c^2-I=O(c^{-1})$ by the three eigenvalues just displayed. The finite quadratic contraction in (3) therefore yields

\[
\|\theta_cF_a-\mathsf O_c(B_{c,1})F_a\|_\infty
\leq Ca/c.
\]

Moving the bath to a later cut uses the exact estimate $\|B_{c,j}-B_{c,D}\|_2\leq C\sqrt{|D-j|}$. Since $F_a$ is uniformly bounded, this proves

\[
\boxed{
\|\theta_cF_a-\mathsf O_c(B_{c,D})F_a\|_2
\leq C(a+\sqrt D)/c,
\qquad D\geq1,\ c\geq2a.
}
\tag{9}
\]

Every tensor product and multiplication retains the ordered quantum convention. This bound concerns the actual quadrupole source, not a classical rotation or a full-channel norm.

## Propagate the source through all equal-carrier powers

Let $\delta_L=Ce^{-\kappa L/a^2}$ and take the finite physical channel $\Phi_{[0,2L-1],c}$. The [exact finite-interval identity](fixed-carrier-current-bound.md#contraction-of-the-full-local-rank-one-channel) identifies its $r$th power with the physical compression of $\theta_c^r$. The carrier at cut $2L$ is independent of that physical interval. Equations (5) and (9), followed by physical conditional expectation, give

\[
\|\Phi_{[0,2L-1],c}F_{a,L}-b_cF_{a,L}\|_2
\leq C\left[\delta_L+\frac{a+\sqrt L}{c}\right],
\qquad b_c=-\frac{1-c^{-2}}3.
\]

The channel is a contraction and $|b_c|\leq1/3$. Geometric summation of the approximate eigenvector error therefore proves, uniformly for every $r\geq1$,

\[
\boxed{
\|\Phi_{[0,2L-1],c}^{,r}F_{a,L}-b_c^rF_{a,L}\|_2
\leq C\left[\delta_L+\frac{a+\sqrt L}{c}\right].
}
\tag{10}
\]

The powers are exact; their count does not multiply the right side. This is the point where source-specific propagation improves the old full-sector condition $L\ll\sqrt c$.

Group all overlapping translates of $F_{a,L}$ before pairing. Their norm is at most $C\sqrt L$, while their pairing with $F_{a,L}$ itself is exactly its static Fourier norm. Equation (10) consequently bounds the overlapping contribution by $b_c^rK_{F_{a,L}}(k)$ plus

\[
C\sqrt L\left[\delta_L+\frac{a+\sqrt L}{c}\right].
\tag{11}
\]

Negative disjoint translates vanish by right causality. The positive remote tail requires the separate retained-source argument below.

## Retain the complete remote composite-carrier tail

For exact-span pieces, the established parity Dirichlet estimate is

\[
|\text{complete remote tail for }F_{a,\ell},F_{a,m}|
\leq C(\ell m)^{5/2}\frac{r^2}{c^4}
\|F_{a,\ell}\|_2\|F_{a,m}\|_2.
\tag{12}
\]

It is uniform in Fourier phase and retains all multiplicities of the $r$-carrier channel; see [the parity-source proof](parity-source-contraction.md#odd-target-and-signed-spatial-tail). Equation (6) sums (12) to $Ca^{12}r^2/c^4$.

There is a finite-padding correction because (11) groups overlaps using the common block length $L$, whereas (12) starts each pair's tail at its own natural endpoint. It must not be discarded. To bound it, use the exact one-site source lift before the Dirichlet estimate. Its even coefficient has source norm at most $C\ell^{5/2}r/c^2$ times the norm of the span piece. In each of its $r$ bath factors the local operator rank is at most $2\ell$. The [physical-channel rank estimate](physical-channel-rank-bound.md#compose-the-column-without-losing-the-rank-cutoff) bounds the remaining outer Pauli emission by $Cr(\ell+1)/c$. Thus the actual auxiliary source and its reversed detector obey

\[
\boxed{
\|Q_{\ell}\|_2+\|Q_{\ell}^{\rm det}\|_2
\leq C\ell^{7/2}\frac{r^2}{c^3}\|F_{a,\ell}\|_2.
}
\tag{13}
\]

A padded pair removes at most $L$ terms from its natural geometric tail. Each removed term is bounded by the product of the two norms in (13), because the intervening composite channel is contractive. Sum the two span labels with (6), now at $m=7/2$. The entire padding correction is at most $CL a^{16}r^4/c^6$. This bound does not assume that an arbitrary power preserves the source's Dirichlet constant.

Combining (5), (11)–(13), for $L\geq a^2$ gives the complete actual covariance estimate

\[
\boxed{
\sup_k|K_{F_a,\theta_c^rF_a}(k)-b_c^rK_{F_a}(k)|
\leq C\left[
\sqrt L\,\delta_L+\frac Lc
+a^{12}\frac{r^2}{c^4}
+La^{16}\frac{r^4}{c^6}\right].
}
\tag{14}
\]

In particular every spatial part, including the finite padding and full remote multiplicity sector, is present. Averaging $n$ exact powers and using the summable scalar factor $b_c^r$ proves

\[
\boxed{
\sup_k\left\|\frac1n\sum_{r=0}^{n-1}\theta_c(k)^rF_a(k)\right\|_k^2
\leq C\left[
\frac1n+\sqrt L\,\delta_L+\frac Lc
+a^{12}\frac{n^2}{c^4}
+La^{16}\frac{n^4}{c^6}\right].
}
\tag{15}
\]

## Optimize the actual Fourier corrector

Put

\[
\Lambda=\log(e+aN),\qquad R=\frac{N}{a^4\Lambda}.
\]

For large $R$, choose allowed integer or half-integer parameters within fixed factors of

\[
\boxed{
n=R^{1/3},\qquad
c=a^3R^{1/4}\Lambda^{1/2},\qquad
L=C_0a^2\log(e+an),
}
\tag{16}
\]

where the fixed $C_0$ makes $\sqrt L\,\delta_L\leq C/n$. The bath condition $c\geq2a$ holds eventually. Equation (15) implies

\[
\sup_k\|J_{a;n,c}^{F}(k)\|_k
\leq C\left[
R^{-1/6}+\frac{R^{-1/12}}\Lambda
+\frac{\Lambda^{1/4}}{\sqrt a\,R^{1/8}}\right].
\tag{17}
\]

Use the exact nonzero-momentum corrector from [the polynomial prefix proof](polynomial-prefix-reconstruction.md#keep-the-exact-nonzero-momentum-correction), without changing its source. Since $F_a=A_a/a^2$, its normalized residual error is bounded by the left side of (17) plus $Ca^2|e^{ik}-1|$. The triangle primitive still has norm at most $Cnc^2$. At $k=p/(v_aN)$ and $|m|\leq T_0N$, the same exact telescoping identity therefore gives

\[
\boxed{
\begin{aligned}
&\sup_{\substack{|p|\leq P_0\\|m|\leq T_0N}}
\left\|\Theta_a\!\left(\frac p{v_aN}\right)^mq
-e^{ipm/N}q\right\|\\
&\quad\leq C_{P_0,T_0}
\left[R^{-1/12}
+\frac{\Lambda^{1/4}}{\sqrt a\,R^{1/8}}
+N^{-1}\right].
\end{aligned}
}
\tag{18}
\]

Here $nc^2/(a^2N)\leq CR^{-1/6}$. If $a\to\infty$ and $R\to\infty$, all terms in (18) vanish: the relation $N=a^4\Lambda R$ implies $\Lambda\leq C[\log(e+a)+\log(e+R)]$ for large parameters, which controls the middle term.

The existing exact Ward identity and variance saturation now prove physical-to-cut prefix and Schwartz-packet reconstruction on (1), including the full component outside the physical one-spin space. In particular, for $L_{a,N}=\operatorname{round}(4\chi_aN)$,

\[
\boxed{
\frac{\|Q_{a,N}-M_{L_{a,N}}\|_2^2}{\chi_aN}\to0,
\qquad
\frac{\langle K_N,\mathcal E_{a,N}^{L_{a,N}}K_N\rangle}{\chi_aN}\to0.
}
\tag{19}
\]

As in the preceding theorem, a common trace-preserving physical time evolution leaves the reconstruction error unchanged. No additional Hamiltonian-time comparison is inferred.

## Remaining overlap

The new finite-block propagation estimate is uniform over the number of equal bath rows, and its target-spin constants are explicit. It is stronger than optimizing a sequence of fresh, increasingly large rotations: that sequence would successively square its localization scale. The improvement in (1) comes from retaining one physical channel and its actual approximate source eigenvector, then separately estimating its remote source and detector.

Condition (1) still imposes $a\ll N^{1/4}$ up to logarithms. It therefore does not overlap the hypothetical propagation cost $\sqrt N/a^2\to0$, which would require $a\gg N^{1/4}$, nor does it reach the instantaneous-current cutoff scale $a\asymp\sqrt N$. No such propagation cost is assumed here. A further improvement of the remote source lift in (12)–(13), rather than a fixed-target constant silently declared uniform, is needed to move this particular corrector certificate across that power boundary.
