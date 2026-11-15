# Fredholm source Taylor reduction

Date: 2026-11-15. Status: a finite matrix reduction with an averaged determinant and spin-source error bound, not independently reviewed. No numerical simulation or quadrature was performed. The stationary KPZ profile is not determined.

The actual Gaussian Fredholm source admits a source-preserving finite matrix approximation. Truncating only the source Taylor series of its second rational kernel gives a random $N\times N$ matrix. The error of its averaged determinant and its second counting derivative is bounded by

\[
C\exp\{-cN+C(1+m+|t|)^2\}.
\tag{1}
\]

Unlike an estimate based only on the mean trace norm, this bound controls the complete averaged determinant. It uses the two original source alternants before taking the Gaussian expectation. A rank of order $t^2$ therefore suffices uniformly over the physically controlled ballistic window $m=O(t)$. This is an error guarantee, not a claim about the dominant excitation order or the hydrodynamic exponent.

## Fixed analytic disk and finite matrix

Use the contours, Gaussian field, and actual source weights of [the Gaussian Fredholm source](gaussian-fredholm-source.md). Choose fixed radii

\[
0<\epsilon\ll R_0<R_1<c=\frac14,
\qquad \rho=\frac{R_0}{R_1}<1.
\tag{2}
\]

The source circles have radii $\epsilon$ and $\epsilon/2$. The analytic kernel

\[
g(w-q)=\frac1{(w-q)((w-q)^2-1)}
\]

is uniformly bounded for $|w|=c$, $|q|\leq R_1$. Expand in its source argument:

\[
g(w-q)=\sum_{k=0}^{\infty}\gamma_k(w)q^k,
\qquad
\gamma_k(w)=\frac{(-1)^k}{k!}g^{(k)}(w),
\qquad
g_N(w,q)=\sum_{k=0}^{N-1}\gamma_k(w)q^k.
\tag{3}
\]

Equivalently, the coefficient functions are explicit rational functions:

\[
\gamma_k(w)=-\frac1{w^{k+1}}
+\frac1{2(w-1)^{k+1}}+\frac1{2(w+1)^{k+1}}.
\tag{3a}
\]

Cauchy's estimate on $R_1$ gives a constant independent of $N$ such that

\[
\sup_{|w|=c,\,|q|\leq R_0}|g_N(w,q)|\leq C,
\qquad
\sup_{|w|=c,\,|q|\leq R_0}|g(w-q)-g_N(w,q)|\leq C\rho^N.
\tag{4}
\]

Write the unchanged weights as

\[
\Theta_s(w)=\alpha_s(w)V_{W_s}(w),
\qquad \rho_\sigma(q)=\beta_\sigma(q)V_{Q_\sigma}(q),
\]

where, in particular,

\[
\alpha_s(w)=\frac{s w}{2}\kappa^{\mathbf1_{s=+1}-1}b_{m,t}(w),
\qquad
\beta_\sigma(q)=q\kappa^\sigma b_{m,t}(q+\sigma)^{-1}.
\tag{5}
\]

Replace $g$ by $g_N$ only in the scalar Fredholm kernel. Then

\[
L_N(w,w')=\sum_{k=0}^{N-1}f_k(w)\gamma_k(w'),
\]

\[
f_k(w)=\sum_{s=\pm1}\Theta_s(w)
\sum_{\sigma=0}^{1}\int
t_s(w,q+\sigma)\rho_\sigma(q)q^k\,d\mu_\sigma(q).
\tag{6}
\]

Thus $L_N$ has rank at most $N$. Define

\[
\boxed{
(\mathbf M_N)_{jk}=\int\gamma_j(w)f_k(w)\,d\mu_W(w),
\qquad 0\leq j,k<N.
}
\tag{7}
\]

The finite-rank determinant identity gives the exact samplewise equality

\[
\operatorname{Det}(I-L_N)=\det(I_N-\mathbf M_N).
\tag{8}
\]

Both source families and all their Gaussian cross covariances remain in (6). The matrix size is finite; the unchanged auxiliary Gaussian field need not have finite dimension.

## Alternant-preserving error estimate

An individual term obtained by replacing one raw determinant column with its Taylor remainder need not be alternating in all source coordinates. The proof instead interpolates the whole analytic kernel before applying the source divided-difference bound.

For $|\zeta|\leq2$, define

\[
g_{N,\zeta}(w,q)
=g_N(w,q)+\zeta\rho^{-N}\big[g(w-q)-g_N(w,q)\big].
\tag{9}
\]

By (4), this family is holomorphic in the same source disk and has a uniform bound there, independent of $N$ and $\zeta$. Its complete source determinant is alternating because every column is obtained from the same analytic function:

\[
\det[g_{N,\zeta}(w_j,q_k)]
\quad\hbox{is divisible by}\quad\Delta(q).
\tag{10}
\]

The first determinant, its within-family source alternants, the pair factors, the Gaussian law, and all phase weights have not changed. Consequently the proof of absolute Gaussian integrability in the Fredholm note applies uniformly to (9). Choose $\epsilon$ once sufficiently small for that common bound. If $a_{n,N}(\zeta;V)$ denotes the complete order-$n$ Fredholm coefficient before Gaussian expectation, it gives

\[
\mathbb E\big[\text{absolute coefficient integral for }a_{n,N}(\zeta;V)\big]
\leq H_n(m,t),
\qquad |\zeta|\leq2,
\tag{11}
\]

with constants independent of $N,\zeta,n,m,t$ and

\[
H_n(m,t)=
\frac{n^n}{(n!)^2}
\big[C e^{C|t|}D^m\big]^n\theta^{n^2},
\qquad 0<\theta<1.
\tag{12}
\]

Constants depend on the fixed contours and a fixed counting neighborhood avoiding zero. Their precise values are not needed. The order-zero coefficient is the same for every kernel.

The coefficient at $\zeta=\rho^N$ uses the exact $g$, while its value at $\zeta=0$ uses $g_N$. Cauchy's formula on $|\zeta|=2$, applied before integration and expectation, therefore yields

\[
\mathbb E\left|a_{n,N}(\rho^N;V)-a_{n,N}(0;V)\right|
\leq C\rho^N H_n(m,t).
\tag{13}
\]

For example, the difference of the two Cauchy kernels on that circle is bounded by $C\rho^N$, uniformly because $\rho^N<1$. This avoids attributing a Vandermonde to an individual replaced-column term. The same argument bounds the expected absolute value after the source and row integrations.

Summing (12) costs at most a quadratic exponential. Indeed, $n^n/(n!)^2\leq e^{2n}$ for $n\geq1$, and completing the square in

\[
-(\log\theta^{-1})n^2+C n(1+m+|t|)
\]

gives

\[
\sum_{n\geq1}H_n(m,t)
\leq C\exp\{C(1+m+|t|)^2\}.
\tag{14}
\]

The normally convergent Fredholm series and (13) prove the stronger, absolute expectation statement

\[
\boxed{
\mathbb E\left|
\operatorname{Det}(I-L)-\det(I_N-\mathbf M_N)
\right|
\leq C\rho^N\exp\{C(1+m+|t|)^2\}.
}
\tag{15}
\]

The finite determinant in (15) is integrable independently: it is a finite polynomial in matrix entries made from contour integrals of Gaussian multipliers, and every required Gaussian moment is finite. The uniform alternant bound provides the quantitative comparison with the exact determinant.

## Moment control

The same method supplies a little more than absolute integrability. Fix $1\leq p<3/2$, and choose the fixed source radius $\epsilon$ sufficiently small depending on $p$. For a coefficient configuration with $n$ row vertices and $n$ source vertices, the Gaussian construction gives

\[
\left\|\prod_{j=1}^{2n}V(x_j)\right\|_{L^p(\mathbb P)}
\leq e^{C_p n^2+C_p n}\epsilon^{-pn^2/2}.
\tag{15a}
\]

To see the exponent, the extracted source mode has common real part $\sqrt{\log(1/\epsilon)}X$ on both source families. The real part of its sum is therefore $n\sqrt{\log(1/\epsilon)}X$. Its exponential has $L^p$ norm $\epsilon^{-pn^2/2}$. The remaining Gaussian covariance has a uniformly bounded second moment at each vertex and contributes the first exponential in (15a).

The two undressed determinant alternants and the source differentials supply at least $\epsilon^{3n^2/4}$, exactly as in the original Fredholm proof. Minkowski's inequality for the contour integral consequently yields an $L^p$ coefficient bound of the form

\[
\|a_{n,N}(\zeta;V)\|_{L^p}
\leq\frac{n^n}{(n!)^2}
\big[C_p e^{C_p|t|}D_p^m\big]^n
\big(C_p\epsilon^{3/4-p/2}\big)^{n^2},
\qquad |\zeta|\leq2.
\tag{15b}
\]

Since $3/4-p/2>0$, choose $\epsilon$ once so that the last parenthesis is less than one. Apply Minkowski again to the interpolation Cauchy formula and the sum over $n$. This proves

\[
\boxed{
\left\|\operatorname{Det}(I-L)-\det(I_N-\mathbf M_N)\right\|_{L^p}
\leq C_p\rho^N e^{C_p(1+m+|t|)^2}.
}
\tag{15c}
\]

The determinant sequence and its complete counting derivatives are therefore uniformly integrable on compact time and counting sets, for each fixed separation or bounded set of separations. This statement is not uniform as $t\to\infty$: the displayed bound retains its quadratic exponential. The range $p<3/2$ is the range of this estimate, not an asserted optimal integrability threshold for the actual determinant.

## Counting derivative and physical spin source

Set

\[
\mathcal Q_N(\kappa;m,t)
=\kappa^m\mathbb E\det(I_N-\mathbf M_N(\kappa;m,t)),
\qquad
q_{2,N}(m,t)=\left.\partial_\kappa^2\mathcal Q_N(\kappa;m,t)\right|_{\kappa=1}.
\tag{16}
\]

The scalar factor $\kappa^m$ is absorbed in the quadratic exponential in (15). The bound holds on a fixed complex counting circle about one. Cauchy's formula in $\kappa$ thus proves

\[
\boxed{
|\mathcal Q^{\rm rat}_\kappa(m,t)-\mathcal Q_N(\kappa;m,t)|
+|q_2^{\rm rat}(m,t)-q_{2,N}(m,t)|
\leq C e^{-cN+C(1+m+|t|)^2},
}
\tag{17}
\]

with the first term understood on a smaller fixed counting neighborhood. In particular the complete source derivative, including its signs and the prefactor $\kappa^m$, is retained.

The argument also gives the stronger absolute expectation bound before averaging the counting derivative. Namely, apply Cauchy's formula samplewise to $\kappa^m[\operatorname{Det}(I-L)-\det(I_N-\mathbf M_N)]$ on that fixed circle, take the absolute value, and use (15) under its contour integral. The resulting expected absolute second-derivative difference has the same right side as (17). No separate averaging of singular resolvent terms is required.

For $m\geq1$, define the time-subtracted approximation

\[
F_N(m,t)=2\Delta_m\big[q_{2,N}(m,t)-q_{2,N}(m,0)\big].
\tag{18}
\]

The [physical source identity](physical-rational-source.md) and (17) give

\[
\boxed{
|4C(m,t)-F_N(m,t)|
\leq C e^{-cN+C(2+m+|t|)^2}.
}
\tag{19}
\]

The same matrix size must be used at $m-1,m,m+1$ in the centered difference. The static subtraction and the origin reconstruction by susceptibility remain exactly as in [the controlled rational window](hydrodynamic-rational-window.md).

For example, fix that note's ballistic cutoff $M_t=\lceil Bt\rceil$. Choosing

\[
N_t=\left\lceil A(1+t)^2\right\rceil
\tag{20}
\]

with $A$ sufficiently large makes the right side of (19) $O(e^{-ct^2})$, uniformly for $1\leq m\leq M_t$. Replacing the rational source by (18) in the finite spatial test therefore retains the existing $O(\|\varphi\|_\infty e^{-ct})$ total error, including the locality tail, uniformly over every observation length.

## Scope

The reduction (15)–(20) closes the determinant-error issue for this specific Taylor approximation. It does not apply automatically to the shifted-denominator approximation in [the displacement note](fredholm-shift-displacement.md), whose additional branch channels need a separate alternant argument.

The [winding-sector reduction](fredholm-winding-sector.md) additionally integrates out the rank-two logarithmic Gaussian mode. The resulting occupation-sector sum has periodic analytic residual samples and, after choosing the fixed contours sufficiently small for the desired finite $p$, the same Taylor error in $L^p$ for every finite $p\geq1$. That stronger moment assertion concerns the partially averaged sector sum; the original random determinant retains the moment range proved above.

The resulting matrix remains random with complex coherent weights, and its entries contain the complete dynamical source integrals. The bound neither selects a smaller rank at the KPZ scale nor evaluates the averaged matrix source. Its purpose is to replace the infinite Fredholm determinant by one concrete finite matrix while keeping a proved error bound on the physical spin response. The long-time asymptotic of that matrix expectation, or a sharper cancellation estimate reducing its sufficient rank, remains open.
