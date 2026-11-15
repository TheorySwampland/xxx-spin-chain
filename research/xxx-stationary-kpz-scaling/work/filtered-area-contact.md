# Cubic spin contact of the filtered bilocal area

Date: 2026-11-15. Status: analytic contact-preservation theorem for the actual chiral filter, not independently reviewed. No numerical computation was performed.

The translation-covariant bilocal area retains its nonzero cubic-scale spin contact after a sufficiently slow chiral filter. The filtered source belongs to the Hilbert-space domain of the actual Ishimori generator. An explicit choice is $\eta_N=N^{-1/4}$, for which the contact error is $O(N^{-1/16}\log(e+N)^{7/8})$. This closes the derivative-contact gap left in [the filtered area construction](filtered-bilocal-area.md). It does not improve that construction's force norm to the cubic scale or evaluate a critical-time correlation.

The proof controls the static source change and truncates the current only inside a pairing. It never differentiates a limiting correlation or pairs two uncut singular generators.

## Source and exact unfiltered contact

Use the unit-clock selected commuting skew-adjoint generators $A,B$ and the vector inner product $\langle F,H\rangle=\mathbb E[F\cdot H]/3$. For real $f,g\in C_c^\infty(\mathbb R)$ and a real even $\psi\in C_c^\infty(\mathbb R)$ with $\psi(0)=1$, set

\[
Z_N(g)=\sqrt{\frac3N}\sum_jg(j/N)n_j,
\qquad
Y_N(f)=-\frac6N\sum_{i<j}K^f_{ij}n_i\times n_j,
\]

\[
K^f_{ij}=\frac{f(i/N)+f(j/N)}2\psi((j-i)/N),\qquad i<j,
\qquad K^f_{ji}=-K^f_{ij}.
\tag{1}
\]

Write $G_k=(n_{k-1}\times n_k)/(1+n_{k-1}\cdot n_k)$ and $g_j=g(j/N)$. The actual continuity equation and [the exact area contact](area-spin-contact.md) give

\[
AZ_N(g)=\sqrt{\frac3N}\sum_k(g_{k-1}-g_k)G_k,
\tag{2}
\]

\[
N^{3/2}\langle Y_N(f),AZ_N(g)\rangle
=2\sqrt3\,\psi(1/N)\frac1N\sum_j f(j/N)(D_Ng)(j/N),
\]

\[
D_Ng(x)=\frac N2[g(x+N^{-1})-g(x-N^{-1})].
\tag{3}
\]

The derivative in (2) is initially an $L^p$ observable for every $p<2$. The pairing in (3) exists in dual $L^p$ spaces; no $L^2$ derivative of the spin packet is assumed.

Let

\[
Q_\eta^B=\eta\int_0^\infty e^{-\eta s}G_B(s)\,ds,
\qquad F_{N,\eta}=Q_\eta^B Y_N(f).
\tag{4}
\]

The [filtered area theorem](filtered-bilocal-area.md) already supplies

\[
F_{N,\eta}\in D_{L^2}(A)\cap D_{L^2}(B),
\qquad
\sup_{0<\eta\leq1}\|AF_{N,\eta}\|_2
\leq C_{f,\psi}N^{-1}\sqrt{\log(e+N)}.
\tag{5}
\]

## A source modulus strong enough for the singular pairing

The new [bilocal chiral modulus](bilocal-chiral-modulus.md) proves

\[
\|BY_N(f)\|_p\leq C_{p,f,\psi}N^{-1}\sqrt{\log(e+N)},
\qquad 1<p<2,
\tag{6}
\]

and $\sup_N\|Y_N(f)\|_q<\infty$ for every fixed finite $q$. Its proof retains the conditional centering of the longitudinal current cutoff and all three-site residual terms. Stationarity, the $L^p$ integral equation, and the Abel weight give

\[
\|F_{N,\eta}-Y_N(f)\|_p
\leq \frac{C_{p,f,\psi}}{N\eta}\sqrt{\log(e+N)},
\qquad
\|F_{N,\eta}-Y_N(f)\|_q\leq C_{q,f,\psi}.
\tag{7}
\]

For $1<p<2<q<\infty$, define

\[
\alpha=\frac{p(q-2)}{2(q-p)},
\qquad
\frac12=\frac\alpha p+\frac{1-\alpha}q.
\]

Interpolation gives the quantitative Hilbert-space modulus

\[
\boxed{
\|F_{N,\eta}-Y_N(f)\|_2
\leq C_{p,q,f,\psi}(N\eta)^{-\alpha}
\log(e+N)^{\alpha/2}.}
\tag{8}
\]

The estimate is useful when its right side is small; contraction and the source norm always supply a constant alternative. The exponent $\alpha$ can be any value arbitrarily close to one from below. In particular $p=8/5,q=8$ gives $\alpha=3/4$. With $\eta=N^{-1/4}$,

\[
\boxed{
\|F_{N,N^{-1/4}}-Y_N(f)\|_2
\leq C N^{-9/16}\log(e+N)^{3/8}.}
\tag{9}
\]

This estimate is stronger than qualitative source preservation. The extra half power is what permits a pairing with the singular spin derivative on its cubic scale.

## Current cutoff estimate

For $R\geq1$, split the observable in (2) into $V_{N,\leq R}(g)+V_{N,>R}(g)$ by restricting $|G_k|$ to the corresponding range. This does not modify either time group.

The radial cutoff $G_k\mathbf1_{|G_k|\leq R}$ has zero conditional mean on averaging either endpoint spin. Distinct bonds are therefore orthogonal, including adjacent bonds. The iid bond law gives

\[
\mathbb E[|G_k|^2\mathbf1_{|G_k|\leq R}]
\leq C\log(e+R),
\]

\[
\|G_k\mathbf1_{|G_k|>R}\|_p
\leq C_pR^{1-2/p},\qquad1<p<2.
\tag{10}
\]

Indeed $\mathbb P(|G_k|>R)=1/(1+R^2)$. Using $\sum_k|g_k-g_{k-1}|^2\leq C_g/N$ and $\sum_k|g_k-g_{k-1}|\leq C_g$ in (2) proves

\[
\boxed{
\|V_{N,\leq R}(g)\|_2\leq C_gN^{-1}\sqrt{\log(e+R)},
\qquad
\|V_{N,>R}(g)\|_{8/5}\leq C_gN^{-1/2}R^{-1/4}.}
\tag{11}
\]

Put $E_{N,\eta}=F_{N,\eta}-Y_N(f)$. Its $L^{8/3}$ norm is bounded uniformly in $N,\eta$ by the source moment bound. Cauchy–Schwarz on the low part and Hölder on the high part yield

\[
\boxed{
N^{3/2}|\langle E_{N,\eta},AZ_N(g)\rangle|
\leq C_{f,g,\psi}\left[
N^{1/2}\sqrt{\log(e+R)}\,\|E_{N,\eta}\|_2
+NR^{-1/4}\right].}
\tag{12}
\]

No covariance estimate between different times or between the filtered source and an instantaneous current was used. Such a covariance is bounded directly by the displayed dual norms.

## Preserved cubic contact

Choose $R=N^8$. Combining (8) and (12) gives

\[
\begin{aligned}
N^{3/2}|\langle F_{N,\eta}-Y_N(f),AZ_N(g)\rangle|
\leq C\big[&N^{1/2}(N\eta)^{-\alpha}
\log(e+N)^{(1+\alpha)/2}\\
&+N^{-1}\big].
\end{aligned}
\tag{13}
\]

For the explicit choice $\eta=N^{-1/4}$ and $\alpha=3/4$, this is $O(N^{-1/16}\log(e+N)^{7/8})$. Thus the exact lattice contact (3) becomes

\[
\boxed{
\begin{aligned}
N^{3/2}\langle F_{N,N^{-1/4}},AZ_N(g)\rangle
={}&2\sqrt3\,\psi(1/N)\frac1N\sum_j f(j/N)(D_Ng)(j/N)\\
&+O_{f,g,\psi}\!\left(N^{-1/16}\log(e+N)^{7/8}\right).
\end{aligned}}
\tag{14}
\]

More generally, for every fixed $0<\epsilon<1/2$, choose $\alpha<1$ sufficiently close to one that $\alpha(1-\epsilon)>1/2$. Equation (13) then proves

\[
\boxed{
\eta_N=N^{-\epsilon},\quad0<\epsilon<\frac12
\quad\Longrightarrow\quad
N^{3/2}\langle F_{N,\eta_N},AZ_N(g)\rangle
\longrightarrow2\sqrt3\int f(x)g'(x)\,dx.}
\tag{15}
\]

This range is sufficient for the present estimates. No failure at $\epsilon\geq1/2$ is asserted.

Because $F_{N,\eta}\in D_{L^2}(A)$ and has every fixed finite moment, one may move $A$ to this source. To justify the identity without a spin generator-domain assumption, differentiate $\langle F_{N,\eta},G_A(t)Z_N(g)\rangle$ in dual $L^p$ spaces using (2), and also differentiate $\langle G_A(-t)F_{N,\eta},Z_N(g)\rangle$ in $L^2$. Both are the same correlation. Consequently

\[
\langle F_{N,\eta},AZ_N(g)\rangle
=-\langle AF_{N,\eta},Z_N(g)\rangle.
\tag{16}
\]

In particular (15) equivalently says

\[
\boxed{
N^{3/2}\langle AF_{N,\eta_N},Z_N(g)\rangle
\longrightarrow2\sqrt3\int f'(x)g(x)\,dx.}
\tag{17}
\]

The signs agree with the explicit linear term of the Yangian derivative. The full filtered residual is still present; (17) controls its smooth spin pairings together with that term.

The source retains its positive norm,

\[
\|F_{N,\eta_N}\|_2^2\longrightarrow
v_{f,\psi}=\iint(f(x)+f(y))^2\psi(y-x)^2\,dx\,dy>0
\]

for nonzero $f$. This follows from (8) and the exact static norm of $Y_N$. The source is even under simultaneous spin inversion and remains orthogonal to every initial linear spin packet. Its derivative has the nonzero coupling (17).

There are two additional consequences of the calibrated contact. First, optimizing its pairing over smooth $g$ gives the lower force bound

\[
\boxed{\liminf_{N\to\infty}N^{3/2}\|AF_{N,\eta_N}\|_2
\geq2\sqrt3\,\|f'\|_{L^2}.}
\tag{17a}
\]

Second, write the exact Yangian decomposition as $AY_N=S_N+R_N$, where

\[
N^{3/2}S_N=2\sqrt3\,\psi(1/N)Z_N(D_Nf).
\]

The [chiral filter theorem](chiral-euler-filter.md) preserves every smooth spin packet when $N\eta_N\to\infty$. Applying it to this explicit linear term and subtracting its limit from (17) proves

\[
\boxed{
N^{3/2}\langle Q_{\eta_N}^BR_N,Z_N(g)\rangle\longrightarrow0.}
\tag{17b}
\]

Thus the full filtered residual is asymptotically orthogonal to smooth linear spin tests on the cubic scale. Equation (17b) is a weak source statement; it does not control the residual's Hilbert norm or its later-time coupling back to spin.

## Positive spin response and the remaining force loss

Let $Z=Z_N(g)$ and, for $z>0$, define its positive spectral deficit

\[
\rho_Z(z)=\|Z\|_2^2-z\operatorname{Re}\langle Z,(z-A)^{-1}Z\rangle.
\tag{18}
\]

With $L=-iA$, spectral calculus gives $\rho_Z(z)=\|L(z^2+L^2)^{-1/2}Z\|_2^2$. For every $F\in D(A)$, Cauchy–Schwarz therefore proves the exact bound

\[
\boxed{
\rho_Z(z)\geq
\frac{|\langle AF,Z\rangle|^2}
{z^2\|F\|_2^2+\|AF\|_2^2}.}
\tag{19}
\]

Take profiles with $\int f'g\ne0$, the filtered source above, and $z=\lambda N^{-3/2}$ with fixed $\lambda>0$. Equations (5) and (17) imply only

\[
\rho_{Z_N(g)}(\lambda N^{-3/2})
\geq \frac{c_{f,g,\psi,\lambda}}{N\log(e+N)}
\tag{20}
\]

for sufficiently large $N$. The right side tends to zero. An $O(N^{-3/2})$ force norm for a contact-preserving source of bounded norm would instead make (19) an order-one critical deficit bound. The current force estimate is larger by $N^{1/2}\sqrt{\log(e+N)}$.

Thus contact preservation supplies a genuine generator-domain trial with a calibrated cubic coupling. It does not supply an order-one critical response, a derivative of a limiting time correlation, or the stationary KPZ profile. The remaining task is dynamical cancellation in the filtered Yangian residual, beyond its known spatial cutoff norm.

The subsequent [residual-feedback construction](area-residual-feedback.md) supplies a bounded temporal corrector whose force does have cubic order. Its contact acquires a specific mixed residual-feedback term, which is not controlled by the static orthogonality (17b). This moves the missing estimate from force size to dynamical contact retention; it does not establish an order-one critical spin deficit.
