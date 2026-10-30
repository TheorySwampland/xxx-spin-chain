# A finite-window transport bound

Date: 2026-10-29. Status: exact spectral comparison and consequence of the microscopic current lower bound, not independently reviewed. No numerical calculation was performed.

The divergent Abel current response has a finite-time consequence stronger than a subsequential statement: the second moment averaged over every sufficiently late dyadic time interval grows faster than linearly. Explicitly,

\[
\boxed{
\lim_{T\to\infty}\frac1{T^2}\int_T^{2T}M_2(t)\,dt=+\infty,
\qquad M_2(t)=4\sum_xx^2C(x,t).
}
\tag{1}
\]

No pointwise lower bound or transport exponent follows. The argument uses positivity of the current spectral measure, rather than positivity of the signed spatial correlation.

## Current spectral measure

In the zero-momentum tracial susceptibility Hilbert space, let $\mu$ be the spectral measure of the physical spin current $j$ under the Liouvillian. Its mass is $\|j\|_0^2=1/8$, and tracial time-reversal symmetry makes it even. The [exact current identity](exact-structure.md) gives

\[
G(t)=\int_{\mathbb R}\cos(\omega t)\,\mu(d\omega),
\qquad
\widetilde G(z)=\int_{\mathbb R}\frac{z}{z^2+\omega^2}\,\mu(d\omega),
\tag{2}
\]

\[
M_2(t)=8\int_{\mathbb R}\frac{1-\cos(\omega t)}{\omega^2}\,\mu(d\omega).
\tag{3}
\]

The integrand at $\omega=0$ is defined by continuity as $t^2/2$. Equation (3) follows either by integrating $M_2''=8G$ twice or from the squared norm of the time-integrated current. It implies $0\leq M_2(t)\leq t^2/2$ even though $C(x,t)$ need not be nonnegative.

## A comparison on one late time window

Set

\[
K(u)=\frac{1-(\sin(2u)-\sin u)/u}{u^2},
\qquad K(0)=\frac76.
\]

Integrating (3) over $[T,2T]$ gives the exact formula

\[
\frac1T\int_T^{2T}M_2(t)\,dt
=8T^2\int K(\omega T)\,\mu(d\omega).
\tag{4}
\]

The kernel is strictly positive. More quantitatively, put $\delta=1-2\sin(1/2)>0$. Then

\[
\boxed{
\frac{\delta}{1+u^2}\leq K(u)
\leq\frac{19}{6(1+u^2)}
}\qquad(u\in\mathbb R).
\tag{5}
\]

For the lower bound when $|u|\leq1$, write its numerator as $\int_1^2[1-\cos(su)]\,ds$. The inequality $1-\cos y\geq y^2/2-y^4/24$ for $|y|\leq2$ yields

\[
K(u)\geq\frac76-\frac{31}{120}u^2\geq\frac{109}{120}>\delta.
\]

For $|u|\geq1$, the identity

\[
\frac{\sin(2u)-\sin u}{u}
=\cos(3u/2)\frac{\sin(u/2)}{u/2}
\]

gives a numerator at least $\delta$. Here $|\sin x/x|\leq2\sin(1/2)$ for $|x|\geq1/2$: $\sin x/x$ decreases on $[1/2,\pi]$, and for $|x|\geq\pi$ the absolute value is at most $1/\pi$. Hence $K(u)\geq\delta/u^2$, proving the lower bound in (5).

For the upper bound, $1-\cos(su)\leq s^2u^2/2$ and $1-\cos(su)\leq2$ give $K(u)\leq\min\{7/6,2/u^2\}$. Multiplication by $1+u^2$ has maximum $19/6$ at the crossing $u^2=12/7$.

Combining (2), (4), and (5) proves

\[
\boxed{
8\delta\,T\widetilde G(1/T)
\leq\frac1T\int_T^{2T}M_2(t)\,dt
\leq\frac{76}{3}T\widetilde G(1/T).
}
\tag{6}
\]

Thus the Abel current response and this dyadic second-moment average are comparable at the corresponding time scale, with absolute constants and no regular-variation assumption.

## Consequence and limit

The [charge-product construction](conserved-charge-dressing.md) proves $\widetilde G(z)\to\infty$ as $z\downarrow0$. The lower inequality in (6) proves (1). In particular every sufficiently late dyadic interval contains times for which $M_2(t)/t$ is arbitrarily large.

The [quantitative charge-locality construction](charge-locality-rate.md) now supplies $\widetilde G(z)\geq c_*\log(1/z)$ for all sufficiently small $z$, where $c_*=1/(98304\log2)$. Therefore

\[
\frac1T\int_T^{2T}M_2(t)\,dt\geq8\delta c_* T\log T
\tag{7}
\]

for all sufficiently large $T$, and $\limsup_{t\to\infty}M_2(t)/(t\log t)>0$. The constants are conservative bounds rather than transport coefficients.

The time average is essential to this comparison. The pointwise spectral kernel $(1-\cos u)/u^2$ has infinitely many zeros, so it cannot uniformly dominate $(1+u^2)^{-1}$. Removing the average requires more information on the current spectral distribution. Nor does any moment bound alone determine the Schwartz-test scaling profile in [the original question](../input/98-xxx-stationary-kpz-scaling.md).
