# Logarithmic Fejér control of the actual time-averaged current

Date: 2026-11-01. Status: analytic spatial covariance and joint low-momentum response bound for the selected stationary Ishimori flow, not independently reviewed. No numerical computation was performed.

The actual time-averaged current has a quantitative spatial covariance bound. Its zero-momentum Fejér averages grow at most logarithmically with the averaging length, uniformly over averaging times at least one. This does not prove the bounded Fejér constant required by the current-spectrum attempt, but it improves the available statement from mere integrability of the spatial spectral density to a uniform logarithmic bound on local spectral mass.

For smooth physical spin packets, the same argument gives a full \(L^2\) increment estimate of order \(T^2N^{-2}\log N\), without the additional fractional-moment remainder in the earlier compensated-source estimate. The result concerns the sequential-chain lattice coordinate \(j\). The continuous physical-noise coordinate is not substituted for it.

## Actual current and the remaining criterion

Fix the clock \(\kappa>0\), and write

\[
A n_j=\kappa(g_j-g_{j-1}),
\qquad
g_j=\frac{n_j\times n_{j+1}}{1+n_j\cdot n_{j+1}},
\qquad U_t=e^{tA}.
\tag{1}
\]

For one Cartesian component, let

\[
I_{h,j}=\int_0^hU_tg_j^z\,dt,
\qquad R_{h,j}=I_{h,j}/h,\qquad h>0.
\tag{2}
\]

These are actual time integrals of the selected flow. The [integrated-current theorem](regularized-current-resolvent.md) constructs \(I_{h,j}\in L^2\). Its tail proof also gives \(I_{h,j}\in L^r\) for every \(r<4\), as extracted in [the positive cross-current response](cross-current-positive-response.md). In particular

\[
\|I_{h,0}\|_3\leq C_\kappa h^{1/2}\log(e+h)^{1/4},
\qquad h\geq1,
\tag{3}
\]

with a locally uniform finite bound for \(0<h\leq1\).

The Owner-supplied [current-spectrum attempt](../input/README.md) identifies the missing condition
\[
K_h=\sup_{n\geq1}
n\left\|\frac1n\sum_{j=1}^nR_{h,j}\right\|_2^2<\infty
\]
for one fixed \(h>0\). Define its finite-length version, allowing a modulation,

\[
K_{h,n}(k_0)=
n\left\|\frac1n\sum_{j=1}^n e^{-ik_0j}R_{h,j}\right\|_2^2.
\tag{4}
\]

The result here is

\[
\boxed{
\sup_{k_0\in[-\pi,\pi]}K_{h,n}(k_0)
\leq C_\kappa\left[
\log(e+n)+\|R_{h,0}\|_3
\right].
}
\tag{5}
\]

Consequently
\[
\boxed{
\sup_{h\geq1}\sup_{k_0}K_{h,n}(k_0)
\leq C_\kappa\log(e+n).
}
\tag{6}
\]

The constants at fixed \(h\) are finite. No limit or uniformity as \(h\downarrow0\) is asserted in (6).

## Static truncation estimate

The current has the exact radial tail
\[
\mathbb P(|g_j|>R)=\frac1{1+R^2}.
\]
For \(R\geq1\), set
\[
g_j^{[R]}=g_j^z\mathbf1_{\{|g_j|\leq R\}},
\qquad
g_j^{>R}=g_j^z-g_j^{[R]}.
\tag{7}
\]

Both pieces are centered. The even bonds form one independent family and the odd bonds another. This retains the dependence of adjacent currents rather than declaring all currents independent. The tail law gives

\[
\mathbb E|g_j^{[R]}|^2\leq C\log(e+R),
\quad
\mathbb E|g_j^{[R]}|^3\leq CR,
\quad
\mathbb E|g_j^{>R}|^{3/2}\leq CR^{-1/2}.
\tag{8}
\]

Apply the independent centered-sum inequalities separately to the two parity classes. For arbitrary finite complex coefficients \(b_j\),

\[
\boxed{
\left\|\sum_j b_jg_j^{[R]}\right\|_2
\leq C\sqrt{\log(e+R)}\,\|b\|_{\ell^2},
}
\tag{9}
\]

\[
\boxed{
\left\|\sum_jb_jg_j^{[R]}\right\|_3
\leq C\left[
\sqrt{\log(e+R)}\,\|b\|_{\ell^2}
+R^{1/3}\|b\|_{\ell^3}\right],
}
\tag{10}
\]

\[
\boxed{
\left\|\sum_jb_jg_j^{>R}\right\|_{3/2}
\leq C R^{-1/3}\|b\|_{\ell^{3/2}}.
}
\tag{11}
\]

The \(L^3\) estimate is the centered Rosenthal bound, and the \(L^{3/2}\) estimate follows by iterating the elementary centered-sum inequality for powers below two. The same bounds hold after applying \(U_t\), since it is an \(L^p\) isometry and commutes with lattice shifts. Averaging over a finite time interval preserves the bounds by Minkowski.

## Proof of logarithmic Fejér growth

For coefficients \(b_j=n^{-1}e^{-ik_0j}\mathbf1_{1\leq j\leq n}\), decompose

\[
X_n=\sum_jb_jR_{h,j}=Y_{n,R}+E_{n,R},
\]

\[
Y_{n,R}=\frac1h\int_0^hU_t\sum_jb_jg_j^{[R]}\,dt,
\qquad
E_{n,R}=\frac1h\int_0^hU_t\sum_jb_jg_j^{>R}\,dt.
\tag{12}
\]

The identities initially hold in \(L^{3/2}\); all terms used in the following interpolation belong to the specified higher spaces. Choose \(R=n^2\). Equations (9)–(11) give

\[
\|Y_{n,n^2}\|_2^2\leq C\frac{\log(e+n)}n,
\qquad
\|Y_{n,n^2}\|_3\leq C,
\qquad
\|E_{n,n^2}\|_{3/2}\leq\frac Cn.
\tag{13}
\]

The second bound uses
\(R^{1/3}\|b\|_{\ell^3}=n^{2/3}n^{-2/3}=1\).
The actual untruncated sum has
\[
\|X_n\|_3\leq\sum_j|b_j|\|R_{h,j}\|_3=\|R_{h,0}\|_3.
\]
Hence
\[
\|E_{n,n^2}\|_3\leq C+\|R_{h,0}\|_3.
\]

Interpolate between \(L^{3/2}\) and \(L^3\):

\[
\boxed{
\|E_{n,n^2}\|_2^2
\leq\|E_{n,n^2}\|_{3/2}\|E_{n,n^2}\|_3
\leq\frac Cn[1+\|R_{h,0}\|_3].
}
\tag{14}
\]

Combining (13)–(14) proves (5). Equation (3) implies (6). The proof is uniform in the modulation \(k_0\), since all coefficient norms used above are independent of it.

The discarded instantaneous current was never assumed square integrable. Its time average acquires the required \(L^2\) control through the actual untruncated \(L^3\) current integral and interpolation.

## Spatial spectral consequence

Let \(\mu_h\) be the spatial spectral measure of \(R_{h,0}\), with lattice Fourier measure convention \(dk/(2\pi)\). Then

\[
K_{h,n}(k_0)=
\int_{-\pi}^{\pi}
\frac1n\left|\sum_{j=1}^ne^{i(k-k_0)j}\right|^2\mu_h(dk).
\tag{15}
\]

The Fejér kernel in this display is at least \(c n\) on
\(|k-k_0|\leq c'/n\). Equations (5)–(6) therefore imply

\[
\boxed{
\mu_h(\{|k-k_0|\leq\varepsilon\})
\leq C_\kappa\varepsilon
\left[\log(e/\varepsilon)+\|R_{h,0}\|_3\right],
\qquad 0<\varepsilon\leq1,
}
\tag{16}
\]

uniformly in the interval center, with the circle interpretation near an endpoint.

The cache's exact continuity identity gives its density away from zero:

\[
\rho_h(k)=
\frac{2[1-\operatorname{Re}F(k,h)]}
{3\kappa^2h^2|1-e^{ik}|^2}.
\tag{17}
\]

There is no spatial invariant atom because the current average is a centered factor of the ergodic iid shift. Thus (16), at zero momentum, is an actual averaged small-\(k\) estimate:

\[
\boxed{
\int_{|k|\leq\varepsilon}
\frac{1-\operatorname{Re}F(k,h)}{|1-e^{ik}|^2}\,
\frac{dk}{2\pi}
\leq C_\kappa h^2\varepsilon
\left[\log(e/\varepsilon)+\|R_{h,0}\|_3\right].
}
\tag{18}
\]

It does not imply a pointwise bound on \(\rho_h\), a bounded Fejér constant, or an asymptotic logarithmic spatial tail.

## Fractional spatial primitive

Let \(\mathcal S\) be the unitary one-site shift on the actual spin probability space and put
\[
\mathcal L_{\rm sp}=|I-\mathcal S|.
\]
There is no invariant component in \(R_{h,0}\). Integrating the positive local-mass bound (16) over dyadic shells therefore gives

\[
\boxed{
\mathcal L_{\rm sp}^{-\alpha}R_{h,0}\in L^2
\qquad\text{for every }0<\alpha<\frac12.
}
\tag{18a}
\]

For example, integration by parts against
\(\mu_h(\{|k|\leq\varepsilon\})\) bounds the low-frequency part of its squared norm by
\[
C_\kappa\left[
(1-2\alpha)^{-2}
+(1-2\alpha)^{-1}\|R_{h,0}\|_3
\right].
\]
The contribution away from zero is bounded by a constant times \(\|R_{h,0}\|_2^2\). In particular these fractional inverse norms are bounded uniformly over \(h\geq1\), for each fixed \(\alpha<1/2\).

Continuity gives
\[
U_hn_0^z-n_0^z
=\kappa h(I-\mathcal S^{-1})R_{h,0}.
\]
The phase of the shift multiplier has modulus one, so

\[
\boxed{
\left\|
\mathcal L_{\rm sp}^{-1-\alpha}(U_hn_0^z-n_0^z)
\right\|_2
=\kappa h
\|\mathcal L_{\rm sp}^{-\alpha}R_{h,0}\|_2
<\infty,
\qquad \alpha<\frac12.
}
\tag{18b}
\]

Thus the actual spin increment has a positive fractional spatial primitive of every order below \(3/2\). These are statements about Hilbert-space spectral measures. They are not claims about absolute spatial moments of the possibly signed spin covariance.

## Smooth spin packet

There is a direct packet version that avoids replacing (16) by an unjustified pointwise density estimate. Let \(f\) be a Schwartz profile and put

\[
S_N(f)=N^{-1/2}\sum_jf(j/N)n_j^z,
\qquad
b_{N,j}=N^{-1/2}[f(j/N)-f((j+1)/N)].
\tag{19}
\]

The coefficient norms obey

\[
\|b_N\|_{\ell^1}\leq C_fN^{-1/2},\quad
\|b_N\|_{\ell^{3/2}}\leq C_fN^{-5/6},\quad
\|b_N\|_{\ell^2}\leq C_fN^{-1},\quad
\|b_N\|_{\ell^3}\leq C_fN^{-7/6}.
\tag{20}
\]

Repeat the truncation proof with \(R=N^2\). The truncated time average has squared \(L^2\) norm at most
\(C_fN^{-2}\log(e+N)\) and \(L^3\) norm at most \(C_fN^{-1/2}\). Its tail has \(L^{3/2}\) norm at most \(C_fN^{-3/2}\). The untruncated packet average has \(L^3\) norm at most \(C_fN^{-1/2}\|R_{h,0}\|_3\). Interpolation therefore gives

\[
\left\|\sum_jb_{N,j}R_{h,j}\right\|_2^2
\leq C_fN^{-2}
\left[\log(e+N)+\|R_{h,0}\|_3\right].
\]

Use the actual continuity equation to conclude

\[
\boxed{
\|U_hS_N(f)-S_N(f)\|_2^2
\leq C_{f,\kappa}\frac{h^2}{N^2}
\left[\log(e+N)+\|R_{h,0}\|_3\right].
}
\tag{21}
\]

For \(h\geq1\), this simplifies to

\[
\boxed{
\|U_hS_N(f)-S_N(f)\|_2^2
\leq C_{f,\kappa}\frac{h^2\log(e+N)}{N^2}.
}
\tag{22}
\]

For comparison with the giant notation, \(N=\delta^{-2}\) turns this into a bound of order \(h^2\delta^4\log(e/\delta)\) on the actual physical-spin packet. It has no additional \(\delta^{28/9}h^{4/3}\) remainder.

## Joint low-frequency consequence

The positive spectral identity for a real packet gives

\[
\|S_N(f)\|_2^2
-z\operatorname{Re}\langle S_N(f),(z-A)^{-1}S_N(f)\rangle
=\frac z2\int_0^\infty e^{-zh}
\|U_hS_N(f)-S_N(f)\|_2^2\,dh.
\tag{23}
\]

In (21), the term \(h^2\|R_{h,0}\|_3\) is \(h\|I_{h,0}\|_3\). It is locally integrable at zero by the locally bounded third moment, and is at most
\(C h^{3/2}\log(e+h)^{1/4}\) for \(h\geq1\). Thus

\[
\boxed{
0\leq\|S_N(f)\|_2^2
-z\operatorname{Re}\langle S_N(f),(z-A)^{-1}S_N(f)\rangle
\leq
C_{f,\kappa}\frac{\log(e+N)}{N^2z^2},
\qquad 0<z\leq1.
}
\tag{24}
\]

The uniform norm bound can of course replace the right side when it is larger. The corresponding physical packet is frozen whenever
\[
z_NN/\sqrt{\log(e+N)}\longrightarrow\infty.
\]
This is still the nearly Euler outer scale, rather than the desired \(N^{3/2}\) time.

## What remains

The logarithm in (5) comes from the truncated instantaneous-current variance. The proof controls the time-averaged tail well enough to obtain the full spatial \(L^2\) bound, but estimates the retained truncated current by time-norm contraction. Removing the logarithm requires additional cancellation in that retained time-dependent spatial covariance.

Neither a faster point-current Hölder rate nor one-step Bäcklund localization alone supplies that cancellation. Iterating a finite-tail carrier approximation can destroy the iid input used in its contraction estimate; a quantitative locality statement for the complete actual time flow would need its own argument. No such statement is assumed here.

The bounded criterion \(K_h<\infty\) therefore remains open. Equations (5), (18), and (24) are the retained progress: actual spatial Fejér growth, an averaged small-momentum spin constraint, and a positive joint low-\(k\), low-\(z\) packet bound.
