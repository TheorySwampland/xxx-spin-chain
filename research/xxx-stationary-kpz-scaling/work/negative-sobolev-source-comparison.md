# Exact packet generator comparison in negative angular Sobolev norm

Date: 2026-11-15. Status: analytic source comparison derived from the exact harmonic current projection, not independently reviewed. No numerical computation was performed.

The calibrated quantum packet generator is the exact local harmonic truncation of the classical packet generator. Consequently their difference has an explicit negative angular Sobolev norm, without excluding nearly antipodal spins. At the critical time scale the initial generator sources converge on a diagonal compatible with the reversed-prefix theorem, provided the negative Sobolev order is greater than one. This compares the initial sources; it does not control their propagation under two different dynamics.

## Common source and angular norm

Let $a=s+1/2$, $M=2a-1$, and $q_a=\sqrt{1-1/(4a^2)}$. Use the product Stratonovich–Weyl isometry $\mathcal I_a$ and the accelerated quantum cut-chain generator $\mathcal A_a$ from [the Abel-current comparison](abel-current-source-comparison.md). The susceptibility-normalized packets are

\[
Z_{a,N}(f)=\sqrt{\frac3{q_a^2N}}\sum_jf(j/N)\frac{S_j^z}{a},
\qquad
Z_{\infty,N}(f)=\sqrt{\frac3N}\sum_jf(j/N)n_j^z.
\tag{1}
\]

Since $\mathcal I_a(S_j/a)=q_an_j$, the initial packets agree exactly. The calibrated generator is $q_a\mathcal A_a$, which is the clock used in [the local second-order expansion](second-order-bond-liouvillian.md#source-normalization-and-calibrated-clock).

On the classical product-sphere Hilbert space put

\[
\Lambda=\sum_{j\in\mathbb Z}(-\Delta_j),
\qquad
\|F\|_{H^{-r}}^2=\|(1+\Lambda)^{-r/2}F\|_2^2,
\quad r>0.
\tag{2}
\]

The definition starts on finite product harmonics and extends by completion. Each finite product harmonic has only finitely many nonzero local ranks, so the sum in (2) defines a nonnegative diagonal operator with no infinite-volume ambiguity. This is angular regularity in the spin configuration, not regularity in the physical position or time.

## Exact bond projection

Write $g_j=(n_j\times n_{j+1})/(1+n_j\cdot n_{j+1})$. The [exact harmonic-current identity](harmonic-current-projection.md) gives

\[
\mathcal I_aD_{a,j}=g_{M,j},
\qquad
D_{a,j}=-i[2H_{J_{j,j+1}},S_j],
\tag{3}
\]

where $g_{M,j}$ retains precisely the pair harmonic sectors $(\ell,\ell)$ with $1\leq\ell\leq M$ in $g_j$. For $w=n_j\cdot n_{j+1}$ and $c=n_j\times n_{j+1}$, these components are

\[
g_{\ell,j}=\frac{(-1)^{\ell+1}(2\ell+1)}{\ell(\ell+1)}cP_\ell'(w),
\qquad
g_{M,j}=\sum_{\ell=1}^{M}g_{\ell,j}.
\tag{4}
\]

The equality $g_j=\sum_{\ell\geq1}g_{\ell,j}$ holds distributionally and in every norm $H^{-r}$ with $r>0$. Indeed the angular derivative of the convergent $L^2$ expansion of $\log(2+2w)$ supplies the distributional equality, and the norm calculation below proves convergence in each indicated negative norm. The classical current is also the ordinary $L^p$ function displayed above for every $p<2$.

Rotational invariance and the Legendre energy identity give

\[
\|g_{\ell,j}^z\|_2^2
=\frac{2\ell+1}{3\ell(\ell+1)},
\qquad
\Lambda g_{\ell,j}^z=2\ell(\ell+1)g_{\ell,j}^z.
\tag{5}
\]

Components on distinct bonds are orthogonal, including neighboring bonds: there is an endpoint carrying a nonzero harmonic rank on only one of the two factors. The same observation applies after any function of $\Lambda$. Distinct $\ell$ are also orthogonal.

## Exact error formula

Define $d_{N,j}=f(j/N)-f((j+1)/N)$. The two continuity equations and (1)–(3) imply

\[
E_{a,N}(f):=\mathcal I_aq_a\mathcal A_aZ_{a,N}(f)
-\mathcal A_\infty Z_{\infty,N}(f)
=-\sqrt{\frac3N}\sum_jd_{N,j}\sum_{\ell>M}g_{\ell,j}^z.
\tag{6}
\]

The classical derivative in (6) is understood in $L^p$, $1<p<2$, or in $H^{-r}$. The identity does not assert that the unregularized classical packet lies in the $L^2$ generator domain.

The orthogonality just established proves the exact formula

\[
\boxed{
\|E_{a,N}(f)\|_{H^{-r}}^2
=\frac1N\sum_j|d_{N,j}|^2\,S_r(M),
\qquad
S_r(M)=\sum_{\ell>M}
\frac{2\ell+1}{\ell(\ell+1)}
[1+2\ell(\ell+1)]^{-r}.
}
\tag{7}
\]

There is no independent-bond assumption in this argument. Orthogonality refers to the static product-harmonic decomposition, not to the currents at later times.

By Cauchy–Schwarz on each spatial interval,

\[
\frac1N\sum_j|d_{N,j}|^2\leq N^{-2}\|f'\|_{L^2}^2.
\]

The positive scalar series in (7) obeys

\[
S_r(M)\leq C_rM^{-2r},
\qquad
S_r(M)\sim\frac{2^{-r}}rM^{-2r}
\quad(M\to\infty).
\tag{8}
\]

The asymptotic follows from its summand $2^{1-r}\ell^{-1-2r}(1+O(\ell^{-1}))$ and an integral comparison. Thus

\[
\boxed{
\|E_{a,N}(f)\|_{H^{-r}}
\leq C_rN^{-1}a^{-r}\|f'\|_{L^2}.
}
\tag{9}
\]

For fixed nonconstant Schwartz $f$, the spatial Riemann sum additionally shows that the squared norm is asymptotic to $N^{-2}\|f'\|_2^2S_r(M)$ whenever $N\to\infty$. At $r=0$, the series diverges; (7) deliberately does not conceal an $L^2$ source comparison.

## A compatible critical source diagonal

Multiplying (9) by the critical clock gives

\[
\boxed{
\|N^{3/2}E_{a,N}(f)\|_{H^{-r}}
\leq C_rN^{1/2}a^{-r}\|f'\|_{L^2}.
}
\tag{10}
\]

Fix $r>1$ and $q>1$, and round $a_N=\sqrt N/(\log N)^q$ to an allowed auxiliary size. Then

\[
\frac{N}{a_N^2\log^2(e+a_NN)}\longrightarrow\infty,
\qquad
N^{1/2}a_N^{-r}
\asymp N^{(1-r)/2}(\log N)^{qr}\longrightarrow0.
\tag{11}
\]

The first condition is exactly the sufficient [reversed-prefix window](reversed-quadrupole-source.md). The second proves critical initial-source convergence in $H^{-r}$ on that same path. One may instead take $a_N\asymp N^\beta$ with $1/(2r)<\beta<1/2$.

The clock calibration is useful but not essential for this particular negative-norm conclusion. Without it,

\[
\mathcal I_a\mathcal A_aZ_{a,N}-\mathcal A_\infty Z_{\infty,N}
=q_a^{-1}E_{a,N}+(q_a^{-1}-1)\mathcal A_\infty Z_{\infty,N}.
\]

The full current series has finite $H^{-r}$ norm, so the additional critical bound is $C_rN^{1/2}a^{-2}\|f'\|_2$. It also vanishes on (11).

## Propagation still required

The exact truncation removes the local cutoff and derivative losses for this initial spin source. It also identifies where a propagation proof must do more: after evolution, the source is not a linear one-spin packet, and the two quantum and classical generators act through different products. Formula (6) supplies no estimate for their difference on that evolved observable.

Pairing the error with any $H^r$ detector costs at most the right side of (9) times its $H^r$ norm. A long-time argument must therefore control the appropriate propagated detector or replace this duality by a weaker dynamical estimate. Stationarity controls its $L^2$ norm but does not control its angular Sobolev norm. The source comparison here neither proves the critical semigroup comparison nor contradicts the existing instantaneous-current fluctuation mismatch in stronger topologies.

The subsequent [interacting three-spin cusp](three-spin-resolvent-cusp.md) rules out a generic $H^r$, $r>1$, resolvent estimate even on that finite chain. The [parity-current refinement](parity-current-resolvent.md) keeps a narrower target: only the even-in-spin resolvent projected onto the explicit current harmonics enters the initial-error pairing. It also gives the exact logarithmic refinement at angular order one and its prefix-compatibility threshold.
