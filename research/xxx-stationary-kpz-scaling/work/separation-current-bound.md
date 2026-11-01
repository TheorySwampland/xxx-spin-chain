# Bounds on the variance of separated integrated currents

Date: 2026-11-01. Status: analytic microscopic bounds, not independently reviewed. No numerical computation was performed.

The [anchored-current profile criterion](anchored-current-profile.md) identifies a separation-dependent variance that is equivalent to the requested spin profile. The existing finite-momentum current estimates give unconditional upper and lower bounds on this actual variance, with the two bonds evaluated in the same quantum evolution. They also give power bounds on the first signed spatial moment, beyond its exact nonnegativity.

In Pauli-current normalization, put

\[
I_x(t)=2\int_0^t\alpha_s(j_x)\,ds,
\qquad
D_n(t)=\tau[(I_n(t)-I_0(t))^2],
\qquad
M_1(t)=\tau[I_0(t)^2].
\tag{1}
\]

Here $M_1(t)=4\sum_x|x|C(x,t)$ by the exact continuity identity. There are positive absolute constants such that, for $t,T$ sufficiently large,

\[
\boxed{M_1(t)\leq Ct^{6/7},\qquad
D_n(t)\leq C\min\{|n|,t^{6/7}\},}
\tag{2}
\]

\[
\boxed{
\frac1T\int_T^{2T}M_1(t)\,dt
\geq cT^{2/9}[\log T]^{-2/9}.}
\tag{3}
\]

For every nonzero integer $n$, the lower bound retains separation:

\[
\boxed{
\frac1T\int_T^{2T}D_n(t)\,dt
\geq c\left[
\frac{\min\{|n|,\ell_T\}}
{\log(e+\min\{|n|,\ell_T\})}
\right]^{1/4},
\qquad
\ell_T\asymp T^{8/9}[\log T]^{1/9}.
}
\tag{4}
\]

The lower bounds are averages on every late dyadic window, not pointwise-in-time assertions. The scale $\ell_T$ and the exponents in these inequalities describe proved envelopes, not an alternative transport law. They remain far from the order-$t^{2/3}$ variance at separation $n\asymp t^{2/3}$ required by the conjecture.

## Positive shared-history representation

Let

\[
F(k,t)=4\sum_xC(x,t)e^{-ikx},\qquad
\lambda(k)=4\sin^2(k/2).
\]

The physical one-spin compression gives $F(k,t)\in[-1,1]$. Continuity and the spatial spectral measure of the actual integrated current give the exact formulas

\[
\boxed{
M_1(t)=\frac1\pi\int_{-\pi}^{\pi}
\frac{1-F(k,t)}{\lambda(k)}\,dk,
}
\tag{5}
\]

\[
\boxed{
D_n(t)=\frac2\pi\int_{-\pi}^{\pi}
(1-\cos(nk))\frac{1-F(k,t)}{\lambda(k)}\,dk.
}
\tag{6}
\]

Both integrands are nonnegative. Equation (6) retains the cross term $\tau[I_n(t)I_0(t)]$; it is not obtained by replacing the two currents by independent copies. The source in (1) is also the interval-density change $Q_n-\alpha_t(Q_n)$, which gives

\[
D_n(t)\leq4|n|,
\qquad D_n(t)\leq4M_1(t).
\tag{7}
\]

These facts do not require $C(x,t)\geq0$.

## Pointwise upper bound

The [iterated current gauge](iterated-current-gauge.md) proves, uniformly on the full momentum circle,

\[
0\leq1-F(k,t)\leq
\min\{2,C\lambda(k)t^{12/7}\}.
\tag{8}
\]

Set $R_t=t^{6/7}$. On $[-\pi,\pi]$, $\lambda(k)$ is bounded below by a positive multiple of $k^2$. Substitution in (5), split at $|k|=R_t^{-1}$, gives

\[
M_1(t)\leq C\left[
R_t^2\int_0^{R_t^{-1}}dk+
\int_{R_t^{-1}}^\pi\frac{dk}{k^2}
\right]\leq CR_t.
\tag{9}
\]

Combining (9) with the two exact bounds (7) proves (2). In the original current convention this yields

\[
\tau\!\left[\left(\int_0^t\alpha_s(j_0)\,ds\right)^2\right]
\leq Ct^{6/7}.
\tag{10}
\]

The point-current variance is thus sublinear under the existing microscopic estimates. This conclusion is distinct from the earlier subballistic second-spatial-moment bound: it uses the full momentum-uniform deficit, not a positivity assumption on the signed spatial correlation.

## Lower bound from the exact projected memory

Write $R(k,z)=\int_0^\infty e^{-zt}F(k,t)\,dt$. The [finite-momentum slow-gauge construction](finite-momentum-slow-gauge.md) gives, for $0<k<k_0$ and $z>0$,

\[
\mathcal K(k,z)\geq
c\frac{zk}{z^2+k^{9/4}[\log(1/k)]^{1/4}},
\qquad
R(k,z)=\frac1{z+\lambda(k)\mathcal K(k,z)}.
\tag{11}
\]

The scalar Schur complement is increasing in the positive memory. Shrinking $k_0$ if needed, using $\lambda(k)\asymp k^2$ and $k^3\leq k^{9/4}[\log(1/k)]^{1/4}$, gives the joint estimate

\[
\boxed{
1-zR(k,z)\geq
c\frac{k^3}{z^2+k^{9/4}[\log(1/k)]^{1/4}}.
}
\tag{12}
\]

This uses the full projected memory; no unprojected-current replacement is made.

The positive temporal spectral measure of $F(k,t)$ turns (12) into a late-window bound. Its window multiplier is

\[
h(u)=1-\frac{\sin(2u)-\sin u}{u}.
\]

The value at zero is continuous. This nonnegative function is bounded above and below by positive multiples of $u^2/(1+u^2)$: it behaves as $7u^2/6$ near zero, is strictly positive away from zero, and tends to one at infinity. Therefore

\[
\boxed{
\frac1T\int_T^{2T}[1-F(k,t)]\,dt
\geq c\frac{k^3}{T^{-2}+k^{9/4}[\log(1/k)]^{1/4}}.
}
\tag{13}
\]

Combining this positive estimate with (5)–(6) yields the more informative integral envelopes

\[
\boxed{
\frac1T\int_T^{2T}M_1(t)\,dt
\geq c\int_0^{k_0}
\frac{k\,dk}{T^{-2}+k^{9/4}[\log(1/k)]^{1/4}},
}
\tag{14}
\]

\[
\boxed{
\frac1T\int_T^{2T}D_n(t)\,dt
\geq c\int_0^{k_0}
\frac{(1-\cos(nk))k\,dk}
{T^{-2}+k^{9/4}[\log(1/k)]^{1/4}}.
}
\tag{15}
\]

Tonelli's theorem is applicable throughout because all spectral integrands are nonnegative. No Tauberian inference from a Laplace bound to a pointwise time law is used.

## Separation-dependent crossover in the lower envelope

For sufficiently large $T$, let $q_T\in(0,k_0/4)$ be the small solution of

\[
T^{-2}=q_T^{9/4}[\log(1/q_T)]^{1/4},
\qquad \ell_T=q_T^{-1}.
\tag{16}
\]

The defining function is increasing in this small interval. Elementary logarithmic comparison gives

\[
\ell_T\asymp T^{8/9}[\log T]^{1/9},
\qquad
\left[\frac{\ell_T}{\log\ell_T}\right]^{1/4}
\asymp T^{2/9}[\log T]^{-2/9}.
\tag{17}
\]

For $|n|$ sufficiently large, choose $q=\max\{q_T,|n|^{-1}\}$, so $q<k_0/2$. On the band $[q,2q]$, the logarithms are comparable and the denominator in (15) is at most $Cq^{9/4}[\log(1/q)]^{1/4}$. Also $|n|q\geq1$, and

\[
\int_q^{2q}(1-\cos(nk))\,dk\geq c q
\tag{18}
\]

uniformly in that range. To verify (18), rescale the interval to $[1,2]$. The integral is strictly positive for every nonzero rescaled frequency, has a positive minimum on a fixed compact frequency interval bounded away from zero, and tends to one at large frequency.

Restricting (15) to that band consequently gives

\[
\frac1T\int_T^{2T}D_n(t)\,dt
\geq cq^{-1/4}[\log(1/q)]^{-1/4}.
\tag{19}
\]

This is (4) for large $|n|$. For the remaining finitely many nonzero separations, use one fixed sufficiently small momentum band in (15), on which its integral is strictly positive for each such $n$, and decrease the universal constant. The bound then holds for every integer $n\ne0$, with a common sufficiently large $T$ threshold.

Restricting (14) to $[q_T,2q_T]$ proves (3). Equivalently, the lower envelope has amplitude of order $[\ell_T/\log\ell_T]^{1/4}$ when the bond separation reaches $\ell_T$. This is a weak relaxation bound on a long spatial scale, not an assertion that the physical profile spreads on $\ell_T$.

## Relation to the KPZ-scale observable

At the proposed separation $n\asymp T^{2/3}$, one has $|n|\ll\ell_T$, and (4) gives only

\[
\frac1T\int_T^{2T}D_n(t)\,dt
\geq cT^{1/6}[\log T]^{-1/4}.
\tag{20}
\]

The upper bound in (2) is $CT^{2/3}$ in this range. The conjectured nonzero anchored profile would require order-$T^{2/3}$ variance with the precise separation dependence from [the profile criterion](anchored-current-profile.md), while the proved lower bound is much smaller. Thus these results show actual nonzero relaxation and a sublinear point-current upper bound, but do not prove order-one broadening on the target scale.

The microscopic first signed moment is now confined, in different time senses, by

\[
cT^{2/9}[\log T]^{-2/9}
\leq\frac1T\int_T^{2T}M_1(t)\,dt
\leq CT^{6/7}.
\tag{21}
\]

Improving the lower integral (15) to order $T^{2/3}$ on $n\asymp T^{2/3}$ requires a genuinely stronger joint momentum-frequency response. Improving a single zero-momentum current exponent, or independently estimating the two point currents and dropping their covariance, would not supply that separation profile.

## Local current spectral response

The same bounds identify a microscopic low-frequency interval for the current at a single physical bond. Define

\[
g_{\rm loc}(t)=\tau(\alpha_t(j_0)j_0),
\qquad
\widetilde g_{\rm loc}(z)=\int_0^\infty e^{-zt}g_{\rm loc}(t)\,dt.
\]

This differs from the translation-summed current response $\widetilde G$. Its positive temporal spectral measure is denoted by $\mu_{\rm loc}$. Since $M_1''=8g_{\rm loc}$ with zero initial value and derivative,

\[
\boxed{
8\widetilde g_{\rm loc}(z)
=z^2\int_0^\infty e^{-zt}M_1(t)\,dt
=\frac z\pi\int_{-\pi}^{\pi}
\frac{\mathcal K(k,z)}{z+\lambda(k)\mathcal K(k,z)}\,dk.
}
\tag{22}
\]

The last identity follows from (5) and the exact density Schur complement. It is a positive momentum integral of the full projected memory, not its value at zero momentum.

For the lower bound in (22), restrict the time integral to $[z^{-1},2z^{-1}]$ and apply (3); the exponential weight is then bounded below by $e^{-2}$. For the upper bound, integrate (2) against the exponential. This proves

\[
\boxed{
cz^{7/9}[\log(1/z)]^{-2/9}
\leq\widetilde g_{\rm loc}(z)
\leq Cz^{1/7},\qquad z\downarrow0.
}
\tag{23}
\]

In particular this local Abel response tends to zero. Its positivity does not mean that the real-time local current correlation is nonnegative. The spectral representation and the lower bound $z/(z^2+\omega^2)\geq(2z)^{-1}$ on $|\omega|\leq z$ also give

\[
\boxed{\mu_{\rm loc}([-z,z])\leq Cz^{8/7}.}
\tag{24}
\]

These are statements about a fixed-bond current source. They do not replace the different bounds on the uniform current or determine a stationary spin profile.
