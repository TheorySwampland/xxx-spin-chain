# The spatial spectrum of the chiral-filtered current

Date: 2026-11-01. Status: analytic spatial spectral bound and positive finite-momentum response identity, not independently reviewed. No numerical computation was performed.

The actual chiral-filtered Ishimori current has an exponentially integrable spatial spectral density, uniformly over Abel frequencies at most one. Every finite $L^q$ norm also decays by a positive power of that frequency, with a stated exponent. The proof combines the actual pulse-tail theorem with a special static property: every radial amplitude cutoff of the unfiltered bond current has exactly flat spatial spectral density.

This gives a logarithmic upper bound on the variance of long current packets and an ordinary $L^2$ generator domain for filtered spin packets. A separate exact continuity identity identifies their positive current response at cubic frequency with the remaining physical-spin resolvent deficit. These statements retain spatial momentum; they do not identify a bounded zero-momentum susceptibility or the stationary KPZ profile.

## Actual current and its radial cutoff

Use unit clocks and fix one Cartesian component,

\[
g_j=\left(\frac{n_j\times n_{j+1}}{1+n_j\cdot n_{j+1}}\right)^z,
\qquad
F_\eta=Q_\eta^Bg_0,
\qquad Q_\eta^B=\eta(\eta-B)^{-1}.
\tag{1}
\]

The [actual pulse-return theorem](actual-pulse-return-bound.md) proves $F_\eta\in L^2$ and, for every fixed $s>0$,

\[
\boxed{
\|F_\eta\|_2\leq C_s[\log(e/\eta)]^{-s},
\qquad 0<\eta\leq1.
}
\tag{2}
\]

Write $\boldsymbol g_j$ for the full vector inside (1), and define

\[
g_0^{<n}=g_0\mathbf1_{\{|\boldsymbol g_0|<2^n\}},
\qquad F_{\eta,n}=Q_\eta^Bg_0^{<n}.
\]

The same pulse theorem gives the stronger source-tail estimate

\[
\boxed{
\sup_{0<\eta\leq1}\|F_\eta-F_{\eta,n}\|_2
\leq C_s n^{-s},\qquad n\geq1.
}
\tag{3}
\]

The difference in (3) is the actual Abel average of the discarded original amplitude shells, not a cutoff applied after averaging.

For independent endpoint spins $p,q$, the radial cutoff of $p\times q/(1+p\cdot q)$ has zero conditional expectation at either endpoint. Its conditional vector mean must be parallel to the fixed endpoint by rotation covariance, while its dot product with that endpoint is identically zero. Consequently the translates of $g_0^{<n}$ are orthogonal at every pair of distinct bonds. At adjacent bonds, condition on their shared spin; at disjoint bonds use independence.

Thus the cutoff's spatial spectral density is the constant

\[
v_n=\mathbb E|g_0^{<n}|^2
=\frac13\left[
\log(1+2^{2n})-\frac{2^{2n}}{1+2^{2n}}
\right]\leq Cn.
\tag{4}
\]

The exact value uses $\mathbb P(|\boldsymbol g_0|>R)=(1+R^2)^{-1}$ and isotropy.

## Spatial spectral representation

Let $T$ be the iid index shift. Its centered $L^2$ space has a Lebesgue spectral representation

\[
L^2_0(\mu)\simeq L^2(\mathbb T,dk/(2\pi);\mathcal H),
\qquad T\leftrightarrow e^{ik},
\tag{5}
\]

with a possibly infinite-dimensional multiplicity space $\mathcal H$. One direct construction uses the orthogonal occupied-site decomposition of the iid product space, groups occupied sets up to translation, and Fourier-transforms the integer translate coordinate. This also proves absolute continuity for every centered $L^2$ observable; no summability of its covariance is assumed.

Write $\widehat F_\eta(k)\in\mathcal H$ for the representative of $F_\eta$ and set

\[
\rho_\eta(k)=\|\widehat F_\eta(k)\|_{\mathcal H}^2.
\tag{6}
\]

This is a nonnegative $L^1$ density, defined up to null sets, with

\[
\mathbb E[\overline{F_\eta}\,T^jF_\eta]
=\int e^{ijk}\rho_\eta(k)\,\frac{dk}{2\pi}.
\]

The chiral group commutes with the index shift. Its Abel contraction therefore acts as a contraction on almost every spatial fiber. Equations (4)–(5) imply the crucial bounded-core estimate

\[
\boxed{
\|\widehat F_{\eta,n}(k)\|_{\mathcal H}\leq C\sqrt n
\quad\text{for almost every }k,
\quad 0<\eta\leq1.
}
\tag{7}
\]

This pointwise momentum statement comes from the flat cutoff spectrum, not from its ordinary variance alone.

## Every finite momentum moment

Put $h_\eta(k)=\sqrt{\rho_\eta(k)}$. For sufficiently large $R$, choose an integer $n\asymp R^2$ so that the right side of (7) is at most $R/2$. The fiber triangle inequality and Chebyshev's inequality, followed by (3), give

\[
\begin{aligned}
\frac1{2\pi}\big|\{k:h_\eta(k)>R\}\big|
&\leq\frac4{R^2}
\int\|\widehat F_\eta-\widehat F_{\eta,n}\|_{\mathcal H}^2\frac{dk}{2\pi}\\
&\leq C_s R^{-4s-2}.
\end{aligned}
\tag{8}
\]

For any prescribed finite moment, $s$ can be chosen large enough to integrate this tail. Hence

\[
\boxed{
\sup_{0<\eta\leq1}\|\rho_\eta\|_{L^q(\mathbb T)}<\infty,
\qquad 1\leq q<\infty.
}
\tag{9}
\]

There is also decay in every such norm. Equation (2) controls $\|\rho_\eta\|_1=\|F_\eta\|_2^2$. Interpolate it with the uniform $L^{2q}$ bound from (9). Since the inverse-logarithmic exponent in (2) is arbitrary, the result is

\[
\boxed{
\|\rho_\eta\|_{L^q(\mathbb T)}
\leq C_{q,s}[\log(e/\eta)]^{-2s},
\qquad 1\leq q<\infty,\quad s>0.
}
\tag{10}
\]

For example, for $q>1$ the interpolation weight of the $L^1$ norm against $L^{2q}$ is $1/(2q-1)$; increase the input exponent in (2) accordingly. Constants in (9)–(10) need not be uniform as $q$ or $s$ increases.

More generally every joint $A$-spectral contraction preserves the same bound. In particular the positive normalized current-response density

\[
\rho_{\eta,z}^{A}(k)
=\|Q_z^AF_\eta(k)\|_{\mathcal H}^2,
\qquad Q_z^A=z(z-A)^{-1},
\]

satisfies $0\leq\rho_{\eta,z}^{A}\leq\rho_\eta$ almost everywhere, uniformly in $z>0$. It represents $z$ times the real positive $A$-resolvent response in each spatial fiber. Thus (10) controls its positive mass on any momentum interval, at any $A$ frequency.

## Positive momentum bands and current packets

For a measurable momentum set $I$ and $q>1$, Hölder gives

\[
\boxed{
\int_I\rho_\eta(k)\frac{dk}{2\pi}
\leq C_{q,s}|I|^{1-1/q}[\log(e/\eta)]^{-2s}.
}
\tag{11}
\]

The normalized measure of $I$ can be used instead, with the constant changed. The same inequality holds for $\rho_{\eta,z}^{A}$, uniformly in $z$.

For a Schwartz profile define the actual current packet

\[
\mathcal J_{N,\eta}(f)
=\frac1{\sqrt N}\sum_j f(j/N)T^jF_\eta.
\]

Let $a_j=N^{-1/2}f(j/N)$. Its Fourier polynomial or $L^2$ Fourier series obeys $\|\widehat a\|_2\leq C_f$ and $\|\widehat a\|_\infty\leq C_f\sqrt N$. Interpolation gives $\|\widehat a\|_{2q'}^2\leq C_fN^{1/q}$, where $q'=q/(q-1)$. Therefore

\[
\boxed{
\|\mathcal J_{N,\eta}(f)\|_2^2
\leq C_{f,q,s}N^{1/q}[\log(e/\eta)]^{-2s},
\qquad q>1.
}
\tag{12}
\]

It also holds after any bounded $A$-spectral contraction. In particular every fixed positive power of $N$ can replace $N^{1/q}$ by choosing $q$ sufficiently large. This is genuine spatial covariance control. It does not assert a bound independent of packet length.

A direct cutoff optimization gives the same scope without interpolation. Equations (3) and (7) imply, for every integer $n\geq1$,

\[
\|\mathcal J_{N,\eta}(f)\|_2
\leq C_f\sqrt n+C_{f,s}\sqrt N\,n^{-s}.
\tag{13}
\]

Choosing $n\asymp N^{1/(2s+1)}$ gives squared norm $O_s(N^{1/(2s+1)})$. The available constants do not justify taking $s$ to infinity as a prescribed function of $N$ or replacing this by a logarithmic bound.

## The filtered spin source is in the Hilbert generator domain

Let

\[
Z_N(f)=\sqrt{\frac3N}\sum_jf(j/N)n_j^z,
\qquad X_{N,\eta}(f)=Q_\eta^BZ_N(f).
\]

The actual spin continuity equation is $An_j^z=g_j-g_{j-1}$. Commutation gives, initially in $L^p$ with $1<p<2$,

\[
G_A(t)Q_\eta^Bn_j^z-Q_\eta^Bn_j^z
=\int_0^tG_A(u)(F_{\eta,j}-F_{\eta,j-1})\,du.
\]

The right side is now an ordinary $L^2$ Bochner integral by (1)–(3). Division by $t$ therefore proves $Q_\eta^Bn_j^z\in D_2(A)$ with the displayed derivative. Summable packet tails pass in graph norm. Hence

\[
\boxed{
X_{N,\eta}(f)\in D_2(A),
\qquad
AX_{N,\eta}(f)
=\sqrt{\frac3N}\sum_j
[f(j/N)-f((j+1)/N)]F_{\eta,j}.
}
\tag{14}
\]

The coefficient sequence on the right has $\ell^1$ norm $O_f(N^{-1/2})$ and $\ell^2$ norm $O_f(N^{-1})$. The same Fourier interpolation used for (12) gives the positive derivative bound

\[
\boxed{
\|AX_{N,\eta}(f)\|_2^2
\leq C_{f,q,s}N^{-2+1/q}[\log(e/\eta)]^{-2s},
\qquad q>1.
}
\tag{15}
\]

This establishes an actual Hilbert-space derivative, not only a formal current kernel. The remaining factor $N^{1/q}$ matters: (15) alone does not control the $A$ evolution through time $N^{3/2}$.

## Exact positive response at cubic frequency

The domain statement also makes a useful finite-momentum identity an ordinary Hilbert-space calculation. Define the derivative-profile current

\[
J_{N,\eta}(f)=NAX_{N,\eta}(f)
=\sqrt{\frac3N}\sum_j N[f(j/N)-f((j+1)/N)]F_{\eta,j}.
\tag{16}
\]

For every $z>0$, skew-adjoint spectral calculus gives

\[
\boxed{
\begin{aligned}
\operatorname{Re}\langle J_{N,\eta}(f),(z-A)^{-1}J_{N,\eta}(f)\rangle
=N^2z\big[&\|X_{N,\eta}(f)\|_2^2\\
&-z\operatorname{Re}\langle X_{N,\eta}(f),(z-A)^{-1}X_{N,\eta}(f)\rangle\big].
\end{aligned}
}
\tag{17}
\]

The bracket is positive and at most $\|X_{N,\eta}(f)\|_2^2$. In particular, for $z_N=z_0N^{-3/2}$,

\[
\boxed{
0\leq N^{-1/2}\operatorname{Re}
\langle J_{N,\eta}(f),(z_N-A)^{-1}J_{N,\eta}(f)\rangle
\leq z_0\|X_{N,\eta}(f)\|_2^2.
}
\tag{18}
\]

This bound retains a nonzero profile derivative and is not a zero-momentum susceptibility claim.

At $\eta=\alpha/N$, $\alpha>0$, the [chiral Euler filter theorem](chiral-euler-filter.md) identifies

\[
X_{N,\alpha/N}(f)=Z_N(\mathcal K_\alpha f)+O_{L^2}(r_N),
\quad
\widehat{\mathcal K_\alpha f}(p)
=\frac\alpha{\alpha-2ip}\widehat f(p),
\quad r_N=[\log(e+N)]^{-1/8}.
\tag{19}
\]

The normalized real $A$ resolvent is a contraction. Consequently (17) gives the quantitative positive-current identification

\[
\boxed{
\begin{aligned}
&N^{-1/2}\operatorname{Re}
\langle J_{N,\alpha/N}(f),(z_N-A)^{-1}J_{N,\alpha/N}(f)\rangle\\
&\quad=z_0\big[\|Z_N(\mathcal K_\alpha f)\|_2^2
-z_N\operatorname{Re}\langle Z_N(\mathcal K_\alpha f),
(z_N-A)^{-1}Z_N(\mathcal K_\alpha f)\rangle\big]
+O_{f,\alpha,z_0}(r_N).
\end{aligned}
}
\tag{20}
\]

Its contact term has the explicit limit

\[
\|Z_N(\mathcal K_\alpha f)\|_2^2
\longrightarrow
\int\frac{\alpha^2}{\alpha^2+4p^2}|\widehat f(p)|^2\,dp.
\tag{21}
\]

Thus the actual positive current response is expressed through a specified filtered physical-spin resolvent deficit. The latter remains the unknown dynamical quantity. If instead $N\eta_N\to\infty$, the sharp source-preservation theorem replaces $\mathcal K_\alpha f$ by $f$, with its stated vanishing error.

There is an equivalent normalized Abel form. For the actual current (16),

\[
\boxed{
\|Q_z^AJ_{N,\eta}(f)\|_2^2
=N^2z^2\big[\|X_{N,\eta}(f)\|_2^2
-z\operatorname{Re}\langle X_{N,\eta}(f),(z-A)^{-1}X_{N,\eta}(f)\rangle\big].
}
\tag{21a}
\]

At $z_N=z_0N^{-3/2}$ and $\eta=\alpha/N$, it follows that

\[
\boxed{
\begin{aligned}
N\|Q_{z_N}^AJ_{N,\alpha/N}(f)\|_2^2
={}&z_0^2\big[\|Z_N(\mathcal K_\alpha f)\|_2^2
-z_N\operatorname{Re}\langle Z_N(\mathcal K_\alpha f),
(z_N-A)^{-1}Z_N(\mathcal K_\alpha f)\rangle\big]\\
&+O_{f,\alpha,z_0}(r_N).
\end{aligned}
}
\tag{21b}
\]

In particular this is an $O(N^{-1})$ squared-norm bound for the actual doubly Abel-averaged current packet, with limiting upper bound $z_0^2$ times (21).

The same conclusion holds for every fixed zero-integral Schwartz current profile $g$. Choose its Schwartz primitive $f$ so that $g=-f'$, and define

\[
\mathcal G_{N,\eta}(g)=\sqrt{\frac3N}\sum_jg(j/N)F_{\eta,j}.
\]

The coefficient difference $N[f(j/N)-f((j+1)/N)]-g(j/N)$ has sampled $\ell^1$ norm $O_f(1)$. Thus

\[
\sqrt N\,\|\mathcal G_{N,\alpha/N}(g)-J_{N,\alpha/N}(f)\|_2
\leq C_f\|F_{\alpha/N}\|_2\longrightarrow0.
\tag{21c}
\]

Equation (2) gives every fixed inverse-logarithmic rate for this error. Contractivity of $Q_{z_N}^A$ transfers (21b) to $\mathcal G_{N,\alpha/N}(g)$, with a vanishing error. Its explicit contact upper bound is

\[
z_0^2\int\frac{\alpha^2}{\alpha^2+4p^2}
\frac{|\widehat g(p)|^2}{p^2}\,dp.
\tag{21d}
\]

The zero-integral condition is exactly what makes the displayed primitive a Schwartz profile. This result controls a finite-momentum current test; it provides no bound for a nonzero uniform current component.

## Exponential integrability from the power amplitude tail

The subsequent [power-current theorem](power-current-decay.md) proves the following stronger actual-source estimate for a fixed $\vartheta>0$:

\[
\sup_{0<\eta\leq1}
\left\|Q_\eta^B\left(g_0\mathbf1_{\{|\boldsymbol g_0|>R\}}\right)\right\|_2
\leq CR^{-\vartheta},\qquad R\geq2.
\tag{22}
\]

The same flat cutoff density therefore gives exponential integrability of the actual spatial density:

\[
\boxed{
\sup_{0<\eta\leq1}\int e^{c\rho_\eta(k)}\frac{dk}{2\pi}<\infty
\quad\text{for some }c>0,
\qquad
\|\rho_\eta\|_{L^q}\leq Cq.
}
\tag{23}
\]

Indeed choose the amplitude cutoff $R=\exp(c_0u)$ when testing $\rho_\eta>u$. Its flat core density is at most $u/4$ for sufficiently small fixed $c_0$, while (22) and Chebyshev give an exponentially small exceptional momentum measure. Integrating that tail proves (23).

Choosing $q=\log(e+N)$ in the packet Hölder bound yields

\[
\|\mathcal J_{N,\eta}(f)\|_2^2\leq C_f\log(e+N),
\qquad
\|AX_{N,\eta}(f)\|_2^2\leq C_fN^{-2}\log(e+N).
\tag{24}
\]

Equations (23)–(24) are now unconditional consequences of the selected-flow power-tail theorem. They use its estimate for the discarded original amplitude source; a tail bound only on the final averaged random variable would not supply the flat-core approximation (7).

The same power-current theorem gives $\|F_\eta\|_2\leq C\eta^{\gamma_0}$ for a fixed $\gamma_0>0$. Interpolating this $L^1$ bound for $\rho_\eta$ with its $L^{2q}$ bound in (23) gives the explicit positive-frequency improvement

\[
\boxed{
\|\rho_\eta\|_{L^q}\leq Cq\,\eta^{2\gamma_0/(2q-1)},
\qquad 1\leq q<\infty.
}
\tag{25}
\]

Thus the logarithmic factor in (11), (12), and (15) may also be replaced by this stated power of $\eta$, with the explicit factor $q$. The constant $C$ in (25) is independent of $q$ and $\eta$: interpolation raises the fixed $L^1$ constant and the bound $C(2q)$ to complementary powers. The decay exponent decreases as $q$ increases, which matters when optimizing a growing packet bound.

Combining (24) with the ordinary point-norm estimate gives a useful explicit minimum:

\[
\boxed{
\|\mathcal J_{N,\eta}(f)\|_2^2
\leq C_f\min\{N\eta^{2\gamma_0},\log(e+N)\},
\quad
\|AX_{N,\eta}(f)\|_2^2
\leq C_f\min\{N^{-1}\eta^{2\gamma_0},N^{-2}\log(e+N)\}.
}
\tag{26}
\]

Even exponential integrability does not give a bounded zero-momentum susceptibility. A logarithmically diverging density near zero has exponential integrability at a sufficiently small exponent, while its Fejér averages still grow logarithmically.

## Scope of the spatial control

The earlier inverse-logarithmic source theorem alone supplied every finite $L^q$ norm, which would have permitted peaks stronger than a logarithm. The actual power amplitude tail improves that conclusion to (23)–(26), but still permits a logarithmic peak at zero. This describes the scope of the norm bounds, not a counterexample for the selected current.

The gain is the exponential spatial-density bound and its positive band and packet consequences, the actual generator domain (14), and the response identity (20). A uniform zero-momentum susceptibility or a quantitative value of the physical-spin resolvent deficit requires further information about the current's spatial concentration or its $A$ dynamics.
