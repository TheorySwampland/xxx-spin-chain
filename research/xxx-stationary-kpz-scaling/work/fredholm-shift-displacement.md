# Fredholm shift displacement

Date: 2026-11-15. Status: exact samplewise operator identities and an averaged trace-norm approximation, not independently reviewed. No numerical simulation or quadrature was performed. The stationary KPZ limit remains unresolved.

The scalar auxiliary-field operator in [the Gaussian Fredholm representation](gaussian-fredholm-source.md) has a uniform finite-shift displacement structure. Its sixth polynomial commutator has rank at most eighteen. More concretely, it is the sum of a scalar integrable kernel with numerator rank at most three and an operator admitting rank-$3N$ approximations with geometrically small trace-norm error. Both source families, their actual time multipliers, and the auxiliary field are retained.

There are also six exact phase-evolution identities, with rank-two time forcing and rank-one spatial forcing. Their right multiplication operators involve four different integer translates of the bare dispersion. They therefore do not give a closed finite-dimensional evolution of the averaged determinant.

## Exact Cauchy transform

Keep the fixed circles and angular measures of the Gaussian Fredholm note, with $|w|=c=1/4$ and $|q_\sigma|\leq\epsilon<c$. Write

\[
e(x)=\frac1{2x(x-1)},\qquad h(x)=\frac{x}{x-1},
\qquad b_{m,t}(x)=e^{-ite(x)}h(x)^m,
\]

\[
\Theta_s(w)=\frac{s w}{2}\kappa^{\mathbf1_{s=+1}-1}
b_{m,t}(w)V_{W_s}(w),
\qquad
\rho_\sigma(q)=q\kappa^\sigma b_{m,t}(q+\sigma)^{-1}V_{Q_\sigma}(q).
\tag{1}
\]

For each source circle define the actual dressed Cauchy transform

\[
F_\sigma(x)=\int\frac{\rho_\sigma(q)}{x-q}\,d\mu_\sigma(q).
\tag{2}
\]

It is holomorphic outside that source circle. Every argument below has the form $x=w-a$ with an integer $a$, so its distance from the source circle is at least $c-\epsilon>0$. No contour deformation or analytic continuation of a Gaussian sample is involved.

Put $C_a(w,q)=(w-a-q)^{-1}$ and

\[
c_0=-1,\qquad c_{-1}=c_1=\frac12.
\]

The two rational kernels have the exact partial fractions

\[
t_s(w,q+\sigma)=s\big[C_\sigma(w,q)-C_{\sigma-s}(w,q)\big],
\qquad
g(w'-q)=\sum_{b=-1}^{1}c_b C_b(w',q).
\tag{3}
\]

For $a\in\{\sigma,\sigma-s\}$ set $\tau_{s\sigma}(\sigma)=1$ and $\tau_{s\sigma}(\sigma-s)=-1$. Integration of two Cauchy factors gives

\[
\int\frac{\rho_\sigma(q)}{(x-q)(y-q)}\,d\mu_\sigma(q)
=\frac{F_\sigma(y)-F_\sigma(x)}{x-y}.
\]

Consequently the complete scalar kernel is

\[
\boxed{
L(w,w')=\sum_{s,\sigma}\sum_{a\in\{\sigma,\sigma-s\}}
\sum_{b=-1}^{1}
s\tau_{s\sigma}(a)c_b\Theta_s(w)
\frac{F_\sigma(w'-b)-F_\sigma(w-a)}{w-w'-(a-b)}.
}
\tag{4}
\]

This is a sum of twenty-four terms. Its shifts $\delta=a-b$ belong to $\{-2,-1,0,1,2,3\}$. For $\delta=0$, the quotient on the diagonal means $-F_\sigma'(w-a)$; its apparent pole is removable. For every nonzero shift, $|w-w'|\leq1/2<|\delta|$.

## Polynomial displacement rank

Let $X$ be multiplication by $w$ on the original circle, and define $\operatorname{ad}_X T=XT-TX$. Set

\[
P(z)=\prod_{\delta=-2}^{3}(z-\delta).
\tag{5}
\]

Multiplication of (4) by $P(w-w')$ removes every displayed denominator. Each resulting quotient $P(z)/(z-\delta)$ is a polynomial of degree five. The terms containing $F_\sigma(w'-b)$ have their left factors in the twelve-dimensional span

\[
\operatorname{span}\{\Theta_s(w)w^j:s=\pm1,\ 0\leq j\leq5\}.
\]

All remaining terms can be grouped by their six right factors $(w')^j$, $0\leq j\leq5$. Hence

\[
\boxed{\operatorname{rank}\big(P(\operatorname{ad}_X)L\big)\leq18.}
\tag{6}
\]

The rank bound is independent of $m,t,\kappa$ and the auxiliary sample. It is not a claim that $[X,L]$ has finite rank. Nonzero integer shifts survive in that first commutator.

## Rank-three integrable part and geometric correction

Let $L^{(0)}$ be the sum of the terms in (4) with $a=b$. Define

\[
G_s(w)=\sum_{\sigma=0}^{1}
\sum_{\substack{a\in\{\sigma,\sigma-s\}\\a\in\{-1,0,1\}}}
s\tau_{s\sigma}(a)c_a F_\sigma(w-a),
\qquad
H(w)=\sum_{s=\pm1}\Theta_s(w)G_s(w).
\tag{7}
\]

Then

\[
\boxed{
L^{(0)}(w,w')=
\frac{\Theta_+(w)G_+(w')+\Theta_-(w)G_-(w')-H(w)}{w-w'}.
}
\tag{8}
\]

Its numerator has rank at most three and vanishes on the diagonal. Equation (8) is the usual algebraic integrable-kernel form; it does not assert that $L^{(0)}$ is positive or self-adjoint.

For the other shifts, use

\[
\frac1{z-\delta}
=-\sum_{k=0}^{N-1}\frac{z^k}{\delta^{k+1}}
-\sum_{k=N}^{\infty}\frac{z^k}{\delta^{k+1}},
\qquad |z|\leq2c=\frac12,\quad \delta\ne0.
\tag{9}
\]

Let $R_N$ be the sum in (4) over $\delta\ne0$, with its denominator replaced by the first polynomial in (9). Grouping the left factors $\Theta_s(w)w^j$ and the right factors $(w')^j$ as in (6) gives

\[
\boxed{\operatorname{rank}R_N\leq3N.}
\tag{10}
\]

This bound is for the sum over all five nonzero shifts, rather than a separate bound multiplied by five.

The remainder has a direct trace-norm estimate. Set

\[
T_s=\|\Theta_s\|_{L^2(d\mu_W)},\qquad
M_\sigma=\int|\rho_\sigma(q)|\,d\mu_\sigma(q),\qquad
\eta_0=c-\epsilon.
\]

Then $|F_\sigma(w-a)|\leq M_\sigma/\eta_0$. For one term of degree $k$ in (9), expand $(w-w')^k$ by the binomial theorem. Its two numerator contributions are sums of rank-one kernels whose trace norms total at most

\[
\frac{2T_sM_\sigma}{\eta_0|\delta|^{k+1}}(2c)^k.
\]

Summing $k\geq N$, and then the finitely many terms in (4), proves an absolute constant $C$ such that

\[
\boxed{
\|L-L^{(0)}-R_N\|_1
\leq \frac{C\,2^{-N}}{c-\epsilon}
\sum_{s,\sigma}T_sM_\sigma.
}
\tag{11}
\]

This estimate needs only bounded samples on the original parameter intervals. The Gaussian construction gives finite second moments of each multiplier. Cauchy–Schwarz in probability and then the contour integrals therefore give, for $\kappa$ in any fixed compact neighborhood of one avoiding zero,

\[
\mathbb E[T_sM_\sigma]
\leq C_\epsilon e^{C_\epsilon|t|}D_\epsilon^m,
\qquad m\geq0,
\tag{12}
\]

where $D_\epsilon<\infty$ and the constants do not depend on $m,t,N$. Thus

\[
\boxed{
\mathbb E\|L-L^{(0)}-R_N\|_1
\leq C_\epsilon e^{C_\epsilon|t|+m\log D_\epsilon-N\log2}.
}
\tag{13}
\]

In particular a sufficiently large linear choice $N\geq A(1+|t|+m)+R$ makes this an exponentially small operator error in $N$. This is a trace-norm approximation of the actual random operator. It does not prove that the integration order which controls the physical correlation is linear in time.

There is also no automatic averaged determinant-error estimate from (13). The generic determinant continuity inequality introduces an exponential of a random trace norm, and its expectation is not controlled by (12). The source-alternant argument in the Gaussian Fredholm note must still be retained whenever determinants, their counting derivatives, and Gaussian expectations are combined.

More concretely, the truncation multiplies an individual $(a,b)$ Cauchy-convolution term by $1-[(w-w')/(a-b)]^N$. Expanding this factor introduces additional branch channels. Coincident source coordinates with different branch labels do not automatically produce identical determinant columns. Source analyticity survives, but the original pair of source alternants is no longer manifest. Even absolute Gaussian integrability of the separately isolated determinant of $I-L^{(0)}$ requires an additional proof. A different approximation which preserves both alternants and controls the complete determinant is established in [the source Taylor reduction](fredholm-source-taylor-reduction.md).

## Exact time and spatial evolution

Split only the second kernel in (3), so that

\[
L=\sum_{\sigma=0}^{1}\sum_{b=-1}^{1}L_{\sigma b},
\qquad
L_{\sigma b}(w,w')=
c_b\sum_s\Theta_s(w)
\int\frac{t_s(w,q+\sigma)\rho_\sigma(q)}{w'-b-q}\,d\mu_\sigma(q).
\tag{14}
\]

For $r=0,1$, introduce the source moment

\[
U_{\sigma,r}(w)
=\sum_s\Theta_s(w)
\int\frac{t_s(w,q+\sigma)\rho_\sigma(q)}{q+\sigma-r}\,d\mu_\sigma(q).
\tag{15}
\]

All denominators in (15) are nonzero on the source contours. They may enclose their poles, as the original phases do; no contour has been changed. Let $d=\sigma-b$. The identity

\[
\frac{e(q+\sigma)-e(w'+d)}{w'-b-q}
=\frac12\left[
\frac1{(q+\sigma-1)(w'+d-1)}
-\frac1{(q+\sigma)(w'+d)}\right]
\]

gives the exact evolution

\[
\boxed{
\partial_tL_{\sigma b}
=-i e(X)L_{\sigma b}+iL_{\sigma b}e(X+d)
+\frac{ic_b}{2}\left[
\frac{U_{\sigma,1}(w)}{w'+d-1}
-\frac{U_{\sigma,0}(w)}{w'+d}\right].
}
\tag{16}
\]

The last bracket is an operator of rank at most two. All operators and source moments on its right side are evaluated at the same $m,t,\kappa$ and auxiliary sample.

Likewise, because $h(z)^{-1}=1-z^{-1}$,

\[
\frac{h(q+\sigma)^{-1}-h(w'+d)^{-1}}{w'-b-q}
=-\frac1{(q+\sigma)(w'+d)}.
\]

The exact one-step spatial relation is

\[
\boxed{
L_{\sigma b}(m+1,t)
=h(X)L_{\sigma b}(m,t)h(X+d)^{-1}
-c_b\frac{h(w)U_{\sigma,0}(w;m,t)}{w'+d}.
}
\tag{17}
\]

Its last term has rank at most one. Multiplication by all displayed rational functions is bounded on the fixed $w$ circle.

## Limit of the reduction

The six components in (14) have $d\in\{-1,0,1,2\}$. Only the two choices $(\sigma,b)=(0,0)$ and $(1,1)$ have $d=0$. Accordingly (16) is not one common commutator plus finite-rank forcing, and (17) is not one common similarity transformation plus a finite-rank update of $L$. Summing the six identities preserves nontrivial translated-dispersion terms.

Equations (6), (8), (13), (16), and (17) provide a finite-shift operator structure and a controlled approximation which were not supplied by the generic Fredholm derivative formula. They leave two connected tasks: control the source-preserving determinant under this approximation and analyze the coupled translated phases with their unchanged Gaussian expectation. No closed resolvent system, uniform boundedness of the averaged spin response, or stationary KPZ limiting kernel is established here.
