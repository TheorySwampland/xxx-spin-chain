# Angular logarithmic cusp and its exact Sobolev threshold

Date: 2026-11-15. Status: analytic Fourier estimate for a local model, not independently reviewed. No numerical computation was performed.

A nonconstant angular coefficient changes the logarithmic Sobolev threshold of an inverse-logarithmic cusp in two transverse dimensions. The model $\cos(2\theta)/\log(1/r)$ belongs to $H^1(\log D)^\beta$ exactly when $\beta<1/2$. The radial model belongs to that space exactly when $\beta<3/2$. These are statements about the explicit local models below. A pointwise leading asymptotic for a dynamical resolvent, without suitable control of its remainder, does not establish the corresponding endpoint regularity of that resolvent.

## Model and convention

Choose a radial $\chi\in C_c^\infty(\mathbb R^2)$ supported in $r<e^{-2}$ and equal to one near $r=0$. Define, with value zero at the origin,

\[
f_0(r,\theta)=\frac{\chi(r)}{\log(1/r)},
\qquad
f_2(r,\theta)=\frac{\chi(r)\cos(2\theta)}{\log(1/r)}.
\tag{1}
\]

Use the Fourier convention $\widehat f(\xi)=\int_{\mathbb R^2}e^{-ix\cdot\xi}f(x)\,dx$, and write $\xi=\rho(\cos\phi,\sin\phi)$. Define

\[
\|f\|_{H^{1,\beta}}^2
=\int_{\mathbb R^2}(1+|\xi|^2)
[\log(e+|\xi|)]^{2\beta}|\widehat f(\xi)|^2\,d\xi.
\tag{2}
\]

Multiplicative Fourier normalization constants do not affect membership. Equation (2) specifies exactly what is meant here by $H^1(\log D)^\beta$.

## Homogeneous Fourier coefficient

For integer $m\geq0$, the Fourier transform of the homogeneous angular mode $r^t e^{im\theta}$, restricted to $\rho>0$, is

\[
\widehat{r^t e^{im\theta}}(\rho,\phi)
=2\pi(-i)^m e^{im\phi}C_m(t)\rho^{-2-t},
\qquad
C_m(t)=2^{1+t}
\frac{\Gamma((m+t+2)/2)}{\Gamma((m-t)/2)}.
\tag{3}
\]

The identity is interpreted in tempered distributions. Angular integration first gives a Bessel function. Its radial Mellin integral is [DLMF 10.22.43](https://dlmf.nist.gov/10.22.E43), initially in its convergence strip; distributional continuation gives (3). For the range $0\leq t\leq1/2$ used below, the original homogeneous functions are locally integrable and polynomially bounded. At $m=t=0$ the Fourier transform has a term supported at zero; (3) correctly gives zero away from zero.

The two coefficients needed here obey

\[
\boxed{C_0(t)=-t+O(t^2),\qquad C_2(t)=2+O(t).}
\tag{4}
\]

The zero in the radial coefficient is the essential distinction. At $t=0$, the radial homogeneous function is constant and produces no nonzero-frequency tail, whereas $e^{2i\theta}$ remains singular at the origin.

Multiplication by the cutoff leaves the leading large-frequency expression in (3) unchanged:

\[
\widehat{\chi r^t e^{im\theta}}
=2\pi(-i)^m e^{im\phi}C_m(t)\rho^{-2-t}
+O_N(\rho^{-N}),
\tag{5}
\]

uniformly for $t\in[0,1/2]$, for each fixed $m$ and any prescribed $N$. To justify this remainder, subtract the uncut homogeneous distribution. The difference is smooth near zero and outside the origin. Derivatives of order $k>t+2$ are integrable at infinity. Repeated Laplacians therefore give arbitrarily rapid decay away from zero, with constants uniform on the compact $t$ interval. Terms supported at Fourier frequency zero do not enter (5).

## Mellin representation of the cusp

For $0<r<1$ and $T=1/2$,

\[
\frac1{\log(1/r)}
=\int_0^T r^t\,dt+\frac{r^T}{\log(1/r)}.
\tag{6}
\]

The cutoff remainder $\chi(r)r^T e^{im\theta}/\log(1/r)$ has Fourier transform $O(\rho^{-2-T})$. One direct bound uses dyadic annuli of radius $R$. Its $k$th derivatives on an annulus are bounded by $C_kR^{T-k}$, so that annulus contributes at most

\[
C_NR^{T+2}(1+\rho R)^{-N}.
\]

Summing separately over $R\leq\rho^{-1}$ and $R>\rho^{-1}$, with $N>T+2$, proves the claimed bound. The smooth outer cutoff contributes only rapid decay.

Insert (5) into the finite integral in (6). With $L=\log\rho$, equation (4) gives

\[
\int_0^T e^{-Lt}C_0(t)\,dt
=-L^{-2}+O(L^{-3}),
\qquad
\int_0^T e^{-Lt}C_2(t)\,dt
=2L^{-1}+O(L^{-2}).
\tag{7}
\]

Taking the real part for the second angular mode proves the exact leading tails

\[
\boxed{
\widehat f_0(\rho,\phi)
=-\frac{2\pi}{\rho^2(\log\rho)^2}
+O\!\left(\frac1{\rho^2(\log\rho)^3}\right),
}
\tag{8}
\]

\[
\boxed{
\widehat f_2(\rho,\phi)
=-\frac{4\pi\cos(2\phi)}{\rho^2\log\rho}
+O\!\left(\frac1{\rho^2(\log\rho)^2}\right).
}
\tag{9}
\]

The error bounds are uniform in $\phi$. More precisely, the second transform has exactly the angular factor $\cos(2\phi)$ because the cutoff is radial. The polynomially small remainder from (6) is smaller than each displayed logarithmic error.

## Sharp endpoint

After angular integration, the large-frequency part of (2) is comparable to

\[
\int^\infty\frac{d\rho}{\rho}(\log\rho)^{2\beta-4}
\quad\text{for }f_0,
\qquad
\int^\infty\frac{d\rho}{\rho}(\log\rho)^{2\beta-2}
\quad\text{for }f_2.
\]

Consequently

\[
\boxed{
f_0\in H^{1,\beta}\iff\beta<\frac32,
\qquad
f_2\in H^{1,\beta}\iff\beta<\frac12.
}
\tag{10}
\]

At the respective endpoints, the squared norm truncated at frequency $R$ grows as a positive constant times $\log\log R$. Both models belong to ordinary $H^1$ and to every $H^s$ with $s<1$, and neither belongs to any $H^{1+\varepsilon}$ with $\varepsilon>0$. For a dyadic frequency shell of index $j$, their squared $H^1$ contributions have orders $j^{-4}$ and $j^{-2}$, respectively.

For the coefficient arising in the three-spin transverse calculation,

\[
h_0(\theta)=2-(2-b)\cos^2\theta
=1+\frac b2-\frac{2-b}{2}\cos(2\theta),
\tag{11}
\]

any fixed $b\in(0,2)$ has a nonzero second angular mode. The model $\chi(r)h_0(\theta)/\log(1/r)$ therefore has the angular threshold $\beta<1/2$. The radial and second angular modes are orthogonal in Fourier angle, so their leading tails cannot cancel in the norm.

This conclusion concerns the displayed model. The [three-spin orbit formula](three-spin-elliptic-orbit.md) identifies a pointwise inverse-logarithmic contact in the actual Abel response, but a full logarithmic Sobolev classification also needs differentiated or frequency-localized bounds on the remaining terms. No such classification of the full resolvent, and no infinite-chain regularity theorem, is inferred here from its pointwise asymptotic alone.
